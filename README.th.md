# Dada

![วางแผน เขียนโค้ด และตรวจผล](assets/dada-banner.png)

**สกิลเดียวสำหรับงานพัฒนา** สั่งให้ Agent วางแผน แก้บั๊ก ตรวจโค้ด หรือทดสอบด้วยภาษาปกติ แล้วดูหลักฐานว่างานส่วนไหนผ่านและส่วนไหนยังไม่ได้ลอง

[![dada skill](https://img.shields.io/badge/skill-0.0.4-16885e)](https://github.com/79garage/dada/releases/tag/skill-v0.0.4) [![plugin](https://img.shields.io/badge/version-2.2.1-blue)](PLUGIN.th.md) [![Checks](https://github.com/79garage/dada/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/79garage/dada/actions/workflows/check.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

[English](README.md) · [ดาวน์โหลด dada-0.0.4.zip](https://github.com/79garage/dada/releases/download/skill-v0.0.4/dada-0.0.4.zip) · [ค่า SHA-256](https://github.com/79garage/dada/releases/download/skill-v0.0.4/dada-0.0.4.zip.sha256) · [คู่มือติดตั้ง](standalone/README.md#thai) · [คู่มือปลั๊กอิน](PLUGIN.th.md)

<a id="install-codex"></a>
## เริ่มใช้กับ Agent ใหม่

ถ้า **OpenBot** มีสกิล `dada` ในคลังกลางแล้ว ให้ส่งข้อความนี้ครั้งเดียวในแชทของ Agent ตัวใหม่

> ติดตั้งและเปิดใช้สกิล dada ตัวเดียวจากคลังกลางให้ตัวเอง ตั้งให้ใช้กับงานโค้ดอัตโนมัติในพื้นที่ของ Agent นี้ ตรวจเครื่องมือที่มีในโปรเจกต์นี้แล้วบอกว่าอะไรพร้อมใช้ โดยไม่แก้ไฟล์โปรเจกต์

กฎเรียกสกิลจะอยู่ในพื้นที่ของ Agent หากต้องแก้กฎที่ใช้ร่วมกันในคลังโค้ด ให้ขอสิทธิ์ก่อน สกิลใช้โมเดลและสิทธิ์เดิมของ Agent

สำหรับ **Claude Code, Codex หรือโปรแกรมอื่น** ตรวจไฟล์ ZIP กับค่า SHA-256 ด้านบนก่อนแตกไฟล์นอกโปรเจกต์ ติดตั้งโฟลเดอร์ `dada/` ไว้ที่เดียวตาม[คู่มือติดตั้งและย้อนกลับ](standalone/README.md#thai)

## ลองสั่งงานแรก

เปิดเซสชันใหม่ในโปรเจกต์ที่ Agent อ่านได้ แล้วลองพิมพ์

> ช่วยตรวจโค้ดที่เปลี่ยนล่าสุด บอกไฟล์ บรรทัด และตัวอย่างที่ทำให้เกิดข้อผิดพลาด ห้ามแก้ไฟล์

ตรวจว่า Agent เรียกสกิลจริง และแยกผลที่อ่านจากโค้ดออกจากสิ่งที่ทดสอบแล้ว ถ้าโปรแกรมไม่เลือกสกิลเอง ให้เติม “ใช้ dada” หรือเปิดตัวเลือกเรียกอัตโนมัติในพื้นที่นั้น

**ใหม่ใน 0.0.4** · เลือก[เครื่องมือค้นหา](standalone/dada/references/local.md)ตามโจทย์ด้วย Local Code Search 1.0.0 ลองถามว่า “ไล่ขั้นตอนชำระเงินจากหน้าจอถึง API พร้อมอ้างอิงโค้ดแต่ละจุด”

Dada ตรวจว่าระบบเดิมทำได้แค่ไหนก่อนแก้โค้ด ลองถามว่า “จุดไหนที่แก้ไว้ชั่วคราวแต่ยังไม่ได้กำหนดว่าจะกลับมาแก้เมื่อไร” เพื่อใช้[เกณฑ์รีวิว](standalone/dada/references/review.md)ได้ทันทีโดยไม่ต้องลงปลั๊กอินเพิ่ม

## ครั้งแรกทำอะไรได้บ้าง

- ตรวจโฟลเดอร์ Git และสาขา ตรวจว่าระบบค้นหาเชื่อมถูกโครงการ และตรวจไฟล์ SugarBot Pilot
- เมื่อต้องการ ให้ติดตั้งเครื่องมือ Windows ที่ขาดจากชุดที่ได้รับอนุญาตหรือ GitHub และลงทะเบียนเฉพาะโครงการที่อนุญาต โดยรักษาขอบเขตการค้นเดิม
- ทดลองค้นโค้ดและถามโมเดลด้วยโจทย์ตัวอย่างแยกกัน เมื่อส่วนเสริมไม่พร้อม Agent ยังทำงานด้วยเครื่องมือพื้นฐานได้ตามสิทธิ์

ไฟล์สาธารณะมีสกิลเดียว ตัวช่วย Python และคู่มือ โปรแกรมส่วนตัว โมเดล และสิทธิ์เข้าถึงต้องมีแยกต่างหาก

<a id="สกิลทั้งหมด"></a>
## ใช้ปลั๊กอินเดิมอยู่แล้ว

[ปลั๊กอินหลายสกิล](PLUGIN.th.md) มีเลขรุ่น คำสั่ง และระบบทำงานอัตโนมัติของตัวเอง คำสั่ง `install.sh` ใช้ลงชุดปลั๊กอิน ให้ข้ามขั้นตอนนั้นเมื่อต้องการสกิลเดียว โปรแกรมจะเก็บชุดเดิมของคุณไว้

[สกิลหลัก](standalone/dada/SKILL.md) · [เครื่องมือในเครื่อง](standalone/dada/references/local.md) · [Wiki](https://github.com/79garage/dada/wiki#thai) · [ประวัติรุ่น](CHANGELOG.md) · [ร่วมพัฒนา](CONTRIBUTING.md) · [ความปลอดภัย](SECURITY.md) · [เครดิต](NOTICE) · [สัญญาอนุญาต](LICENSE)

สร้างโดย **Tapakorn Chuabanlue** · [Hi-Tech Updates](https://www.facebook.com/hi.tech.updates/) · [YouTube](https://www.youtube.com/@tapakornchuabanlue)
