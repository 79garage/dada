# dada 0.0.4

[ภาษาไทย](#thai) · [Published versions](https://github.com/79garage/dada/releases) · [Skill](dada/SKILL.md) · [Setup helper](dada/scripts/setup.py)

## OpenBot

Ask the **new agent** once, in a server with `dada` in the shared library.

> Install and enable the standalone dada skill for yourself. Use it automatically for coding tasks in this agent's workspace. Check the current project and existing tools. Leave the project files unchanged.

You can also choose `dada` under **Skills** in the agent settings. A library revision and an installed copy are separate. Make sure the selected revision contains `scripts/setup.py`. If you manage the library and it lacks Dada, import just the verified `dada` folder. Use OpenBot's skill tools to install or update a managed copy.

## How Dada chooses a change

First verify whether the requested behavior exists. Prefer project code, built-in features and existing packages before adding code or dependencies. Ask for a review or debt report to load [the extra checks](dada/references/review.md). For example, “Which shortcuts still lack a trigger for revisiting them? Leave files unchanged.”

The single skill works independently. No Ponytail plugin or other Dada skills are required. See `NOTICE` in the ZIP for credits.

[Local Code Search 1.0.0](dada/references/local.md) is optional. Use only advertised tools. A basic connection still works.

## File-based hosts

1. Verify `dada-0.0.4.zip` against the matching `dada-0.0.4.zip.sha256` before running anything. On Windows use `Get-FileHash .\dada-0.0.4.zip`. Extract outside your repository.
2. Copy the entire `dada` directory to a single supported skill location, or run **one** of the commands below from the project root. Replace the absolute path to the helper. Python 3.8+ is needed only for the helper.
3. Start a new agent session. Try “Review the latest diff, give a failing example and line number, and leave files untouched.” Check that the agent actually invoked `dada` or loaded its instructions. If necessary ask “Use dada” explicitly.

For Claude Code with local instructions enabled, use

```text
python -IB "/path/to/dada/scripts/setup.py" --install-to .claude/skills --auto --project .
```

For a workspace that uses `.agents/skills` and `AGENTS.md`, use

```text
python -IB "/path/to/dada/scripts/setup.py" --install-to .agents/skills --auto --project .
```

`--auto` appends a single coding rule to [CLAUDE.local.md](https://code.claude.com/docs/en/memory) or [AGENTS.md](https://developers.openai.com/codex/guides/agents-md) in that workspace. Omit it to leave instructions alone. Review existing rules first. Shared project files may affect other users if committed. The helper refuses a home-level rule and conflicting Dada instructions. Automatic selection depends on host settings.

## Optional local services

Dada works without them. The public download does not include private tools or model weights. Only use a trusted local search service. To check an existing setup, run the helper with `--project .` from an authorized Git root. Omit the project outside a repo. The default checks change no files or registrations and send no prompt to a model.

To install, start, index and test **only with approval for all four** on Windows x64 with Git, .NET Framework 4.8 and Python, use

```text
python -IB "/path/to/dada/scripts/setup.py" --tools both --packages "/approved/kit" --start --project . --connect --probe
```

- The kit folder can hold `LocalCodeSearch-Setup-1.0.0-win-x64.exe` and `SugarBot-Pilot-0.0.1-win-x64.zip` side by side, or under `Local-Code-Search/` and `SugarBot-Pilot/`. For one component use `--tools search` or `--tools pilot`. Omit `--start` for Pilot alone.
- To download instead, replace `--packages ...` with `--search-repo OWNER/REPO` and/or `--pilot-repo OWNER/REPO` supplied by your organization. This uses a signed-in GitHub CLI. The helper verifies pinned SHA-256 values and refuses unknown binaries. It does not replace existing tools or change PATH.
- `--connect` authorizes indexing that Git root. This can include untracked files and use local embeddings. For limited scope set `--include "src/**" --exclude "src/private/**"` at first registration. Check exclusions before sending any code to a model. On a different trusted port, use `--port` for checks or connections, with no `--start`.
- `--probe` tests search transport and sends only a synthetic question to SugarBot. Its model service must already be configured. No GPU is needed for text search. See [available commands](dada/references/local.md). MCP is optional. Use your host's approved project-specific config if needed.

## Reading the result

| Result | Meaning |
|---|---|
| `installed`, `unchanged` | Files copied or already identical. Check host activation separately. |
| `service-only`, `unregistered` | No project specified, or no exact match. Confirm the intended root before indexing. |
| `ready` with files, `responded` | Text index available, search request answered. Verify actual matches in source. |
| `verified-file`, `pick-passed` | File hash checked, or the local model answered the sample correctly. |
| `blocked`, `paused`, `unavailable` | Check the reported component. Keep current access limits. Never switch projects to work around a refusal. |

Exit 0 means the requested actions completed. Optional services may still be absent. Exit 1 means a blocked step. Exit 2 means an incomplete connection or probe, or a command syntax error. Successful earlier steps remain in place. Correct the reported issue and rerun. [Agent checklist](dada/references/setup.md)

<a id="thai"></a>
## คู่มือภาษาไทย

**OpenBot** ถ้ามีสกิลในคลังกลางแล้ว ให้พิมพ์ในแชทของ Agent ที่จะใช้

> ติดตั้งและเปิดใช้สกิล dada ตัวเดียวจากคลังกลางให้ตัวเอง ตั้งให้เรียกอัตโนมัติกับงานโค้ดในพื้นที่ของ Agent นี้ ตรวจว่าโปรเจกต์นี้ใช้เครื่องมืออะไรได้บ้าง โดยไม่แก้ไฟล์โปรเจกต์

เปิดเซสชันใหม่แล้วลอง “ตรวจโค้ดที่เปลี่ยนล่าสุด ระบุไฟล์ บรรทัด และตัวอย่างที่ทำให้ผิด ห้ามแก้ไฟล์” ดูประวัติว่าเรียกสกิลจริง ถ้าไม่เรียก ให้ตรวจการเปิดใช้สกิลและกฎของพื้นที่ หรือระบุ “ใช้ dada” ในคำสั่ง

**ลองตรวจงานที่เลื่อนไว้**

> หาจุดที่ทีมตั้งใจแก้ทีหลัง ระบุข้อจำกัดและเงื่อนไขที่จะกลับมาแก้ ถ้ายังไม่ได้กำหนดให้บอกไว้ ห้ามแก้ไฟล์

Dada จะอ่าน[เกณฑ์ตรวจ](dada/references/review.md)เฉพาะตอนรีวิว ตรวจระบบ หรือหางานที่เลื่อนไว้ เมื่อลงมือแก้จะตรวจว่าของเดิมทำได้หรือยัง แล้วมองหาโค้ดหรือเครื่องมือที่มีอยู่ก่อนเพิ่มของใหม่ ใช้สกิลเดียวได้โดยไม่ต้องติดตั้ง Ponytail

**Claude Code หรือ Agent ที่อ่านสกิลจากไฟล์**

1. ตรวจ `dada-0.0.4.zip` ด้วย `Get-FileHash .\dada-0.0.4.zip` เทียบกับ `dada-0.0.4.zip.sha256` ก่อนแตกไฟล์นอกโปรเจกต์
2. คัดลอกโฟลเดอร์ `dada` พร้อมไฟล์ข้างในไปไว้ที่เดียว หรือใช้คำสั่งในหัวข้อ [File-based hosts](#file-based-hosts) แทนที่พาธตัวอย่างด้วยพาธจริง ตัวช่วยใช้ Python 3.8 ขึ้นไป
3. `--auto` เพิ่มกฎเรียกสกิลเมื่อทำงานโค้ดลงใน `CLAUDE.local.md` หรือ `AGENTS.md` เฉพาะพื้นที่นั้น ถ้าไม่ต้องการแก้กฎ ให้ตัดตัวเลือกนี้ออก ห้ามแก้กฎของทีมโดยไม่ได้รับอนุญาต

**เลือกเปิดความสามารถในเครื่อง**

- ตรวจอย่างเดียวด้วย `--project .` จากราก Git ที่ได้รับอนุญาต หากยังไม่ทราบโปรเจกต์ให้ข้ามตัวเลือกนี้
- เมื่อต้องการติดตั้งเพิ่มบน Windows x64 ใช้คำสั่งในหัวข้อ [Optional local services](#optional-local-services) ระบุโฟลเดอร์ชุดติดตั้ง หรือคลัง GitHub ที่มีสิทธิ์เข้าถึง ตัวช่วยตรวจไฟล์ก่อนลงและข้ามตัวที่มีอยู่แล้ว
- ใช้ `--connect` เมื่ออนุญาตให้ทำดัชนีโครงการนี้เท่านั้น ระบบอาจอ่านไฟล์ที่ยังไม่ได้เพิ่มใน Git และใช้บริการแปลงข้อความในเครื่อง หากจำกัดขอบเขตให้กำหนด `--include` และ `--exclude` ตั้งแต่ครั้งแรก
- ใช้ `--probe` เพื่อทดลองค้นและถามโมเดลด้วยโจทย์ตัวอย่าง ต้องมีบริการโมเดลที่พร้อมใช้แยกต่างหาก ตรวจผล `ready` คู่กับจำนวนไฟล์ และ `pick-passed` สำหรับโมเดล ผล `verified-file` ยืนยันเฉพาะไฟล์
- ถ้าเจอ `blocked` หรือ `paused` ให้ดูสาเหตุและรักษาสิทธิ์เดิม เมื่อแก้แล้วเรียกซ้ำได้ การตั้งค่าส่วนที่สำเร็จไปแล้วจะยังอยู่

## Upgrade and rollback · อัปเกรดและย้อนกลับ

**OpenBot** uses library revisions. Select an authorized revision and check the installed copy. For file installs, use `--upgrade` with `--install-to` only for an unchanged standalone 0.0.1, 0.0.2 or 0.0.3. The old copy moves to `.dada-backup-<old version>` next to the skills directory. To roll back, move the new folder aside, restore the backup as `skills/dada`, keep any existing automatic rule that the restored version supports and reload. Optional tools and indexes have separate lifecycles.

**OpenBot** ให้เลือกฉบับที่ต้องการจากคลังแล้วตรวจว่า Agent ใช้ฉบับนั้น สำหรับการติดตั้งจากไฟล์ รุ่น 0.0.1, 0.0.2 หรือ 0.0.3 ที่ไม่เคยแก้ใช้ `--upgrade` ร่วมกับ `--install-to` ได้ ตัวช่วยเก็บสำเนาไว้ตามเลขรุ่นเดิม เช่น `.dada-backup-0.0.2` ข้างโฟลเดอร์ `skills` หากต้องย้อนกลับ ให้ย้ายโฟลเดอร์ใหม่ออก เก็บสำเนาเดิมกลับเป็น `skills/dada` และเก็บกฎเรียกอัตโนมัติที่รุ่นเดิมรองรับไว้ จากนั้นเปิดเซสชันใหม่ เครื่องมือเสริมและดัชนีแยกจากการย้อนรุ่นสกิล
