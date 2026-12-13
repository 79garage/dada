# dada 0.0.1 · One skill for a new agent

[Download](https://github.com/79garage/dada/releases/tag/skill-v0.0.1) · [Main instructions](dada/SKILL.md) · [Optional tools](dada/references/local.md)

Copy **one folder**, `dada/`, into the skill directory supported by your agent. Keep `SKILL.md` and `references/local.md` together. Install only at one scope. For a host without skill discovery, give it the instructions and make the reference accessible when needed. No scripts, hooks, server, fixed model or extra skills are required.

For Claude Code, use `.claude/skills/dada/` inside the project. For hosts that recognize Agent Skills, use `.agents/skills/dada/` where supported. In OpenBot, select the shared `dada` entry if available. The old plugin, its commands and automatic hooks remain separate. Skip the legacy installer for a standalone setup.

Open a new session. Try “Use dada to review the boundary in this file, without editing it.” Expect an exact location and a counterexample, with executed tests distinguished from inspection. If the skill is missing, check for an extra nested `dada/dada/`, the selected scope and whether the host has reloaded skills.

## คู่มือภาษาไทย

1. ดาวน์โหลด `dada-0.0.1.zip` และตรวจค่า SHA-256 ตามหน้ารุ่น แตกไฟล์นอกโครงการก่อน หากมี `dada` เดิมให้สำรองไว้
2. นำโฟลเดอร์ `dada` ทั้งโฟลเดอร์ไปไว้ที่เดียวในตำแหน่งที่ Agent รองรับ เช่น `.claude/skills/dada/SKILL.md` หรือ `.agents/skills/dada/SKILL.md` ตรวจว่า `references/local.md` อยู่ใต้โฟลเดอร์เดียวกัน สำหรับ OpenBot เลือกสกิล `dada` จากคลังที่มีอยู่ได้เลย
3. เปิดเซสชันใหม่ พิมพ์ “ใช้ dada ตรวจเงื่อนไขขอบเขตในไฟล์นี้ ระบุบรรทัดและตัวอย่างที่ทำให้ผิด ห้ามแก้ไฟล์” ควรได้หลักฐานตามคำสั่ง และไฟล์เดิมต้องไม่เปลี่ยน
4. หากต้องการงานเพิ่ม ให้ระบุผลที่ต้องการ เช่น “วางแผนอย่างเดียว” “แก้บั๊กพร้อมทดสอบก่อนและหลัง” หรือ “สรุปส่งต่อพร้อมสิ่งที่ยังไม่ได้ตรวจ” ไม่ต้องจำชื่อสกิลย่อย

### เมื่อมีเครื่องมือเพิ่มเติม

เลือกใช้ MCP ที่จำกัดโครงการหรือ CLI ที่ติดตั้งแล้ว ตรวจโฟลเดอร์และสาขาให้ตรงกันก่อนอนุญาตให้ค้น หากต้องการเฉพาะผลค้นให้เลือก `search` เมื่ออนุญาตให้วิเคราะห์ในเครื่องจึงใช้ Pilot หรือส่งส่วนย่อยที่คัดแล้วให้ SugarBot ช่วยร่าง ตรวจคำตอบกับไฟล์และผลทดสอบจริงเสมอ หากสั่งให้ข้อมูลอยู่ในเครื่อง ต้องใช้ Agent ที่ประมวลผลในเครื่องด้วย

สกิลให้ขั้นตอนทำงานและใช้เครื่องมือที่ Agent มีสิทธิ์อยู่แล้ว การติดตั้งครั้งนี้ไม่เพิ่มบริการค้นหา โมเดล สิทธิ์เข้าถึง คำสั่งย่อยเดิม หรือการทำงานอัตโนมัติ ผู้ใช้ปลั๊กอินเดิมยังคงใช้ชุดเดิมได้ หากต้องการถอยรุ่น ให้คืนสำเนาโฟลเดอร์สกิลที่สำรองไว้และเปิดเซสชันใหม่
