"""Windows client for a provisioned Local Code Search profile (version 6 or newer). No anonymous mode."""
import ctypes as c
import json
import os
from pathlib import Path
import subprocess
import sys


class Blob(c.Structure):
    _fields_ = [('size', c.c_uint32), ('data', c.c_void_p)]


class Refused(ValueError):
    """One call declined by the server, in its own fixed words. The connection still works."""


def protected(data, encrypt=False):
    src = Blob(len(data), c.cast(c.c_char_p(data), c.c_void_p))
    dst = Blob()
    api = c.windll.crypt32
    fn = api.CryptProtectData if encrypt else api.CryptUnprotectData
    if not fn(c.byref(src), None, None, None, None, 1, c.byref(dst)):
        raise ValueError("Windows profile unavailable")
    try:
        return c.string_at(dst.data, dst.size)
    finally:
        c.windll.kernel32.LocalFree(c.c_void_p(dst.data))


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    workspace = Path(__file__).resolve().parents[4]
    if workspace != Path.cwd().resolve() or not workspace.name.startswith('agent-'):
        raise ValueError()
    profile = Path(os.environ['LOCALAPPDATA'])/'DadaLCS'/(workspace.name+'.bin')
    cfg = json.loads(protected(profile.read_bytes()))
    if cfg['workspace'] != str(workspace) or not cfg['key']:
        raise ValueError()
    if len(sys.argv)>4: raise ValueError()
    if len(sys.argv)==1:
        print(json.dumps({k:cfg[k] for k in ('name','role','projects')},ensure_ascii=False))
        return
    project = sys.argv[1]
    root = cfg['projects'][project]
    home = Path(cfg['home'])
    args = [str(home/'.venv/Scripts/python.exe'),'-I','-B','-c',
            "import sys;sys.path.insert(0,sys.argv.pop(1));import search_mcp;search_mcp.main()",
            str(home),'--project',project,'--hub-root',root]
    runtime = home / 'runtime'
    if (runtime / 'python/python.exe').is_file():
        args = [str(runtime / 'python/python.exe'), '-B', str(runtime / 'app/search_mcp.py'),
                '--project', project, '--hub-root', root]
    if cfg['role']=='developer':
        args.append('--pilot')
    env = dict(os.environ,LCS_PROFILE_KEY=cfg['key'],LOCAL_CODE_SEARCH_PORT=str(cfg.get('port',8093)))
    with subprocess.Popen(args,env=env,cwd=home,stdin=subprocess.PIPE,stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL) as proc:
        def rpc(method, **params):
            proc.stdin.write((json.dumps(dict(jsonrpc='2.0',id=1,method=method,params=params))+'\n').encode())
            proc.stdin.flush()
            result=json.loads(proc.stdout.readline())['result']
            if result.get('isError'):
                raise Refused(result['content'][0]['text'])
            return result
        try:
            info=rpc('initialize',protocolVersion='2025-06-18',clientInfo={'name':'Dada'})
            # Newer releases are accepted; the live tool list below decides what can be called.
            if int(info['serverInfo']['version'].split('.')[0]) < 6:
                raise ValueError()
            tools={t['name']:t['inputSchema'] for t in rpc('tools/list')['tools']}
            if not tools:
                raise ValueError()
            def call(name, params):
                if name not in tools or 'project' in params:
                    raise ValueError()
                result=rpc('tools/call',name=name,arguments=dict(params,project=project))
                print(result['content'][0]['text'],flush=True)
            if len(sys.argv)==2:
                print(json.dumps(tools))
            elif sys.argv[2]=='session':
                for line in sys.stdin:
                    if line.strip()=='exit':
                        break
                    obj=json.loads(line)
                    try:
                        call(obj.pop('tool'),obj)
                    except Refused as exc:
                        print(exc,flush=True)
            else:
                call(sys.argv[2],json.loads(sys.argv[3]) if len(sys.argv)==4 else {})
        finally:
            proc.stdin.close()
            proc.terminate()


if __name__=='__main__':
    try:
        main()
    except Refused as exc:
        sys.exit(str(exc))
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError):
        sys.exit('Dada stopped. Check workspace, profile, project, tool, JSON, service and ticket. No anonymous retry.')
