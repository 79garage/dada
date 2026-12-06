<p align="center">
  <img src="assets/logo.svg" width="160" alt="dada logo">
</p>

<h1 align="center">dada</h1>

<p align="center">
  <strong>ถามก่อนเดา ใช้ token เฉพาะที่คุ้ม ติดตั้งครั้งเดียวจบ</strong>
</p>

<p align="center">
  <sub><a href="README.md">English</a> · <strong>ไทย</strong></sub>
</p>

<p align="center">
  <a href="#ติดตั้ง"><img src="https://img.shields.io/badge/เริ่มต้นใช้งาน-34d399?style=for-the-badge" alt="เริ่มต้นใช้งาน" height="40"></a>
</p>

<p align="center">
  <img src="assets/demo.svg" width="880" alt="ตัวอย่าง: สั่งงานภาษาปกติ บรรทัดสรุปของ dada และผลลัพธ์พร้อมหลักฐาน">
</p>

---

## dada คืออะไร

ชุด skill สำหรับ AI coding agent ที่ทำงานเหมือนวิศวกรอาวุโสที่ระวังและประหยัด พิมพ์สิ่งที่ต้องการเป็นภาษาปกติ dada จะเลือก playbook เอง ถามเฉพาะเรื่องที่สำคัญ และพิสูจน์ผลด้วยคำสั่งที่รันจริงพร้อมผลลัพธ์

- **ถามก่อน** หาข้อมูลเองก่อน ถามเฉพาะการตัดสินใจ ไม่เกิน 3 ข้อต่อรอบ พร้อมคำตอบที่แนะนำ
- **วัดขนาดงาน** S ทำเลย, M วางแผนสั้น, L ทำแผน 1 หน้าและขออนุมัติครั้งเดียว
- **ประหยัด token** ไฟล์สั้น โหลดเมื่อจำเป็น ไม่บังคับใช้หลาย agent
- **เลือก model ตามงาน** small / medium / large พร้อม budget ต่อประเภทงาน
- **พิสูจน์ผล** ทุกรายงานมีคำสั่งและผลลัพธ์ ผลเป็น VERIFIED / NOT VERIFIED / INCONCLUSIVE
- **หยุดก่อนทำสิ่งที่ย้อนไม่ได้** deploy, ลบข้อมูล, force-push, secrets

## ติดตั้ง

**Claude Code** (plugin):

```bash
/plugin marketplace add 79garage/dada
/plugin install dada@dada
```

**agent อื่น** (Claude Code, Codex, Cursor):

```bash
git clone https://github.com/79garage/dada && cd dada
bash install.sh                # ~/.claude/skills และ ~/.agents/skills
bash install.sh cursor         # ~/.cursor/skills
bash install.sh claude hook    # ไม่บังคับ: hook 1 บรรทัด นิสัยประหยัด token
```

แล้ว restart agent

## วิธีใช้

**ครั้งแรก:** ไม่ต้องตั้งค่า dada ใช้ค่า default ในตัว พิมพ์ `/dada-setup` เฉพาะเมื่อต้องการเลือก model หรือ budget

**ทุกงาน:** พิมพ์สิ่งที่ต้องการ หรือ `/dada-go <งาน>` งานเล็กทำเหมือน Claude ปกติ ไม่โหลดไฟล์เพิ่ม ไม่ถาม งานหลายไฟล์ dada วัดขนาดและอ่าน playbook ที่ต้องใช้แค่ไฟล์เดียว งาน L แสดง 1 บรรทัดก่อนเริ่ม เช่น
`dada: feature · L · budget ~250k · main: large · review: large`

## Skills

