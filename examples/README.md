# Examples

These conversations illustrate the workflow. The commands and output below are examples, not measurements from a live project.

## A clear first task

> **User** — Fix “Recieve” on the signup button.

> **Dada** — The signup button now says “Receive”. I checked the rendered button with `npm test -- signup`. The label assertion passed.

## One decision before an unattended run

> **ผู้ใช้** — เพิ่มปุ่มส่งออก CSV ในหน้าคำสั่งซื้อ ถามเรื่องที่ต้องตัดสินใจตอนต้น แล้วทำจนดาวน์โหลดและตรวจไฟล์ได้

> **Dada** — หน้าเดิมกรองคำสั่งซื้อตามสถานะและวันที่ได้ ต้องการส่งออกเฉพาะแถวที่เห็นในหน้านี้ หรือทุกแถวที่ตรงตัวกรอง? ผมแนะนำทุกแถวที่ตรงตัวกรอง เพื่อให้รายงานครบแม้ข้อมูลแบ่งหน้า ผมจะใช้สิทธิ์เดียวกับหน้ารายการและตรวจไฟล์ที่ดาวน์โหลดด้วยชุดข้อมูลที่มีสองหน้า

> **ผู้ใช้** — ใช้ทุกแถวที่ตรงตัวกรอง ทำให้จบได้เลย

> **Dada** — ปุ่มส่งออกดาวน์โหลดคำสั่งซื้อทั้งสองหน้าที่ตรงตัวกรองได้แล้ว ทดสอบไฟล์ที่ดาวน์โหลดด้วย `npm test -- orders-export` ได้สองแถวตามที่คาด และไม่มีคำสั่งซื้อที่อยู่นอกช่วงวันที่

## A payment bug

> **User** — Checkout sometimes charges twice. Find and fix it.

> **Dada** — I traced the retry path. A payment change is high risk (L). I propose reproducing a retry against the local payment stub, fixing the duplicate charge, then verifying that repeated attempts create one charge. This covers new checkouts. Existing charges would need a separate reconciliation decision. Shall I proceed with the local fix?

> **User** — Yes. Handle new checkouts and run it through verification.

> **Dada** — Retrying a checkout now reuses its original payment request. The regression test observed two charges before the fix and one afterward. I reran it with `npm test -- checkout-retry` and the checkout suite passed. Existing transactions were outside the agreed scope.

## Short replies

> **User** — /dada-focus
>
> **Dada** — Focus mode on.

## Ordinary Codex chat

The [1.5.0 release](https://github.com/79garage/dada/releases/tag/v1.5.0) includes the preview benchmark report and its per-chat evidence. The release ships the same file selector alongside the public Claude token-saving instructions. For Claude, `scripts/bench.py` estimates the fixed instruction overhead and the short startup reminder. A real Claude session can be measured with `/cost`.

In the 1.5.0 preview trial, the user supplied a task in Thai or English. Codex received the original text. Dada selected local excerpts through a native UserPromptSubmit hook. Four tasks ran twice per arm on Codex CLI 0.144.6 with gpt-5.6-luna at low effort. The CSV task resumed the same chat after one reply.

| Four tasks, two runs each | Ordinary Codex | Dada |
| --- | ---: | ---: |
| Passed | 5/8 | 7/8 |
| Uncached input | 93,424 | 74,895 |
| Cached input | 594,688 | 113,536 |
| Output | 8,303 | 3,194 |
| Total tokens | 696,415 | 191,625 |
| Total for five pairs where both passed | 445,398 | 132,957 |

Total tokens fell 72.5% across all attempts and 70.1% on the five jointly successful pairs. Both arms missed a tie-break explanation once. In two Dada runs the assistant asked both open questions together, then returned the correct sorted CSV. Four hidden tests checked each proposed code replacement. The additional direct-edit task hit the host's write restrictions in both arms. On a separate question about Dada's own installation script, automatic selection produced the correct answer and reduced total tokens by 44.6%. Caching, task scope and the model affect results. These counts measure tokens, not money or subscription quota.

## Claude Code measurement

On 6 December 2026 we ran two tasks twice per setup with `claude -p` on Sonnet, each setup in its own empty config: no skills, Dada 1.6.2, and pstack. S was a one-line bug fix and M a small feature with a test. All 12 runs passed hidden tests. Medians:

| Task | Setup | Cost | Total tokens | vs no skills |
| --- | --- | ---: | ---: | ---: |
| S | No skills | $0.041 | 91.7k | |
| S | Dada | $0.042 | 92.4k | +3% |
| S | pstack | $0.072 | 132.0k | +76% |
| M | No skills | $0.084 | 163.3k | |
| M | Dada | $0.092 | 204.0k | +9% |
| M | pstack | $0.111 | 203.7k | +31% |

Dada cost slightly more than no skills, not less. No run invoked a Dada skill, so the difference came from the startup line and the skill listing that ride along on every turn, plus turn count (M: 15.5 turns with Dada, 14 without). The two Dada M runs cost $0.077 and $0.106, so a few percent is within run-to-run noise. Earlier "cheaper than plain Claude" figures for 1.5 and 1.6 came from a cost simulation, not from runs, and this measurement does not support them. L tasks are not measured yet.

1.7.0 removed the default startup line and fixed the two habits that added turns (hidden test failures, search before every read). Re-measured the same way, median of 3 runs, all passed:

| Task | No skills | Dada 1.7.0 | pstack |
| --- | ---: | ---: | ---: |
| S | $0.041 | $0.037 (−9%) | +66% |
| M | $0.085 | $0.082 (−3%) | +34% |

Turns and tool calls were the same as with no skills. The Dada difference is within run-to-run noise, so the honest reading is "no longer costs more", not "saves". No run invoked a Dada skill, so this measures the cost of having Dada installed, not of its playbooks.

## Codex file input trial

On 6 December 2026 we ran four tasks twice per configuration using Codex CLI 0.144.6, GPT-5.6-Luna and low reasoning effort. Each arm used fresh, equivalent workspaces. The tasks were to trace a sorted list, propose a Python function, review a two-module report, and ask two product questions before returning a CSV in the same conversation. We checked answers against expected results and ran four hidden tests on each proposed function.

| Configuration | Passed | Uncached input | Cached input | Output | Total tokens |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ordinary Codex | 7/8 | 77,541 | 435,200 | 5,986 | 518,727 |
| Dada skill called in chat | 8/8 | 113,412 | 500,736 | 7,683 | 621,831 |
| Codex with the same numbered file contents in the first message | 8/8 | 51,612 | 184,192 | 3,762 | 239,566 |
| Dada CLI file input | 7/8 | 88,664 | 97,024 | 3,495 | 189,183 |

The CLI file-input route used 63.5% fewer total tokens than ordinary Codex. Restricting the comparison to the seven pairs that both passed gives 58.5% fewer (175,128 versus 422,402). Each missed the same list-ordering case once. When ordinary Codex also received the files up front, Dada's reduction was 21.0% and ordinary Codex passed one extra case. Dada file input used more uncached input than ordinary Codex across these runs. These figures measure model tokens including cache hits; they do not measure billing or subscription quota.

In the ask-once CSV task, both repetitions produced the correct artifact after one user reply, using 58,425 tokens in total with Dada file input versus 158,150 with ordinary Codex. The direct-edit validation on a separate fixture was blocked by the host's read-only policy in both arms, so these results establish savings for the tested read, review and returned-artifact workflows only.
