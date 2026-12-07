# dada-computer-use setup (read by dada-setup only)

dada-computer-use lets the agent open web pages, read them and click through them with far fewer tokens than screenshots. Optional; nothing changes without it.

From this folder (every command prints its plan first; add `--yes` only after the user agrees):
1. `python3 scripts/computer_use.py status`: binary, version and which hosts have it.
2. Not installed: `python3 scripts/computer_use.py install` downloads the release for this OS to `~/.dada/bin`. Download fails (private repo, offline): ask the user for the release file and use `install --from FILE`.
3. `python3 scripts/computer_use.py register --host <host>` for the host in use (claude, codex, cursor, claude-desktop; openbot prints the steps for its MCP screen, since only its app can add servers). Default browser port 9333, so it never meets an everyday Chrome on 9222; `--port` changes it. Also writes `~/.dada/computer-use-deny.txt` (post, send, delete, pay and similar buttons the agent never presses).
4. Ask once which sites the agent will use that need a sign-in (for example facebook.com, the company app). `python3 scripts/computer_use.py launch <site> <site> ...` opens dada's own browser on the same port (same `--port` if changed), one tab per site. The user signs in there (own profile, keep it to themselves), says done, then restarts the host or opens a new chat. A site added later: dada reports "sign-in needed at <host>"; ask the user to sign in in that window and continue.

Never enter passwords for the user and never share the browser profile folder.
