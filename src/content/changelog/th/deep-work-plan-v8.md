---
title: "DWP v8: spec-first และวงจรปิดครบ"
description: "Deep Work Plan v8 รวมแผน spec-first คลังโค้ดเป็น harness, Loop engineering และประสิทธิภาพที่วัดได้ เพื่อให้แผนที่อนุมัติดำเนินจนเสร็จสมบูรณ์"
date: 2026-11-16
version: "v8 · Loop engineering"
kind: release
lang: th
order: 0
featured: true
sourceLabel: "รุ่น skill v8.0.0"
sourceUrl: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
sourceLinks:
  - label: "รุ่น skill v8.0.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
  - label: "รุ่น skill v8.0.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.1"
  - label: "รุ่น skill v8.0.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.6"
  - label: "รุ่น skill v8.1.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.0"
  - label: "รุ่น skill v8.1.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.1"
  - label: "รุ่น skill v8.1.2"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.2"
  - label: "รุ่น skill v8.1.3"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.3"
  - label: "รุ่น skill v8.1.4"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.4"
  - label: "รุ่น skill v8.1.5"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.5"
  - label: "รุ่น skill v8.1.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.6"
  - label: "รุ่น skill v8.1.7"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.7"
  - label: "รุ่น skill v8.1.8"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.8"
  - label: "รุ่น skill v8.2.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.2.0"
  - label: "LOOP_ENGINEERING.md (เอกสารมาตรฐาน v8)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/spec/LOOP_ENGINEERING.md"
  - label: "Loop engineering ในตัวอ่านข้อกำหนด"
    url: "https://deepworkplan.com/spec/loop-engineering"
  - label: "สคีมา plan-contract/v8"
    url: "https://deepworkplan.com/schema/plan-contract/v8.json"
  - label: "สคีมา journal-event/v8"
    url: "https://deepworkplan.com/schema/journal-event/v8.json"
  - label: "สคีมา plan-snapshot/v8"
    url: "https://deepworkplan.com/schema/plan-snapshot/v8.json"
  - label: "ตัวเขียนคิวแผน (shared/queue.py)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/shared/queue.py"
  - label: "รุ่น skill v7.11.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.11.0"
  - label: "รุ่น skill v7.12.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.12.0"
  - label: "รุ่น skill v7.12.2"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.12.2"
  - label: "herdr-peers v1.3.0"
    url: "https://github.com/DailybotHQ/herdr-peers/releases/tag/v1.3.0"
  - label: "herdr-peers v2.0.0"
    url: "https://github.com/DailybotHQ/herdr-peers/releases/tag/v2.0.0"
  - label: "herdr-peers v2.1.0"
    url: "https://github.com/DailybotHQ/herdr-peers/releases/tag/v2.1.0"
  - label: "coding-agents-kit v1.3.0"
    url: "https://github.com/DailybotHQ/coding-agents-kit/releases/tag/v1.3.0"
  - label: "coding-agents-kit v1.4.0"
    url: "https://github.com/DailybotHQ/coding-agents-kit/releases/tag/v1.4.0"
  - label: "coding-agents-kit v1.5.2"
    url: "https://github.com/DailybotHQ/coding-agents-kit/releases/tag/v1.5.2"
  - label: "devcontainer-kit v1.3.0"
    url: "https://github.com/DailybotHQ/devcontainer-kit/releases/tag/v1.3.0"
---

Deep Work Plan v8 รวมแนวคิดสี่ประการ ได้แก่ การพัฒนาแบบ spec-first คลังโค้ดในฐานะ harness ของเอเจนต์ Loop engineering และประสิทธิภาพที่วัดได้ ประโยคหลักคือ “Spec-first, loop-closed: คลังโค้ดคือ harness และแผนดำเนินต่อเองจนเสร็จ”

## เสาหลักทั้งสี่

