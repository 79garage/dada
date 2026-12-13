# Dada

![ขั้นตอนของ Dada จากวางแผน เขียนโค้ด ไปจนถึงตรวจผล](assets/dada-banner.png)

**ตกลงก่อนแก้ เลือกเทสต์ให้ตรงงาน แล้วบอกว่าตรวจอะไรผ่าน**

[![dada skill](https://img.shields.io/badge/skill-0.0.1-16885e)](https://github.com/79garage/dada/releases/tag/skill-v0.0.1) [![plugin](https://img.shields.io/badge/version-2.2.1-blue)](CHANGELOG.md#221) [![Checks](https://github.com/79garage/dada/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/79garage/dada/actions/workflows/check.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

[ติดตั้ง](#install-codex) · [งานแรก](#ลองสั่งงานแรก) · [สกิล](#สกิลทั้งหมด) · [Wiki](https://github.com/79garage/dada/wiki#thai) · [English](README.md)

---

## ติดตั้งสกิลเดียวสำหรับ Agent ใหม่

**[ดาวน์โหลด dada 0.0.1](https://github.com/79garage/dada/releases/tag/skill-v0.0.1)** แตกไฟล์แล้วคัดลอกโฟลเดอร์ `dada` ไปไว้ในโฟลเดอร์สกิลของ Agent เปิดเซสชันใหม่แล้วลอง “ใช้ dada ตรวจโค้ดที่เปลี่ยนโดยไม่แก้ไฟล์” เริ่มได้ทันทีโดยไม่ต้องใช้ปลั๊กอินหรือโมเดลในเครื่อง [คู่มือและเครื่องมือเสริม](standalone/README.md)

วิธีด้านล่างสำหรับผู้ที่ใช้ชุดปลั๊กอินหลายสกิลเดิม

## ทำไมต้อง Dada

Dada เป็นชุดสกิลช่วยเขียนโค้ดสำหรับ Codex, Claude Code และ Cursor พิมพ์ผลที่อยากได้ด้วยภาษาปกติ Dada จะอ่านโปรเจกต์ ถามเฉพาะเรื่องที่ต้องให้คุณตัดสินใจ แล้วลงมือแก้และตรวจผลตามขอบเขตที่ตกลง งานแรกเริ่มได้ด้วยค่าเริ่มต้น

**ก่อนใช้ Dada:**
```
คุณ: แก้คำผิดบนปุ่มสมัครสมาชิก
Agent: เปลี่ยน "Recieve" เป็น "Receive" แล้ว [จบโดยไม่ตรวจสอบ]
```

**หลังใช้ Dada:**
```
คุณ: แก้คำผิดบนปุ่มสมัครสมาชิก
Agent: เปลี่ยน "Recieve" เป็น "Receive" แล้ว
Evidence: label ของปุ่มถูกต้อง
```

- **ตัดสินใจว่าอะไรต้องถามคุณ** — เรื่องที่หาคำตอบจากโค้ดได้ตรวจเอง คำถามเชิงผลิตภัณฑ์รวมไว้ในข้อความเดียวพร้อมคำแนะนำ
- **ตรวจสอบผลลัพธ์** — รัน test ที่เหมาะสม รายงานว่าอะไรผ่านและอะไรยังไม่ได้ทดสอบ
- **ทำงานตามขอบเขตที่ตกลง** — ถามก่อนเปลี่ยน schema, public API หรือ logic เงินที่นอกขอบเขต

<!-- TODO: add demo GIF at assets/demo.gif -->

---

<a name="install-codex"></a>

## ติดตั้งสำหรับ Codex

ใช้กับโปรเจกต์ Git บนเครื่องที่มี Python 3.8 ขึ้นไป และ Codex รุ่นที่รองรับ hooks เปิดเทอร์มินัลแล้วรันครั้งเดียว (บน Windows ใช้ Git Bash)

```bash
git clone https://github.com/79garage/dada.git
cd dada
bash install.sh agents
```

ถ้าดาวน์โหลด [ไฟล์จากหน้า Release](https://github.com/79garage/dada/releases/latest) ให้แตกไฟล์แล้วรันตัวติดตั้งจากโฟลเดอร์ที่มี `install.sh` จากนั้นเปิด Codex ใหม่ ไปที่ **Settings → Hooks** (ใน CLI ใช้ `/hooks`) แล้วอนุมัติ **Dada: select project context** ครั้งเดียว เปิดโปรเจกต์ที่ต้องการแล้วพิมพ์งานในแชตปกติได้เลย ถ้าอัปเดตแล้วโค้ด hook เปลี่ยน Codex จะให้ตรวจอีกครั้ง [คู่มือการอนุมัติ hook](https://developers.openai.com/codex/hooks#review-and-trust-hooks)

## ติดตั้งสำหรับโปรแกรมอื่น

<details>
<summary><strong>ติดตั้งสำหรับ Claude Code</strong></summary>

ใน Claude Code ให้พิมพ์:

```
/plugin marketplace add 79garage/dada
/plugin install dada@dada
```

สำหรับการติดตั้งจากไฟล์:

```bash
bash install.sh claude hook
```

แล้วเปิด Claude Code ใหม่

</details>

<details>
<summary><strong>ติดตั้งสำหรับ Cursor</strong></summary>

รันครั้งเดียวในเทอร์มินัล:

```bash
git clone https://github.com/79garage/dada.git
cd dada
bash install.sh cursor
```

แล้วเปิด Cursor ใหม่

</details>

---

<a name="ลองสั่งงานแรก"></a>

## ลองสั่งงานแรก

### งานแก้ไขง่ายๆ

```
แก้คำว่า Recieve บนปุ่มสมัครสมาชิกเป็น Receive แล้วตรวจว่าหน้าสมัครแสดงคำใหม่
```

งานที่ระบุครบแบบนี้ Dada ลงมือได้เลย แล้วจะบอกว่าแก้ตรงไหน ใช้อะไรตรวจ และได้ผลอย่างไร ใน Codex พิมพ์เฉพาะงานที่ต้องการได้เลย ส่วน Claude Code ที่ติดตั้งแบบ plugin สามารถเรียก `/dada:dada-go` ได้

ถ้าจะปล่อยให้ทำงานจนจบ ให้บอกด้วยว่าอยากเห็นผลอะไร เช่น

### งานที่ทำจนจบ

```
เพิ่มปุ่มส่งออก CSV ในหน้าคำสั่งซื้อ ถ้ามีเรื่องที่ฉันต้องเลือก ให้ถามตอนเริ่มงาน แล้วทำต่อจนดาวน์โหลดไฟล์และตรวจข้อมูลได้
```

Dada จะค้นเรื่องที่ตอบได้จากโค้ดเอง แล้วรวมเรื่องที่คุณต้องเลือกไว้ในข้อความเดียว ปกติไม่เกินสามข้อพร้อมคำแนะนำ ถ้าเป็นงานใหญ่หรืองานเสี่ยง จะเสนอขอบเขตและวิธีตรวจไปพร้อมกัน เมื่อตกลงกันแล้ว Dada จะตัดสินใจเรื่องวิธีเขียนโค้ด แก้ข้อผิดพลาดที่จัดการเองได้ และตรวจผลจนจบ ถ้าพบเงื่อนไขใหม่ที่เปลี่ยนผลลัพธ์ ขาดสิทธิ์ที่จำเป็น หรือต้องทำสิ่งที่เกินขอบเขต จะถามเฉพาะเรื่องนั้น

**ตัวอย่างบทสนทนา:** ดู [examples/README.md](examples/README.md) เพื่อดูตัวอย่างแบบละเอียด

<p align="center"><img src="assets/demo.svg" width="880" alt="ตัวอย่างคำขอ การตัดสินใจ และผลตรวจสอบ"></p>

---

<a name="สกิลทั้งหมด"></a>

## สกิลทั้งหมด

| ต้องการอะไร | สกิล |
| --- | --- |
| งานหลายขั้นตอน งานที่ยังไม่ชัด หรืองานข้ามบทบาท: ถาม เขียน brief แจกงาน ตรวจผล | `dada-orchestrate` |
| ส่งงานที่ชัดเจนให้ local model พร้อม fallback | `dada-local` |
| ตัดสินใจว่าจะแก้งานเขียนโค้ดอย่างไร | `dada-go`, `dada-plan` |
| สร้างหรือเปลี่ยนโค้ด | `dada-feature`, `dada-refactor` |
| ตามหาบั๊ก วัดประสิทธิภาพ หรือเพิ่ม test | `dada-debug`, `dada-perf`, `dada-test` |
| รีวิวการเปลี่ยนแปลงหรือทำต่อในแชตใหม่ | `dada-review`, `dada-handoff` |
| ตั้งค่าหรือทำให้คำตอบสั้นลง | `dada-setup`, `dada-focus` |
| ได้คำตอบที่ดีกว่าสำหรับ logic ยาก (เงิน ความปลอดภัย การย้ายข้อมูล บั๊กที่ไม่ตาย) | `dada-council` |

สำหรับคำอธิบายขั้นตอนงานโดยละเอียด ดู [Wiki](https://github.com/79garage/dada/wiki#thai)

---

## หลักฐาน: ผลวัดการใช้ token จริง

### ผลวัด Claude Code (ธันวาคม 2026)

6 ธันวาคม 2026 รันสองงานทีละสองครั้งต่อการตั้งค่า กับ `claude -p` บน Sonnet โดยแต่ละการตั้งค่าใช้ config ว่างของตัวเอง: ไม่มี skill และ Dada 1.6.2 งาน S แก้บั๊กบรรทัดเดียว งาน M ฟีเจอร์เล็กพร้อม test ทุกรอบผ่าน hidden test ค่าเฉลี่ย:

| งาน | การตั้งค่า | ค่าใช้จ่าย | token รวม | เทียบกับไม่มี skill |
| --- | --- | ---: | ---: | ---: |
| S | ไม่มี skill | $0.041 | 91.7k | |
| S | Dada | $0.042 | 92.4k | +3% |
| M | ไม่มี skill | $0.084 | 163.3k | |
| M | Dada | $0.092 | 204.0k | +9% |

Dada แพงกว่าไม่มี skill เล็กน้อย ไม่ใช่ถูกกว่า ไม่มีรอบไหนเรียก Dada skill ความแตกต่างมาจากบรรทัดเริ่มต้นและรายการ skill ที่ส่งทุก turn บวกจำนวน turn (M: 15.5 turn กับ Dada, 14 ไม่มี skill) สอง Dada M run ใช้ $0.077 และ $0.106 ดังนั้นสองสามเปอร์เซนต์อยู่ในช่วงความผันผวน ตัวเลข "ถูกกว่า Claude ธรรมดา" ก่อนหน้าสำหรับ 1.5 และ 1.6 มาจากการจำลองค่าใช้จ่าย ไม่ใช่การรันจริง และการวัดนี้ไม่สนับสนุนตัวเลขนั้น งาน L ยังไม่ได้วัด

1.7.0 ลบบรรทัดเริ่มต้นและแก้สองนิสัยที่เพิ่ม turn (hidden test ล้ม, ค้นก่อนอ่านทุกครั้ง) วัดใหม่แบบเดิม ค่าเฉลี่ยของ 3 รอบ ทุกรอบผ่าน:

| งาน | ไม่มี skill | Dada 1.7.0 |
| --- | ---: | ---: |
| S | $0.041 | $0.037 (−9%) |
| M | $0.085 | $0.082 (−3%) |

Turn และ tool call เท่ากับไม่มี skill ความแตกต่าง Dada อยู่ในช่วงความผันผวน ดังนั้นการอ่านที่ซื่อสัตย์คือ "ไม่แพงขึ้น" ไม่ใช่ "ประหยัด" ไม่มีรอบไหนเรียก Dada skill ดังนั้นนี่วัดค่าใช้จ่ายของการติดตั้ง Dada ไม่ใช่ playbook

### Benchmark Codex (1.5.0 preview)

แปดรอบจับคู่สี่งาน บน Codex CLI 0.144.6 กับ gpt-5.6-luna ที่ low effort:

| การตั้งค่า | ผ่าน | token รวม |
| --- | ---: | ---: |
| Codex แชตปกติ | 5/8 | 696,415 |
| Dada พร้อมการเลือกไฟล์ | 7/8 | 191,625 |

token รวมลดลง 72.5% ในทุกครั้ง และ 70.1% ในห้าคู่ที่ผ่านทั้งสองการตั้งค่า

**ข้อจำกัด:**
- วัดจากงานบางประเภท (แก้บั๊ก ฟีเจอร์เล็ก รีวิว สิ่งที่ส่งคืน)
- ผลลัพธ์แปรผันตามขอบเขตงาน การ cache และโมเดล
- ตัวเลขนี้วัด token ไม่ใช่เงินหรือโควต้า
- Dada ไม่อ้างว่าประหยัดจนกว่า benchmark จริงจะแสดงผลอย่างสม่ำเสมอ

สำหรับวิธีการ คำอธิบายงาน และหลักฐานของแต่ละรอบ ดู [examples/README.md](examples/README.md#ordinary-codex-chat)

---

## Dada ใช้เวลาและ token อย่างไร

<details>
<summary><strong>การเลือกไฟล์อัตโนมัติ</strong></summary>

ในแชต Codex ให้พิมพ์ผลลัพธ์ที่ต้องการ ตัวเลือกไฟล์ใช้ Git และ Python 3.8 ขึ้นไปบนเครื่อง ค้นได้ทั้งในโปรเจกต์ Git และในโฟลเดอร์งานที่มีโปรเจกต์ Git อยู่ชั้นถัดไป 2–8 โปรเจกต์ แต่ละครั้งจะส่งข้อมูลเข้าแชตสูงสุด 3 ไฟล์ รวมไม่เกิน 6,600 ไบต์ พร้อมเลขบรรทัดและระบุว่าเห็นครบไฟล์หรือเพียงบางส่วน ถ้าหลักฐานยังขาด Codex สามารถอ่านเพิ่มได้

ข้อความจากไฟล์ที่เลือกจะถูกส่งให้โมเดลในแชตนั้น ตัวเลือกจะข้ามไฟล์ที่ Git ตั้งให้เพิกเฉย พาธที่ซ่อนอยู่ และข้อมูลรับรองในรูปแบบที่ตรวจจับได้ ถ้าต้องการใช้เฉพาะข้อความที่วาง ให้พิมพ์ว่า "ไม่ต้องอ่านไฟล์" หรือปิด hook ในการตั้งค่า Codex ได้

</details>

<details>
<summary><strong>การเลือกไฟล์ผ่าน CLI (เลือกได้)</strong></summary>

สำหรับงานอัตโนมัติหรือต้องการควบคุมไฟล์ที่เลือก ให้เปิด Git Bash หรือเทอร์มินัลในโปรเจกต์ แล้วส่งไฟล์ไปกับคำสั่งแรก ตัวอย่างสำหรับโปรเจกต์ที่มี `report.py` และ `totals.py`:

```bash
python "$HOME/.agents/skills/dada-go/scripts/run.py" --file report.py --file totals.py --task "ช่วยรีวิวยอดรวมและยกตัวอย่างถ้ามีจุดที่คำนวณผิด"
```

เปลี่ยนชื่อไฟล์และคำขอให้ตรงกับงาน ใช้ `python3` หากเครื่องเรียก Python 3 ด้วยชื่อนั้น เลือกไฟล์ข้อความ UTF-8 ภายในโปรเจกต์ได้สูงสุด 8 ไฟล์ รวม 24 KiB เมื่อรันในเทอร์มินัล คุณตอบคำถามต่อในแชตเดิมได้ ถ้าต้องการรันครั้งเดียวให้เติม `-- exec` ท้ายคำสั่ง สำหรับงานทั่วไป พิมพ์โจทย์ในแชตได้เลย

</details>

<details>
<summary><strong>การวัดขนาดงาน</strong></summary>

- **งานเล็ก** เช่น แก้ข้อความที่ระบุชัด ใช้ agent ตัวเดียว ถ้าถามว่าโค้ดทำงานอย่างไร จะตอบพร้อมตำแหน่งไฟล์
- **งานขนาดกลาง** เช่น เพิ่มพฤติกรรมในโมดูลเดียว โหลดเฉพาะ skill ที่เกี่ยวข้อง และให้แผนสั้นเมื่อจำเป็น
- **งานใหญ่หรืองานเสี่ยง** เช่น แก้ยอดชำระเงิน สิทธิ์ หรือย้ายข้อมูล วางแผนและกำหนดวิธีพิสูจน์ผลตั้งแต่ต้น อาจแบ่งงานอิสระให้ agent ช่วย

งบประมาณตามขนาดงานเป็นค่าประมาณสำหรับเลือกวิธีทำงาน ถ้าคุณกำหนดเพดานไว้ชัดเจน Dada จะยึดเพดานนั้น Dada เลือกโมเดลตามบทบาท: โมเดลเล็กและเร็วสำหรับค้นหาและสรุป โมเดลกลางสำหรับเขียนโค้ดทั่วไป โมเดลใหญ่สำหรับออกแบบ debug ยาก งานความปลอดภัยหรือการเงิน และใช้คนละโมเดลกับผู้เขียนตอน review บรรทัดเริ่มงานใหญ่จะบอกว่าใช้โมเดลไหนเพราะอะไร การเลือกโมเดลขึ้นกับโปรแกรมที่ใช้ ส่วนแชตหลักใช้โมเดลเดิม

**แหล่งข้อมูล:**
- [บทบาทของโมเดล](skills/dada-go/models.md)
- [ตารางโมเดล งบประมาณ และข้อจำกัด](config.example.md)

</details>

<details>
<summary><strong>คุณภาพมาก่อน</strong></summary>

Dada ไม่ตัดการตรวจที่จำเป็น คำถามที่ต้องถาม test ของ logic เสี่ยง หรือขั้นตอนความปลอดภัยเพื่อประหยัด token และ `scripts/check.sh` จะ fail ถ้ากฎเหล่านี้หายไป

**งานที่ต้องใช้สมองเยอะ:** เช่น ระบบเงิน บัญชี ภาษี security การย้ายข้อมูล concurrency บั๊กที่แก้ 2 รอบแล้วยังไม่หาย หรือเมื่อคุณบอกว่า "think hard" / "ใช้หลายหัว" Dada จะยกระดับด้วย `dada-council`: เริ่มจากโมเดลที่เก่งที่สุดพร้อม effort สูง ถ้ายังไม่ชัดจึงให้ 2 โมเดลคิดแยกกันแล้วให้คะแนนตามเกณฑ์ที่เขียนไว้ก่อน และให้อีกตัวพยายามหักล้างคำตอบด้วยการรันจริง ข้อขัดแย้งตัดสินด้วยการรัน test ไม่ใช่โหวต ไม่เปิดเป็นค่าเริ่มต้น ใช้ helper ไม่เกิน 3 ตัว และบอกเหตุผลที่เปิด พิมพ์ "ปิดหลายหัว" เพื่อปิด

</details>

<details>
<summary><strong>รูปแบบคำตอบ</strong></summary>

คำตอบเป็นข้อสั้นๆ เสมอ ไม่เป็นย่อหน้ายาว: บรรทัดแรกคือผลลัพธ์ แล้วตามด้วยหัวข้อคงที่ ข้ามหัวข้อที่ไม่มีเนื้อหา ตัวอย่าง:

```
เพิ่มปุ่ม Export CSV ในหน้า orders แล้ว
**Done**
- `orders/export.ts`: เพิ่ม `toCsv()`, `OrdersPage.tsx`: ปุ่ม Export
**Evidence**
- `npm test orders` → ผ่าน 14 (ใหม่ 2)
- export ตัวอย่าง 3 รายการ ยอดรวมตรงกับหน้าจอ
**Open**
- ยังไม่ได้ลองกับ orders เกิน 10,000 รายการ
**You**
- เลือกตัวคั่น: semicolon หรือ comma สำหรับผู้ใช้ Excel
```

**ส่วนที่ Dada ลดไม่ได้:** งานเล็ก token ส่วนใหญ่คือ system prompt และ tool ของโปรแกรมเอง MCP server แต่ละตัวเพิ่ม tool เข้าไปด้วย ใน Claude Code ดูสัดส่วนด้วย `/context` ปิด server ที่ไม่ใช้ด้วย `/mcp` ใช้ `/compact` ระหว่างช่วงงาน และใช้ `/model` เลือกโมเดลที่ถูกกว่าสำหรับงานทั่วไป

</details>

---

## ตั้งค่าตามต้องการ

<details>
<summary><strong>การตั้งค่า</strong></summary>

ถ้าจะเปลี่ยนเฉพาะงาน บอกในแชตได้เลย เช่น "ตอบสั้นสำหรับงานนี้" หรือ "งานนี้ใช้ไม่เกิน 30k tokens" ถ้าจะบันทึกให้ใช้ครั้งต่อไป พิมพ์ `dada setup` โดย Dada จะเลือก `.dada/config.md` ของโปรเจกต์ก่อน แล้วจึงดู `~/.dada/config.md` ของผู้ใช้ พร้อมบอกว่าแก้ไฟล์ไหนและเก็บค่าอื่นที่มีอยู่ ถ้าอยากได้คำตอบสั้นต่อเนื่อง ใช้ `/dada-focus` แล้วกลับมาแบบเดิมด้วย `/dada-focus off`

</details>

---

## ดูว่าแต่ละ agent ใช้ model อะไร

<details>
<summary><strong>ระดับ model และการตั้งค่า</strong></summary>

Dada ใช้ระดับ small, medium, large, max ไม่ผูกกับชื่อของเจ้าใดเจ้าหนึ่ง แต่ละโปรแกรมมี preset ตรวจกับเอกสารทางการเมื่อ 2026-12-06:

| โปรแกรม | small | medium | large | max |
| --- | --- | --- | --- | --- |
| Claude Code | haiku | sonnet | opus | fable |
| Codex | gpt-6-luna | gpt-6.2-sol | gpt-6.2-astra | model ของ session |
| ChatGPT, Cursor, OpenBot, อื่นๆ | model ของ session | model ของ session | model ของ session | model ของ session |

ChatGPT และ Cursor เลือก model ในตัวเลือกของโปรแกรมเอง Dada สลับให้ไม่ได้ ชื่อ model เปลี่ยนบ่อย ตารางอยู่ใน [`skills/dada-go/models.md`](skills/dada-go/models.md) และถ้าใน config มีชื่อของอีกเจ้า Dada จะข้ามไป ไม่ส่งไปผิดโปรแกรม ถ้าชื่อใช้ไม่ได้หรืออยากใช้ตัวอื่น ตั้งด้วย prefix ใน `.dada/config.md` (ชนะ preset):

```
openbot.small: fast     # ชื่อ preset ของ OpenBot ใน ~/.openbot/config.json
openbot.large: smart
codex.large: gpt-6.2-astra
claude.max: claude-fable-5-2
```

ดูว่าแต่ละระดับใช้ model อะไร: พิมพ์ "which model" หรือรัน `python3 skills/dada-setup/scripts/which_models.py --host codex` ในโฟลเดอร์ Dada (`claude`, `codex`, `chatgpt`, `openbot`, `cursor`, `other` ถ้าไม่ใส่ `--host` จะเดาจาก environment) อ่านเฉพาะไฟล์ config และแสดงแค่ชื่อ model ไม่แสดง key ส่วน model ที่ใช้อยู่จริงดูจากโปรแกรม: Claude Code `/model`, Codex `/model`, OpenBot `openbot status` หรือ model timeline ใน WebUI, Cursor ที่ตัวเลือก model บรรทัดเริ่มงาน L จะบอกชื่อ model จริงต่อบทบาท เช่น `main: large = opus` หรือ `main: large = session model` ถ้ายังไม่ได้ตั้ง

</details>

---

## งานใหญ่: dada-orchestrate

<details>
<summary><strong>การจัดการงานหลายขั้นตอน</strong></summary>

งานหลายขั้นตอน งานที่ยังไม่ชัด หรืองานข้ามบทบาท ใช้ `dada-orchestrate` เป็นทางเข้า (`/dada-orchestrate`, plugin: `/dada:dada-orchestrate`) คำถามจะตอบเลย งานเล็กที่ชัดส่งให้ `dada-go` ทันที นอกนั้น:

- **ถามให้ครบ** รอบเดียว ไม่เกิน 3 ข้อ แต่ละข้อมีคำตอบแนะนำ ตอบ "yes" คือรับทั้งหมด และตรวจข้อเท็จจริงเองก่อนถาม
- **เขียน brief** ต่องานด้วยแบบฟอร์มคงที่: เป้าหมาย, เสร็จเมื่อ, ขอบเขต, ห้ามแตะ, สิทธิ์, ขนาด, ความเสี่ยง, model ([brief.md](skills/dada-orchestrate/brief.md))
- **แจกงาน** ส่วนที่อิสระให้ worker ได้ไม่เกิน 3 ตัว (economy 1 ตัว) worker ใช้ `dada-go` แบบ worker mode: ไม่ถามคุณ ไม่ขยายขอบเขต ไม่แตก subagent เพิ่ม ข้อสงสัยส่งกลับพร้อมหลักฐาน
- **ตรวจผล** ทุกชิ้นเทียบกับ brief รัน check ที่เกี่ยวข้องครบหนึ่งครั้ง แล้วรายงาน Done / Evidence / Open / You
- **หยุดถาม** เมื่องบหมด ล้มที่จุดเดิม 2 รอบ เป็นขั้นตอนที่ย้อนกลับไม่ได้ หรือจะเปลี่ยน schema, public API หรือ logic เงินนอกขอบเขต

**ทีม:** ตั้ง `team: on` และ `team_roles` ใน `.dada/config.md` เพื่อแจกงานให้ agent หรือคนตามบทบาท ตรวจ commit ที่ merge และ environment ที่ deploy แล้ว และอัปเดตการ์ดหลังมีหลักฐานเท่านั้น ([teams.md](skills/dada-orchestrate/teams.md)) ใช้คนเดียวไม่ต้องตั้งอะไร ตอนนี้ `dada-orchestrate` เป็น skill เดียวที่ model เห็นอัตโนมัติ (คำอธิบายสั้นบรรทัดเดียว ต้นทุนคงที่เท่าเดิม) ส่วน `/dada-go` ใช้ได้เหมือนเดิม

</details>

---

## ให้ local AI เขียนโค้ด (เลือกได้, 2.0)

<details>
<summary><strong>ใช้ local model สำหรับ ticket ที่ชัดเจน</strong></summary>

ถ้าเครื่องมี local model server (Ollama, LM Studio, llama.cpp หรือ server แบบ OpenAI-compatible) Dada ส่ง ticket ที่ชัดเจนให้ local เขียนโค้ดได้ โดย agent หลักเป็นคนวางแผนและ review ถ้าไม่มี local ก็ทำงานเหมือนเดิมทุกอย่าง

- **ตั้งค่า:** พิมพ์ `dada setup` จะตรวจเฉพาะเครื่องนี้ (`dada-local/scripts/detect.py`) แสดงรายชื่อ model แล้วถามครั้งเดียวว่าใช้ตัวไหนเขียนโค้ด
- **ลำดับงาน:** `dada-orchestrate` ถามให้ชัด → `dada-go` วางแผนและเขียน ticket → `dada-local` ให้ local เขียนและรัน test ทีละ ticket → `dada-go` review diff และรัน test ทั้งระบบ
- **ticket gate:** เป้าหมายเดียว ไม่เกิน 3 ไฟล์ มีตัวอย่าง มี test ที่รันได้ มีรายการห้ามแตะ และ context ไม่เกิน 70k (`local.context`) งานออกแบบ debug ที่ยังไม่รู้สาเหตุ security เงินหรือภาษี schema และ migration ไม่ส่ง local ใช้เฉพาะงาน M และ L
- **fallback ทีละ ticket:** ลองซ้ำ 1 ครั้งพร้อม error เต็ม → แตก ticket เล็กลง → agent หลักทำเอง → ถามคุณ ย้อนไฟล์ทุกครั้งก่อน fallback และรายงานว่า ticket ไหนทำบน local ticket ไหน fallback เพราะอะไร
- **ความปลอดภัย:** เรียกได้เฉพาะ `127.0.0.1` หรือ `localhost` ยกเว้นตั้ง `local.allow_remote: on` ไม่ส่งไฟล์ที่น่าจะมี secret หรือ `.env` ปฏิเสธการแก้ไฟล์นอก ticket และถือคำตอบของ model เป็นข้อมูล ไม่ใช่คำสั่ง
- **ใช้ได้ทุกเครื่อง:** ใช้แค่ Python 3.8+ standard library บน Windows, macOS, Linux จาก agent ใดก็ได้ที่รันคำสั่ง shell ได้ ChatGPT บนเว็บไม่มี shell จึงทำงานแบบ 1.9
- **ค่าใช้จ่าย:** ยังไม่ได้วัด Dada จะไม่อ้างว่าประหยัดจนกว่าผล benchmark จริงจะยืนยัน

</details>

---

## ควบคุม browser (เลือกได้, 2.1)

<details>
<summary><strong>Web automation ด้วย dada-computer-use</strong></summary>

`dada setup` ติดตั้ง [dada-computer-use](https://github.com/79garage/dada-computer-use) ให้ได้ด้วย เป็น MCP server ที่ให้ agent เปิด อ่าน และคลิกหน้าเว็บได้ โดยใช้ token น้อยกว่าการส่งภาพหน้าจอมาก

- **ตั้งค่า:** พิมพ์ `dada setup` แล้วตอบว่าใช้ browser control จะรัน `dada-setup/scripts/computer_use.py`: `install` (โหลด release ของ OS นั้นไว้ที่ `~/.dada/bin` หรือใช้ `--from FILE`), `register --host claude|codex|cursor|claude-desktop` (OpenBot จะแสดงค่าที่ต้องกรอกในหน้า MCP), แล้ว `launch` เพื่อ login เว็บที่ใช้ครั้งเดียว
- **ค่าเริ่มต้นที่ปลอดภัย:** ทุกขั้นแสดงแผนก่อนเปลี่ยนอะไร ไฟล์ config มีสำรอง `.bak` browser ใช้ profile ของตัวเองบน port 9333 (ไม่ชน Chrome ที่ใช้ประจำบน 9222) และมี `~/.dada/computer-use-deny.txt` รายชื่อปุ่มที่ agent ห้ามกด (โพสต์ ส่ง ลบ ชำระเงิน)
- **ต้องมี:** Python 3.8+ และไฟล์ release ที่ดาวน์โหลดได้ ระหว่างที่ repo dada-computer-use ยังเป็น private ให้ส่งไฟล์ release เองด้วย `install --from FILE`

</details>

---

## Dada เลือกเทสต์อย่างไร

Dada อ่านเกณฑ์ของงานและ CI ก่อนเลือกเทสต์ตามสิ่งที่เปลี่ยน ส่วนงานที่ใช้ฐานข้อมูลจะลองเทสต์ตัวแทนเพื่อเช็กความพร้อมก่อนรันชุดยาว

**ตัวอย่างละเอียดของ logic การเลือก test:** [ดูตัวอย่างการเลือกเทสต์](https://github.com/79garage/dada/wiki/Choosing-Tests#thai) บน Wiki

---

## อัปเกรดจาก 1.1

ชื่อสกิลสองตัวและคีย์การตั้งค่าหนึ่งตัวเปลี่ยนใน 1.2:

| 1.1 | 1.2 |
| --- | --- |
| `dada` (`/dada`) | `dada-go` (`/dada-go`, plugin: `/dada:dada-go`) |
| `i-have-adhd` (`/i-have-adhd`) | `dada-focus` (`/dada-focus`) |
| config `adhd_mode:` | config `focus_mode:` (คีย์เดิมยังใช้ได้) |

ผู้ใช้ plugin รัน `/plugin update dada@dada` ผู้ที่ติดตั้งจากไฟล์ให้อัปเดตสำเนา repo แล้วรันคำสั่งติดตั้งของโปรแกรมเดิม

---

## การมีส่วนร่วม

ดู [CONTRIBUTING.md](CONTRIBUTING.md) สำหรับแนวทางการมีส่วนร่วมกับ Dada

---

## ความปลอดภัย

สำหรับข้อกังวลด้านความปลอดภัยหรือรายงานช่องโหว่ ดู [SECURITY.md](SECURITY.md)

---

## เครดิต

สำหรับเครดิตและประกาศสัญญาอนุญาตต้นทาง ดู [NOTICE](NOTICE)

---

## สัญญาอนุญาต

[MIT](LICENSE)

---

## เกี่ยวกับผู้สร้าง

**Tapakorn Chuabanlue** เป็นผู้สร้าง Dada และแชร์ข่าวสารเกี่ยวกับ AI และเทคโนโลยี

- Facebook: [Hi-Tech Updates](https://www.facebook.com/hi.tech.updates/)
- YouTube: [@tapakornchuabanlue](https://www.youtube.com/@tapakornchuabanlue)