| Skill | ทำอะไร |
| --- | --- |
| `dada-go` | router: รับคำสั่งภาษาปกติ เลือก playbook เอง |
| `dada-plan` | แผน 1 หน้าสำหรับงานใหญ่หรือเสี่ยง |
| `dada-feature` | สร้าง feature ใหม่ |
| `dada-refactor` | ปรับโครงสร้างโดย behavior เหมือนเดิม |
| `dada-debug` | หา root cause ของบั๊กด้วย loop ที่ fail ได้ |
| `dada-perf` | ปรับความเร็วด้วยการวัดจริง |
| `dada-test` | เขียน/แก้ test, test ที่ flaky |
| `dada-review` | review พร้อมหลักฐาน และ `debt` mode |
| `dada-handoff` | สรุปเพื่อเริ่ม session ใหม่ |
| `dada-setup` | เลือก model/budget (ไม่บังคับ) |
| `dada-focus` | โหมดโฟกัส: ตอบสั้น ทีละขั้น |

## ค่า token

dada เพิ่ม context เล็กน้อย และพยายามประหยัดให้ได้มากกว่าที่เพิ่ม ด้วยนิสัยลดการอ่าน ลดจำนวนรอบ และตอบสั้น (`python3 scripts/bench.py 5e2ff49 .`, ไม่ใช้ dada = 0):

| context ที่เพิ่ม | 1.2.1 | 1.6.0 |
| --- | --- | --- |
| ทุก session | 715 | 98 |
| งาน S | 2,870 | 98 (ไม่โหลด router) ถึง 847 |
| งาน M | 3,308 | 1,262 |
| งาน L | 4,600 | 2,713 |

นิสัย (อยู่ใน hook 1 บรรทัดและ dada-go): ค้นก่อนอ่าน, อ่านเฉพาะช่วงบรรทัดครั้งเดียว, ข้าม lockfile/generated, รวม tool call ที่ไม่ขึ้นต่อกันในข้อความเดียว, รันเฉพาะ test ที่เกี่ยว, แก้แทนเขียนใหม่, รายงานไม่เกิน 5 บรรทัดและไม่บรรยาย, ไม่ถามเมื่อโจทย์ชัด, โหลด review หลัง build ผ่านแล้วเท่านั้น

ผลจำลอง (ไม่ใช่วัดจริง): เทียบไม่ใช้ skill ราว S −10%, M −17%, L −16% ถ้าลดการอ่านได้ 30%, ลดรอบ 20% ในงาน M/L และลด output 25% ถ้าไม่ลดการอ่านเลย จะเหลือราว −2%, −5%, +1%

ส่วนที่ dada คุมไม่ได้: งานเล็ก token ส่วนใหญ่คือ system prompt และ tool ของ Claude Code เอง MCP server แต่ละตัวเพิ่ม tool เข้าไปด้วย ดูสัดส่วนด้วย `/context` ปิด server ที่ไม่ใช้ด้วย `/mcp` ใช้ `/compact` ระหว่างช่วงงาน และเลือก model ที่ถูกกว่าสำหรับงานทั่วไปด้วย `/model` ลองเทียบเองด้วย prompt เดียวกันแล้วดู `/cost`

## Model และ budget ตามประเภทงาน

| งาน | ระดับ | Claude Code | Budget |
| --- | --- | --- | --- |
| แก้เล็ก, ถามตอบ, handoff | small | haiku | 10-20k |
| test, feature M, refactor | medium | sonnet | 60-80k |
| feature L, plan, debug, perf, review | large | opus | 40-250k |

รายละเอียดเพิ่มเติมและข้อจำกัด ดู [README ภาษาอังกฤษ](README.md) เครดิตแหล่งที่มาของแนวคิด (pstack, mattpocock/skills, ponytail ทั้งหมดเป็น MIT) ดู [NOTICE](NOTICE)

## อัปเกรดจาก 1.1

เปลี่ยนชื่อ 2 skill ให้ขึ้นต้นด้วย dada ทั้งหมดและไม่ซ้ำกับของคนอื่น: `dada` เป็น `dada-go` และ `i-have-adhd` เป็น `dada-focus` (config `adhd_mode:` เป็น `focus_mode:` ค่าเดิมยังใช้ได้) ผู้ใช้ plugin รัน `/plugin update dada@dada` ส่วนผู้ที่ติดตั้งด้วย script ให้รัน `bash install.sh` อีกครั้ง

## License

[MIT](LICENSE)