1. **Spec-first.** แผนและข้อกำหนดเป็นแหล่งความจริงที่คงทน พร้อมเกณฑ์ยอมรับและด่านตรวจสอบที่ชัดเจน
2. **คลังโค้ดคือ harness.** บริบท เครื่องมือ กฎควบคุม และสถานะที่ทำต่อได้อยู่คู่กับโค้ด เพื่อให้เอเจนต์ต่างกันทำงานจากคลังเดียวกัน
3. **Loop engineering.** แผนที่อนุมัติแล้วสามารถดำเนินตามวงจรชีวิตที่บันทึกไว้จนเสร็จ
4. **ประสิทธิภาพที่วัดได้.** รายงานประสิทธิภาพเป็นไบต์คำสั่งต่อโฟลว์ พร้อมเส้นทางวัดที่เผยแพร่ โดยไม่อนุมานเปอร์เซ็นต์โทเคน

## ความหมายของ Loop engineering

แผนลงทะเบียนผู้นำและลำดับผู้สืบทอด มนุษย์เริ่ม daemon Herdr ซึ่งเป็นตัวเลือกด้วย `herdr-peers autopilot --loop`; การเตือนขอให้ผู้นำทำต่อโดยไม่เพิ่มอำนาจ หากผู้นำไม่อยู่ วงจรสามารถขอให้ผู้สืบทอดที่ระบุไว้รับช่วงได้ เหตุการณ์แผนส่งไปยังตัวแจ้งเตือน Dailybot ของแพ็กได้ และมุมมอง fleet แสดงเอเจนต์กับแผนบนเครื่องที่เปิดใช้งาน มนุษย์ยังเป็นผู้เริ่ม daemon และ Herdr addon เป็นตัวเลือก

## รุ่นที่มีเครื่องมือเหล่านี้

การเสริมความแข็งแกร่งของแพ็ก v7.11.0 และรุ่น v7.12.x ที่ลงทะเบียนแผนและแจ้งเตือนเป็นกลไกฝั่งแผน herdr-peers v1.3.x เพิ่มวงจร รายงาน และมุมมอง fleet; v2.0.0 เพิ่ม brain ของ protocol 2 และตัวอ่านคิว coding-agents-kit v1.3.0 ให้สัญญาเปิดใช้ pick-v2 และ v1.4.0 เพิ่มตัวอัปเดตที่ตรวจสอบแล้ว herdr-peers v2.1.0 อ่าน blocker แบบมีโครงสร้างของ v8 และ coding-agents-kit v1.5.0 เพิ่มการวัดโทเคนที่มีการรายงานเท่านั้น ตัวอธิบาย addon ของแพ็ก 8.0.0 กำหนด herdr-peers v2.1.0, coding-agents-kit v1.5.0 และ devcontainer-kit v1.3.0 ลิงก์รุ่นที่ติดแท็กอยู่ด้านบน แพ็กทำงานได้โดยไม่ต้องมี addon เสริมเหล่านี้

## สัญญา v8

รุ่น 8.0.0 ใช้มาตรฐาน DWP 8.0.0 แผนใหม่สร้างด้วย `plan-contract/v8`; แผน v7, v6 และ v5 คงรุ่นที่บันทึกไว้และย้ายได้ด้วย `refine migrate` ที่ระบุชัดเจนเท่านั้น แผน v8 ยังคงสาย `plan-manifest/v7` และยังรองรับ `journal-event/v7` สำหรับแผนเดิม แหล่งมาตรฐานคือ `LOOP_ENGINEERING.md` พร้อมสคีมาที่เผยแพร่สามรายการ

- **บล็อก `autonomy`.** บล็อกปิดที่เป็นตัวเลือกใน `plan-contract/v8` สำหรับบันทึกอำนาจของวงจรแผน: `stall_budget` (1–10 ค่าเริ่มต้น 3), pane `promptable` (ค่าเริ่มต้น: เฉพาะผู้นำ), เป้าหมาย `notify` (ค่าเริ่มต้น: ไม่มี), `brain` (ค่าเริ่มต้น `false`) และ `queue` (`prompt-lead`, `launch` หรือ `none` ค่าเริ่มต้น `none`) หากไม่มีบล็อก จะใช้ค่าเริ่มต้นทั้งหมดและมนุษย์ยังเป็นผู้แก้ปัญหา
- **Blocker แบบมีโครงสร้าง.** Blocker คือเหตุการณ์ `blocker` ของ `journal-event/v8` ซึ่งสร้างและแก้ไขได้ผ่าน ledger helper เท่านั้น โดยมีงาน เหตุผล บรรทัด `needs` คลาสที่จำเป็น C1–C7 และ resolver ที่เลือกได้ ปฏิเสธ `resolver: lead` สำหรับ C1, C2, C5 และ C6; วงจรจะขอให้ผู้นำแก้เฉพาะ blocker ที่แผนระบุ `resolver: lead` เอง `state.json` เปลี่ยนเป็น `plan-snapshot/v8` พร้อม blocker ที่ทำงานอยู่และสถานะ `blocked` ที่ได้จากข้อมูล; `PROGRESS.md` เริ่มด้วยหัวข้อสี่บรรทัด ได้แก่ เป้าหมาย งานปัจจุบัน การกระทำถัดไป และสิ่งที่ต้องการ
- **คิวแผน.** มีเพียง `shared/queue.py` ของแพ็กหรือมนุษย์ที่เขียน `.dwp/queue.json` (`dwp-queue-v1`) ได้ เมื่ออนุมัติ `create` จะเพิ่มแผน และ daemon Herdr อ่านคิวเท่านั้น คิวมีได้สูงสุด 64 แผน และทำงานทีละแผนต่อคลัง เว้นแต่แผนตั้ง `parallel: true` คิวที่เสียหายจะไม่ขัดจังหวะวงจรชีวิต

## รุ่น 8.1.0: host loops

รุ่น 8.1.0 เป็นการเพิ่มเติมเท่านั้น ตอนนี้แผนทำงานจนเสร็จภายในวงจรของเอเจนต์ตัวเดียวได้: Claude Code `/loop`, Codex `/goal` หรือ CLI แบบ headless ใดก็ได้ผ่าน `shared/loop.sh` (`claude -p`, `codex exec`, `gemini -p`, `cursor-agent -p`, `ak run`) ทุกรอบจะรันขั้นตอนการกระทำถัดไป (`dwp-next-action/v1`) ซึ่งระบุการกระทำเพียงหนึ่งอย่างและจบด้วย `loop: continue` หรือ `loop: stop`; กฎการหยุดชะงักจะบันทึก blocker แทนการวนซ้ำไปเรื่อย ๆ daemon อ่านแผนผ่าน `dwp-plan-status/v1` และ `plan-contract/v8` ได้ `tasks[].routing`, `autonomy.appointment` และ `autonomy.successor_kinds` ที่เป็นตัวเลือกเพิ่มขึ้น ผลการวัด: แผนสองงานทำงานจนเสร็จผ่าน `loop.sh` ด้วย `claude -p` ใน 34 s และด้วย `codex exec` ใน 2 min 25 s; ไม่ได้วัดเซสชัน `/loop` และ `/goal` แบบโต้ตอบ ตัวอธิบาย addon กำหนด herdr-peers v2.4.0, coding-agents-kit v1.6.0, devcontainer-kit v1.4.4, deepworkplan-vim v1.1.1, AI Diff Reviewer v3.4.0 และ Dailybot v3.25.1

## รุ่น 8.1.1: การแก้ไขวงจรที่ทำงานโดยไม่มีคนเฝ้า

รุ่น 8.1.1 เป็นแพตช์จากการตรวจสอบอิสระของพื้นผิววงจร แผน v8 จะไม่แสดงว่าเสร็จแล้วอีกต่อไปขณะที่การปิดงานแบบมีการป้องกันยังค้างอยู่; `plan_status` และ `next_action` ใช้การตรวจสอบความเสร็จสมบูรณ์ร่วมกันหนึ่งชุด ตอนนี้การหยุดชะงักวัดด้วยลายนิ้วมือความคืบหน้า ซึ่งเปิดเผยเป็นฟิลด์ `progress` ที่เพิ่มเข้ามาใน `dwp-next-action/v1` ดังนั้นการปฏิเสธและการรัน gate ที่ล้มเหลวจึงไม่ดูเหมือนความคืบหน้าอีกต่อไป นอก Herdr การรัน `loop.sh` แต่ละครั้งจะได้รับตัวตนเซสชัน เพื่อให้การรันถัดไปรับการส่งต่องานได้ และงบประมาณช่วงว่างของวงจรมีค่าเริ่มต้นเป็น `autonomy.stall_budget` ของแผน การรันแบบ headless จนเสร็จได้รับการยืนยันด้วย `claude -p`, `codex exec`, `cursor-agent -p`, `ak run claude --pick` และ `agy -p` ของ Antigravity; ไม่อ้างว่ามีการรันด้วย Gemini CLI เพราะบัญชีทดสอบลงชื่อเข้าใช้ไม่ได้ การเขียนเอเจนต์จะไม่เขียนระดับนามธรรมเป็น `model:` ของเอเจนต์อีกต่อไป และ verify จะเตือนเมื่อพบเอเจนต์ที่ทำเช่นนั้น ตัวอธิบาย AI Diff Reviewer เปลี่ยนเป็น v3.4.1 รุ่น 8.1.2 เปลี่ยนเฉพาะตัวอธิบาย Dailybot ซึ่งเปลี่ยนเป็น v3.25.2 โดยมีอินเทอร์เฟซเดิมและ 18 ความสามารถ รุ่น 8.1.3 ทำให้ขั้นตอนการกระทำถัดไประบุในสิ่งที่ต้องการของการปิดงาน ถึง invariant ที่ไม่เคยได้รับการประเมินหรือได้รับการประเมินก่อนที่งานจะเริ่ม และระบุว่าการตรวจสอบความพร้อมของตัวจัดลำดับมีไว้จัดอันดับงานเท่านั้น ส่วน authorize และ complete คือจุดหยุด; ไม่มีการเปลี่ยนแปลงอินเทอร์เฟซ รุ่น 8.1.4 นับการมอบหมายงานที่ยังเปิดอยู่แต่ละรายการเป็นรายการแยกของการปิดงานที่ยังค้างอยู่ และเปลี่ยนตัวอธิบาย addon ทุกตัวเป็นรุ่นสุดท้ายของระลอกการเผยแพร่นี้: herdr-peers v2.4.2, coding-agents-kit v1.6.1, devcontainer-kit v1.5.0 และ deepworkplan-vim v1.1.2 8.1.5 เปลี่ยนตัวอธิบาย addon เป็นแพตช์ถัดมา: coding-agents-kit v1.6.2, devcontainer-kit v1.5.1, deepworkplan-vim v1.1.4, Dailybot v3.25.6 และ AI Diff Reviewer v3.4.4

## รุ่น 8.1.6: ปิดช่องโหว่ของการตรวจสอบ

รุ่น 8.1.6 ปิดช่องโหว่ของการตรวจสอบ `ledger.py gate` บันทึกหลักฐานที่สังเกตได้เฉพาะสำหรับการตรวจที่ `gate_intent` ของงานประกาศไว้สำหรับเกณฑ์นั้น โดยเทียบเป็นคำของ shell คำสั่งอื่นใดจะถูกปฏิเสธและไม่มีการบันทึกใด ๆ และการตรวจความสอดคล้องจะไม่ผ่านสำหรับบันทึกที่มีการรันแบบนั้นอยู่แล้ว แผน v8 จะไม่ถูกรายงานว่าเสร็จตราบที่ Final Review ยังค้างอยู่ `done` ของขั้นตอน next-action มีฟิลด์เพิ่มเติม `final_review` (`owed` หรือ `recorded`) และระหว่างที่รีวิวยังค้างอยู่ `loop.sh` จะรันเอเจนต์หนึ่งครั้งด้วยพรอมต์ Final Review แล้วออกด้วยรหัส 7 แทนการรายงานว่าแผนเสร็จสมบูรณ์ ผู้ใช้ข้อมูลที่ตรวจสอบเอาต์พุตนี้กับสำเนาเก่าของ schema `dwp-next-action/v1` ต้องอัปเดตสำเนานั้น `materialize` ของสัญญา v8 ต้องมี `analysis_results/HUMAN_NOTE.md` ซึ่งเป็นคำขอตามต้นฉบับ และการรีวิวแบบมีคำแนะนำถูกกำหนดไว้ก่อนการ materialize คำกล่าวอ้างเรื่องความพกพาได้ระบุระดับหลักฐานแยกตามเอเจนต์ และระบบอัตโนมัติของการออกรุ่นติดตั้งด้วย skills CLI 1.11.0 ซึ่งปฏิเสธ `--force` รุ่น 8.1.7 ย้าย descriptor ของแอดออนไปที่ coding-agents-kit v1.7.0, devcontainer-kit v1.5.2 และ Dailybot v3.25.7 รุ่น 8.1.8 เปลี่ยนเฉพาะเวอร์ชันที่ descriptor ปักหมุดไว้ ได้แก่ herdr-peers v2.4.3, AI Diff Reviewer v3.4.5, coding-agents-kit v1.7.1 และ devcontainer-kit v1.5.3

## รุ่น 8.2.0: รูปภาพและเสียง และตัวแก้ไขใหม่

รุ่น 8.2.0 รองรับรุ่นใหม่ของผลิตภัณฑ์ส่วนเสริมสี่ตัว โดยไม่มีการเปลี่ยนแปลงสัญญาหรือ schema ตัวอธิบายปักหมุด coding-agents-kit v1.8.0, herdr-peers v2.6.0, deepworkplan-vim v2.0.1 และ devcontainer-kit v1.6.0

- **รูปภาพและเสียงในแผน** งานที่ระบุชื่อไฟล์ที่ต้องสร้างสามารถให้บัญชี Codex สร้างไฟล์เหล่านั้นด้วย `ak image` หรือ `ak audio` หรือขอจากเอเจนต์ peer ผ่าน Herdr ได้ โดยต้องมีการอนุญาต `agent_delegation` ของแผนและบัญชี Codex ที่ลงชื่อเข้าใช้ด้วย ChatGPT ส่วนเสียงต้องมีปลั๊กอิน Sound ด้วย ชุดเครื่องมือตรวจว่าไฟล์สมบูรณ์ ไม่ได้ตรวจว่าภาพหรือเสียงออกมาถูกต้องเหมาะสม
- **เทิร์นต่อเนื่อง** ตราบใดที่งานยังเปิดอยู่ lead ส่งคำแก้ไขไปยังผู้รับมอบหมายแบบ headless ได้ด้วย `ak run --resume` ใน worktree เดิม
- **DeepWorkPlan Vim 2** เป็นตัวแก้ไขใหม่สำหรับตรวจทานสิ่งที่เอเจนต์เปลี่ยนแปลง ภายใต้สัญญาอนุญาต MIT และไม่มีปลั๊กอิน ไม่มีตัวเรียกดูแผน มุมมอง lane หรือการดูตัวอย่าง Markdown เอเจนต์จึงอัปเกรดเวอร์ชัน 1 ที่ติดตั้งไว้เฉพาะหลังจากได้รับคำตอบตกลงอย่างชัดแจ้งเท่านั้น
- **Windows** helper ของ herdr-peers และ autopilot ทำงานแบบเนทีฟบน Windows
- **คำเตือนที่ชัดเจนขึ้น** หากผลิตภัณฑ์ `vim` หรือ `devcontainer` ที่ติดตั้งไว้มีอินเทอร์เฟซที่ pack ไม่รองรับ ตอนนี้จะแสดงคำเตือนของมัน ก่อนหน้านี้จะเงียบไป

รุ่นสุดท้ายของ v7 คือ **7.12.2**.

รุ่น skill ที่ติดตั้ง: **8.2.0**.
