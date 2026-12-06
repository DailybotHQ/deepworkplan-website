---
title: Trạng thái kế hoạch
description: "Lớp trạng thái kế hoạch v5 (manifest.json, state.json, bản ghi cổng) và snapshot từ nhật ký với lược đồ riêng cho kế hoạch v6, v7, v8."
order: 8
lang: vi
section: State
---

# Trạng thái kế hoạch

> **Phạm vi phiên bản:** Trang này đặc tả **lớp trạng thái v5**, mà các kế hoạch v5 giữ trong suốt vòng đời của chúng. Các kế hoạch được tạo bởi gói hiện tại (DWP 8.0.0, bản phát hành `v8.0.0`) dùng [lớp bản ghi](/spec/record-layer) thay thế. Trong kế hoạch v6 và v7, hợp đồng kết quả (`contract.json`) là thẩm quyền, nhật ký chỉ ghi thêm (`journal.ndjson`) là nguồn chân lý, còn `state.json` là snapshot dẫn xuất theo `plan-snapshot/v6`. Trong kế hoạch v8, snapshot tuân theo `plan-snapshot/v8`. Ledger tái tạo tệp bằng `ledger.py project`; MUST NOT chỉnh sửa thủ công.

## Lớp trạng thái nào áp dụng

| Thế hệ kế hoạch | Nguồn chân lý | `state.json` | Schema |
| --- | --- | --- | --- |
| v5 (và các kế hoạch v1/v2 cũ hơn) | kế hoạch markdown, với lớp JSON này là phép chiếu của nó | được agent ghi tại các điểm giao thức bên dưới | [`plan-manifest/v5`](https://deepworkplan.com/schema/plan-manifest/v5.json), [`plan-state/v5`](https://deepworkplan.com/schema/plan-state/v5.json) (v1 và v2 vẫn hợp lệ cho các kế hoạch cũ hơn) |
| v6 và v7 | hợp đồng cộng với nhật ký chỉ ghi thêm | một snapshot được chiếu từ nhật ký, không bao giờ ghi bằng tay |  [`plan-manifest/v7`](https://deepworkplan.com/schema/plan-manifest/v7.json), [`plan-contract/v7`](https://deepworkplan.com/schema/plan-contract/v7.json), [`journal-event/v7`](https://deepworkplan.com/schema/journal-event/v7.json) (hoặc các bản tương đương v6) |
| v8 | hợp đồng cộng với nhật ký chỉ ghi thêm | một snapshot được chiếu từ nhật ký, không bao giờ ghi bằng tay |  [`plan-manifest/v7`](https://deepworkplan.com/schema/plan-manifest/v7.json), [`plan-contract/v8`](https://deepworkplan.com/schema/plan-contract/v8.json), [`journal-event/v8`](https://deepworkplan.com/schema/journal-event/v8.json), [`plan-snapshot/v8`](https://deepworkplan.com/schema/plan-snapshot/v8.json) |

Kế hoạch v8 dùng `plan-manifest/v7` cùng `plan-contract/v8`, `journal-event/v8` và `plan-snapshot/v8`; schema manifest và journal-event v7 vẫn được hỗ trợ cho kế hoạch hiện có.
Một kế hoạch không bao giờ đổi thế hệ một cách ngầm định: kế hoạch v5 giữ các quy tắc này, và việc chuyển một kế hoạch sang v6 là một lần di chuyển tường minh, có xem trước ([Lớp bản ghi](/spec/record-layer#coexistence-and-migration)). Nguồn chính thức: [V6_LIFECYCLE.md](https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.1.4/skills/deepworkplan/spec/V6_LIFECYCLE.md) · [V7_CONTRACT.md](https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.1.4/skills/deepworkplan/spec/V7_CONTRACT.md).

**Phiên bản 5.0.0. Trạng thái: Ổn định.** Tài liệu này đặc tả lớp trạng thái kế hoạch có thể đọc bằng máy của phương pháp luận Deep Work Plan, nay đã được căn chỉnh với phiên bản riêng của chuẩn DWP — việc đánh số lại không làm suy yếu bất kỳ yêu cầu hiện có nào. Bản sửa đổi này cũng ghi lại bộ cập nhật trạng thái được bảo vệ, việc công bố kế hoạch đã kiểm chứng, và các quy tắc về tính trung thực của bằng chứng mà một kế hoạch đã hoàn tất phải thỏa mãn (xem bên dưới). Các từ khóa MUST, MUST NOT, SHOULD, SHOULD NOT và MAY được diễn giải như mô tả trong RFC 2119.

Hai thành phần JSON — `manifest.json` (danh tính tĩnh của kế hoạch) và `state.json` (trạng thái thực thi trực tiếp theo tác vụ bao gồm kết quả cổng kiểm chứng) — mà mọi kế hoạch CÓ THỂ (MAY) mang theo bên cạnh các tệp markdown, và mà thực thi không có giám sát (xem [Giao thức agent](/spec/agent-protocol#execution-profiles)) và các không gian làm việc không có git (xem [Các kiểu hình](/spec/archetypes) §3) PHẢI (MUST) mang theo.

Kế hoạch markdown vẫn là **nguồn chân lý mà con người đọc được**. Lớp JSON là một **phép chiếu dẫn xuất**: nó được agent tái tạo tại các điểm giao thức xác định, không bao giờ được chỉnh tay, và không bao giờ được phép ngầm bất đồng với markdown. Mục đích của nó là khả năng tương thao — lint, kiểm tra tính tuân thủ, diff, dashboard, khám phá registry và đồng bộ hóa với hạ tầng phiên bên ngoài — không cái nào trong số đó có thể xây dựng đáng tin cậy trên văn xuôi.

## Lý do tồn tại

Qua v1.1, các kế hoạch chỉ là markdown văn xuôi. Điều đó giữ cho chúng có thể kiểm tra và độc lập với agent, nhưng không để lại thứ gì một công cụ có thể kiểm tra, diff, hay tiêu thụ: không có cổng tuân thủ, không phát hiện desync giữa `README.md` và `PROGRESS.md`, không có cách để một daemon hay cloud session biết trạng thái của một kế hoạch mà không phải phân tích văn xuôi. v1.2 thêm phép chiếu JSON mà không hạ cấp markdown — phép chiếu được dẫn xuất từ markdown, theo cách tương tự một lockfile được dẫn xuất từ manifest.

## Vị trí đặt

Một kế hoạch sử dụng lớp trạng thái có bố cục sau:

```text
.dwp/plans/PLAN_{name}/
├── README.md            ← nguồn chân lý mà con người đọc (không thay đổi)
├── PROGRESS.md          ← nhật ký tường thuật (không thay đổi)
├── PROMPTS.md           ← không thay đổi
├── manifest.json        ← danh tính tĩnh (được ghi tại lúc vật liệu hóa)
├── state.json           ← trạng thái trực tiếp (được ghi lại tại các điểm giao thức)
├── analysis_results/
└── {N}.task_{...}.md
```

`manifest.json` PHẢI được ghi đúng một lần, khi luồng `create` vật liệu hóa kế hoạch, và KHÔNG ĐƯỢC thay đổi sau đó trừ khi có một lần di chuyển phiên bản spec được ghi lại trong `PROGRESS.md`.

`state.json` PHẢI được agent ghi lại tại mỗi điểm giao thức sau: vật liệu hóa kế hoạch (tất cả tác vụ `pending`), khởi đầu tác vụ (`in_progress`), mỗi lần chạy cổng kiểm chứng (bản ghi cổng được thêm hoặc cập nhật), và hoàn tất tác vụ (`completed`, như một phần của giao thức hoàn tất tác vụ trong [Đặc tả DWP](/spec/dwp-specification#task-completion-protocol)), một điểm kiểm tra trước bất kỳ gián đoạn có kế hoạch nào, và một lần dừng `blocked`.

Cả hai tệp PHẢI được ghi nguyên tử: ghi vào một tệp tạm thời trong cùng thư mục, sau đó đổi tên đè lên đích. Một lần ghi bị lỗi KHÔNG ĐƯỢC để lại một tệp JSON bị cắt bớt.

## Khi nào lớp là bắt buộc

- Đối với thực thi **tương tác** trong một git repository, lớp trạng thái ĐƯỢC KHUYẾN NGHỊ (RECOMMENDED) cho các kế hoạch mới và TÙY CHỌN (OPTIONAL) cho các kế hoạch trước v1.2. Một kế hoạch không có nó vẫn tuân thủ.
- Đối với thực thi **không có giám sát**, lớp trạng thái là BẮT BUỘC (REQUIRED).
- Trong một **không gian làm việc agent** không có git, lớp trạng thái là BẮT BUỘC: `state.json` mang thông tin phục hồi mà git log mang trong một repository.

## `manifest.json` — danh tính kế hoạch

```json
{
  "schema": "https://deepworkplan.com/schema/plan-manifest/v5.json",
  "spec_version": "5.0.0",
  "name": "PLAN_001_payment_webhooks",
  "title": "Add payment webhook handling",
  "archetype": "individual",
  "rigor": "standard",
  "plan_format": "full",
  "created_at": "2026-06-09T14:00:00Z",
  "created_by": { "agent": "claude-code", "model": "claude-fable-5" },
  "tags": ["backend", "payments"],
  "task_count": 7,
  "parent_plan": null
}
```

`schema`, `spec_version`, `name`, `archetype`, `rigor`, `created_at`, `task_count` và `plan_format` là BẮT BUỘC (REQUIRED).

`archetype` PHẢI là một trong `individual`, `orchestrator-hub`, `agent-workspace`.

`rigor` PHẢI là một trong `micro`, `standard`, `deep` (xem [Tỷ lệ rigor](/spec/dwp-specification#proportional-rigor)).

`plan_format` PHẢI (MUST) là một trong `lite`, `full` — biểu diễn được chọn lúc tạo (xem [Kế hoạch Lite](/spec/lite-plans)). Nó không thể thay đổi ở cấp manifest: một lần nâng cấp sau đó từ Lite lên Full được ghi lại trong `state.json`, không bao giờ bằng cách ghi đè lên manifest.

`parent_plan` liên kết một kế hoạch con với kế hoạch điều phối của nó (`{repo}:{plan_name}`, hoặc `null`).

`created_by` NÊN (SHOULD) xác định agent tạo và mô hình. Nó KHÔNG ĐƯỢC chứa bí mật, token, hay định danh người dùng ngoài tên hiển thị.

## `state.json` — trạng thái thực thi trực tiếp

```json
{
  "schema": "https://deepworkplan.com/schema/plan-state/v5.json",
  "plan": "PLAN_001_payment_webhooks",
  "updated_at": "2026-06-09T16:42:10Z",
  "updated_by": { "agent": "claude-code", "model": "claude-fable-5" },
  "status": "in_progress",
  "completed_count": 2,
  "task_count": 7,
  "format": "full",
  "materialization": "ready",
  "approval": "approved",
  "promotion": null,
  "tasks": [
    {
      "id": 1,
      "locator": { "kind": "file", "value": "1.task_webhook_endpoint.md" },
      "title": "Create webhook endpoint",
      "status": "completed",
      "started_at": "2026-06-09T14:10:00Z",
      "completed_at": "2026-06-09T15:02:33Z",
      "commit": "a1b2c3d",
      "gates": [
        {
          "command": "pnpm run test",
          "passes": true,
          "exit_code": 0,
          "last_run": "2026-06-09T15:01:50Z",
          "evidence": "42 passed, 0 failed"
        }
      ],
      "outcome": {
        "tried": ["raw body parsing via middleware"],
        "failed": ["initial signature check used wrong header"],
        "worked": "verify signature against X-Sig header before JSON parse",
        "notes": "stripe-style HMAC; see analysis_results/webhook_notes.md"
      }
    },
    {
      "id": 3,
      "locator": { "kind": "file", "value": "3.task_retry_queue.md" },
      "title": "Add retry queue",
      "status": "in_progress",
      "started_at": "2026-06-09T16:30:00Z",
      "gates": []
    }
  ],
  "checkpoint": {
    "task": 3,
    "step": "instructions:4",
    "at": "2026-06-09T16:42:10Z",
    "note": "queue table migrated; worker loop not yet wired"
  },
  "blocked": null
}
```

Các mục nhập tác vụ của một kế hoạch Lite dùng một `locator` kiểu `inline` trỏ đến neo của tác vụ trong `README.md` thay vì một tệp riêng biệt — mọi thứ khác về mục nhập (gates, outcome, status) hoạt động theo cùng một cách:

```json
{
  "format": "lite",
  "materialization": "ready",
  "approval": "pre_approved",
  "promotion": null,
  "tasks": [
    {
      "id": 2,
      "locator": { "kind": "inline", "value": "#task-2" },
      "title": "Add retry queue",
      "status": "pending",
      "gates": []
    }
  ]
}
```

### Định dạng, vật liệu hóa, phê duyệt và nâng cấp

`format` PHẢI (MUST) là một trong `lite`, `full` và phản ánh `plan_format` của manifest — có thể thay đổi ở đây, khác với manifest, vì một kế hoạch Lite CÓ THỂ (MAY) sau đó nâng cấp lên Full. `materialization` PHẢI (MUST) là một trong `materializing` (thư mục kế hoạch đang được ghi), `ready` (quá trình vật liệu hóa đã hoàn tất), hoặc `promoting` (một lần nâng cấp từ Lite lên Full đang diễn ra). `approval` PHẢI (MUST) là một trong `pending`, `approved`, `pre_approved`; nó là TÙY CHỌN (OPTIONAL) trong schema này để một kế hoạch được viết trước khi trường này được ghi nhận vẫn hợp lệ — khi vắng mặt, coi hàng `Approval` của README là giá trị, và `pending` khi cả hai đều không có mặt. `promotion` là `null` bên ngoài một lần nâng cấp, hoặc một đối tượng ghi lại ý định và các tác vụ đích của việc nâng cấp trong khi `materialization` là `promoting`. Xem [Kế hoạch Lite](/spec/lite-plans) để biết toàn bộ vòng đời mà các trường này mã hóa.

### Các mục nhập tác vụ

Mỗi tác vụ — một tệp riêng biệt trong một kế hoạch Full, hoặc một bản ghi `{#task-N}` nội tuyến trong một kế hoạch Lite — PHẢI (MUST) có đúng một mục nhập trong `tasks`, được đánh khóa bằng số của nó (`id`) và `locator` của nó. `locator.kind` PHẢI (MUST) là `file` (Full — `value` là tên tệp của tác vụ) hoặc `inline` (Lite — `value` là neo của tác vụ, `#task-N`).

`status` PHẢI là một trong `pending`, `in_progress`, `completed`, `blocked`, `skipped`. `skipped` chỉ hợp lệ khi người dùng đã loại bỏ rõ ràng tác vụ khỏi phạm vi qua `refine`; `state.json` KHÔNG ĐƯỢC dùng để bỏ qua công việc một cách lặng lẽ.

Một mục nhập `completed` PHẢI mang `completed_at` và, nơi kế hoạch commit, băm `commit` ngắn — đây là liên kết truy xuất nguồn gốc từ kế hoạch tới mã.

### Bản ghi cổng

Mỗi lần chạy một lệnh kiểm chứng NÊN được ghi lại dưới dạng bản ghi cổng: `command`, `passes` (boolean), `exit_code`, `last_run`, và một chuỗi `evidence` ngắn có thể đọc được bởi con người (một dòng tóm tắt hoặc một đường dẫn dưới `analysis_results/` nội bộ của plan (bên trong thư mục riêng của plan, không bao giờ ở thư mục gốc của repo), không bao giờ là đầu ra lệnh đầy đủ).

Một tác vụ KHÔNG ĐƯỢC đánh dấu `completed` trong `state.json` trong khi bất kỳ bản ghi cổng nào của nó có `passes: false` mà không có lần chạy đạt sau đó. Các bản ghi cổng là tương đương máy của "không bao giờ đánh dấu hoàn tất mà không có bằng chứng" — mô hình của một cờ `passes` cho mỗi mục bảo vệ khỏi việc hoàn tất sớm.

### Bản ghi kết quả là bộ nhớ theo sự kiện

Một tác vụ `completed` NÊN mang một bản ghi `outcome`: những gì đã `tried`, những gì đã `failed`, những gì đã `worked`, và `notes` tự do. Giữ mỗi mục một dòng.

Các bản ghi kết quả biến một kế hoạch đã hoàn tất thành **bộ nhớ theo sự kiện** có thể truy xuất: một agent (hay một nền tảng lập chỉ mục bộ nhớ) có thể về sau nhớ lại cách một vấn đề được giải quyết, không chỉ là nó đã được giải quyết. Chúng nuôi các quyết định về skill ngay trong tác vụ và bước đối chiếu skill của Final Review, vốn đọc chúng khi khai thác các mô hình. Trên các nền tảng như Hermes lập chỉ mục bộ nhớ agent, các bản ghi kết quả trong `state.json` làm cho các kế hoạch đã hoàn tất trực tiếp có thể truy xuất qua các phiên tương lai.

### Điểm kiểm tra và trạng thái bị chặn

`checkpoint` ghi lại điểm tiếp tục chi tiết nhất bên trong tác vụ hiện tại: `id` tác vụ, bộ định vị `step` tự do, dấu thời gian, và một ghi chú một dòng. Một agent NÊN cập nhật nó mỗi khi nó tạm dừng bên trong một tác vụ; nó PHẢI cập nhật nó trước bất kỳ gián đoạn có kế hoạch nào trong chế độ không có giám sát.

`blocked` là `null` hoặc `{ "task": N, "reason": "...", "since": "...", "needs": "..." }`. Một agent không có giám sát gặp phải điều kiện dừng PHẢI điền vào `blocked` trước khi dừng — đây là cách nhịp tim tiếp theo của daemon, hoặc một con người, biết tại sao kế hoạch dừng lại.

## Phép chiếu và điều hòa

Markdown PHẢI thắng mọi bất đồng. Nếu `state.json` nói tác vụ 4 là `completed` nhưng README kế hoạch hiển thị một ô trống, tệp trạng thái đã lỗi thời.

Một agent tiếp tục PHẢI so sánh danh sách ô chọn README với `state.json` trước khi tiếp tục. Khi desync, nó PHẢI tái tạo `state.json` từ markdown (và git log, nơi có sẵn), ghi lại sự điều hòa trong `PROGRESS.md`, và chỉ sau đó tiếp tục.

Sub-skill `verify` PHẢI coi desync là một phát hiện tuân thủ: báo cáo tác vụ nào bất đồng và theo hướng nào.

Các công cụ khác ngoài agent thực thi PHẢI coi cả hai tệp JSON là chỉ đọc.

## Cập nhật trạng thái được bảo vệ

Các lần ghi tiến độ thông thường đi qua một bộ cập nhật có mục tiêu đi kèm skill, thay vì viết lại toàn bộ tệp. Nó từ chối thẳng thừng trạng thái sai định dạng, và từ chối đánh dấu một tác vụ là `completed` mà không có bằng chứng cổng khác rỗng đi kèm — một dạng `--gate-json` có sẵn cho một lệnh mà đầu ra của nó chứa ký tự pipe, và bộ cập nhật chấp nhận cùng đối tượng cổng đóng được mô tả ở trên. Các lần thử lại chỉ thay thế lệnh của chính nó; một lệnh khác giữ bản ghi riêng của nó. `--block-reason` ghi lại một điểm chặn; `--resolve-blocker` chỉ giải quyết điểm chặn của tác vụ hiện tại, không bao giờ của tác vụ khác. Công việc bị bỏ qua không bao giờ có thể làm một kế hoạch thành `completed`. `--reopen-reason` ghi lại ý định của người gọi để sửa đổi kế hoạch thông qua `refine` — sự sửa đổi và bất kỳ bằng chứng nào nó làm mất hiệu lực PHẢI được ghi lại trong nhật ký tác vụ trước tiên. `--expected-sha256` từ chối một lần ghi đối với một ảnh chụp trạng thái đã lỗi thời. Một thư mục `.lock` hợp tác tuần tự hóa các bên ghi đồng thời; khóa của một bên ghi bị crash PHẢI được kiểm tra trước khi gỡ bỏ, và không có sự bảo vệ nào được tuyên bố chống lại một trình soạn thảo bỏ qua hoàn toàn khóa đó. Các bản ghi này khẳng định kết quả — bản thân chúng không chứng minh rằng một lệnh đã thực sự chạy, hay rằng đầu ra của nó đã được chấp nhận về mặt ngữ nghĩa.

## Công bố kế hoạch đã kiểm chứng

Trước khi công bố hoàn tất, các nhật ký tác vụ đã hoàn thành (mỗi cái mang **Skills disposition** riêng và, trong Final Review, **Documentation decision** riêng), chỉ mục README, và `PROGRESS.md` PHẢI được viết từ các kết quả nguồn và chấp nhận đã đạt được thực sự. Tác vụ cuối cùng của kế hoạch sau đó đóng lại qua bộ hoàn tất hóa đi kèm skill: quá trình chuyển đổi cuối cùng của nó xác minh ứng viên đã hoàn thành đối chiếu với mọi hiện vật của kế hoạch trước khi ghi trạng thái, xác minh các tệp sau đó, và ghi lại một biên nhận `analysis_results/FINALIZATION.json`. Một cổng đạt được bịa đặt KHÔNG ĐƯỢC làm cơ sở cho quá trình chuyển đổi này — biên nhận là bằng chứng bên ngoài về những gì thực sự đã được kiểm tra, không bao giờ là điều kiện tiên quyết của chính nó. `bash ../verify/conformance.sh --plan PLAN_name` chạy tiếp theo, đối chiếu với các hiện vật thực tế trên đĩa.

Một lần công bố bị gián đoạn để lại một dấu hiệu `.finalizing.json`; việc kiểm chứng bình thường thất bại cho đến khi bằng chứng được kiểm tra và công cụ khôi phục thành công đối với cùng ứng viên đó — không có gì tiếp tục một lần công bố dựa trên phỏng đoán. Một khóa hợp tác đã lỗi thời đòi hỏi xác nhận rằng không còn bên ghi nào đang hoạt động trước khi gỡ bỏ. Không có gì trong lớp này thực hiện commit, push, chạy một lệnh cổng đã lưu trữ, hay âm thầm sửa chữa markdown của kế hoạch. Một trình thông dịch Python bị thiếu sẽ cho ra `UNVERIFIED`, không bao giờ là `completed`.

## Tính trung thực của bằng chứng và các sửa đổi

Mỗi thay đổi đối với phạm vi, tiêu chí chấp nhận, hoặc việc hoãn của một tác vụ mang theo một bản ghi sửa đổi bền vững: tiêu chí gốc nguyên văn, những gì đã được quan sát, kết luận, lý do, thẩm quyền đứng sau nó (người dùng, nhà phát triển, hoặc bằng chứng), các tác vụ bị ảnh hưởng, và bằng chứng nào đã bị vô hiệu hóa hoặc được giữ lại. Các sửa đổi được thêm vào, không bao giờ được ghi lùi ngày; `manifest.json` giữ nguồn gốc tạo lập của nó và không bao giờ bị viết lại để khớp với một phạm vi trực tiếp đã thay đổi.

Năm trạng thái bằng chứng mô tả những gì một bản ghi tác vụ có thể đóng lại dựa vào:

- **Điều tra đã hoàn tất** — công việc thực sự đã được ghi lại; nó chỉ đóng một tác vụ đối chiếu với một tiêu chí đã sửa đổi có nêu tên nó, không bao giờ đối chiếu với tiêu chí gốc như đã viết.
- **Kịch bản chưa thực thi** — được ghi lại là chưa thực hiện; nó không đóng góp bất kỳ bằng chứng đạt nào trong bất kỳ thời kỳ nào.
- **Yêu cầu bị hoãn** — tiêu chí chuyển sang một tác vụ đích được nêu tên với thẩm quyền được ghi lại; chỉ sự sửa đổi đó đóng nguồn.
- **Cổng thất bại** — vẫn thất bại cho đến khi cùng ý định chấp nhận được chạy lại và đạt; một lần thử lại chỉ thay thế lệnh của chính nó.
- **Kết quả sản phẩm đạt được** — tiêu chí như đã viết, được xác minh bởi cổng của chính nó; trạng thái duy nhất hoàn tất một tác vụ mà không thay đổi.

Việc thực thi mang tính máy móc ở bất cứ nơi nào các bản ghi cho phép. Bằng chứng cổng được đánh dấu "invalidated by refine" là lịch sử được giữ lại, không bao giờ là bằng chứng đạt, và một tác vụ đã hoàn tất vẫn dựa vào nó sẽ bị trình kiểm tra báo cáo. Một bản ghi đạt mà chính văn bản của nó thừa nhận rằng việc kiểm tra chưa bao giờ chạy (ví dụ "never entered," "did not run," hay "cannot be measured") là một mâu thuẫn, được báo cáo theo cùng cách — cũng như một tác vụ trạng thái đã hoàn tất mà nhật ký của chính nó vẫn ghi `Status: pending`. Các mâu thuẫn tường thuật vượt ra ngoài những điều này — một báo cáo mà kết luận của nó mâu thuẫn với danh sách kiểm tra của chính nó — đòi hỏi một người rà soát; trình kiểm tra báo cáo những gì các bản ghi nói, không phải những gì văn xuôi có ý nghĩa. Một người dùng CÓ THỂ (MAY) chấp nhận rõ ràng một ngoại lệ có giới hạn với thẩm quyền được ghi lại; sự phê duyệt trước không giám sát không bao giờ là một sự cho phép chung để từ bỏ một mục tiêu cốt lõi, và một tiêu chí bắt buộc không thể đáp ứng là một điểm chặn, không bao giờ là công việc đã hoàn tất.

## Bề mặt đọc trạng thái kế hoạch

Một công cụ bên ngoài gói — daemon, bản đồ đội máy, dashboard — NÊN đọc trạng thái kế hoạch qua `shared/plan_status.py --dwp <dwp_dir> [--plan <name>] --json` thay vì phân tích `state.json`, journal, snapshot hay gói bàn giao, vốn có dạng thay đổi theo thế hệ kế hoạch. Đầu ra tuân theo [`dwp-plan-status/v1`](https://deepworkplan.com/schema/dwp-plan-status/v1.json), schema này chỉ thay đổi theo hướng bổ sung trong v1.

- **Một trạng thái cho mỗi kế hoạch**, xác định theo thứ tự: `unknown` (bản ghi không đọc được, không bao giờ đoán), `completed`, `blocked_human`, `blocked_lead`, `pending_handoff`, `in_progress`, `not_started`.
- **Những gì vòng lặp dựa vào để hành động:** `approved` (một phê duyệt trích dẫn hợp đồng hiện hành), `began`, `journal_seq` (chỉ tăng, nên bên theo dõi xác định các lần chuyển trạng thái dựa trên nó), `last_activity`, `handoff.written_at` và `orchestration` — `routing` của tác vụ hiện tại, `scheduling.pool`, `scheduling.worker_exhaustion`, `autonomy.appointment` và `autonomy.successor_kinds`, mỗi trường là `null` khi vắng mặt.
- **Hoàn tất cuối cùng:** `completed` là trạng thái kết thúc và mang `final: true`. Một tác vụ mà các tiêu chí chưa thỏa chỉ còn đóng được bằng sự chấp thuận (sign-off) của con người sẽ hiển thị `blocked_human` với `needs: sign-off: <criterion ids>`, không bao giờ `completed`.
- **Lane và hàng đợi:** `lanes` liệt kê các lane được ủy quyền từ journal, lane đang mở trước; `queue` ở cấp cao nhất báo cáo từng mục trong hàng đợi kèm phán quyết `ready` của nó.
- **Chỉ đọc, không kiểm tra hoạt động, không tiết lộ:** lệnh không ghi gì, không nói gì về việc một tác nhân có đang làm việc ngay lúc này hay không, và trả về đường dẫn tương đối so với `.dwp`. Mã thoát: `0` đã in báo cáo, `2` lỗi cách dùng hoặc `--plan` không xác định.

## Bước hành động tiếp theo

Khi một tác nhân được bảo tiếp tục một kế hoạch — bởi vòng lặp của chính nó, lead của nó hay một daemon — nó chạy `shared/next_action.py --plan <plan-dir> [--json] [--nudge]` thay vì toàn bộ luồng resume. Bước này nêu đúng một hành động: `done`, `blocked` (kèm `needs`), `accept_handoff`, `complete`, `gate`, `start`, `stalled` (với `--nudge`, xem [Kỹ thuật vòng lặp](/spec/loop-engineering)) hoặc `unknown` (bản ghi không đọc được hoặc không có hợp đồng: dùng resume). Đầu ra tuân theo [`dwp-next-action/v1`](https://deepworkplan.com/schema/dwp-next-action/v1.json), không ghi gì (với `--nudge`, chỉ ghi tệp bộ đếm của nó), và chỉ mang các id, đúng các lệnh cổng của hợp đồng và `needs` của điểm chặn. Một kế hoạch mà không phê duyệt nào trích dẫn hợp đồng hiện hành sẽ trả lời `blocked` (C1, con người).

Mọi báo cáo đều mang phán quyết vòng lặp của host `loop`: `continue` khi tác nhân còn có thể hành động, và `stop` đúng khi hành động là `done`, `blocked`, `stalled` hoặc `unknown`; dạng văn bản kết thúc bằng `loop: continue` hoặc `loop: stop (<reason>)`. Một vòng lặp của host — Claude Code `/loop`, Codex `/goal`, một vòng lặp shell headless, `shared/loop.sh` — kết thúc theo phán quyết đó và không theo bất cứ điều gì tác nhân tự suy ra. Từ gói 8.1.1, báo cáo JSON còn mang `progress`, một dấu vân tay không minh bạch về tiến độ thực của kế hoạch (trạng thái, các tác vụ đã bắt đầu và đã đóng, các tiêu chí đã thỏa, điểm chặn, bàn giao): đình trệ là một chuỗi lời nhắc tiếp tục có cùng dấu vân tay, nên một lần từ chối hay một lần chạy cổng thất bại không bao giờ được tính là tiến độ, và một kế hoạch không bao giờ hiển thị là đã hoàn tất khi phần đóng có bảo vệ vẫn còn nợ. Chỉ so sánh dấu vân tay để kiểm tra bằng nhau. Bước này không thêm thẩm quyền nào: mọi hành động vẫn đi qua các cổng của ledger. Một lượt tiếp tục đọc 12,3 KB chỉ dẫn thay vì 32–109 KB mà luồng resume đọc (số byte đo trong gói, không phải token).

## Phiên bản hóa schema

Cả hai schema đều được phiên bản hóa theo URL. Các trường bổ sung được phép trong một phiên bản; đổi tên hoặc thay đổi kiểu của một trường đòi hỏi một phiên bản schema mới và một ghi chú di chuyển trong changelog của spec. Bản sửa đổi này giới thiệu `/v2.json` cho cả hai schema: trường `file` của mục nhập tác vụ trở thành một `locator` có kiểu (`{"kind": "file" | "inline", "value": ...}`), manifest có thêm `plan_format`, và tệp trạng thái có thêm `format`, `materialization`, `approval` và `promotion` — cùng nhau là các trường mà kế hoạch Lite cần (xem [Kế hoạch Lite](/spec/lite-plans)). Các manifest và tệp trạng thái `/v1.json` vẫn hợp lệ và không bao giờ bị âm thầm ghi lại thành v2; một phiên `refine` CÓ THỂ (MAY) di chuyển một cái nào đó một cách có chủ đích. Trường `spec_version` trong manifest cố định phiên bản spec DWP mà kế hoạch được tạo dưới đó; một agent gặp phải một kế hoạch mới hơn spec đã cài đặt của nó NÊN (SHOULD) nói rõ điều đó thay vì đoán.

## Schema v7, v6 và khả năng tương thích

Gói 8.x hiện tại mặc định tạo kế hoạch **v8**. v8 là một thế hệ hợp đồng của lớp bản ghi v6: [manifest v7](https://deepworkplan.com/schema/plan-manifest/v7.json) trỏ đến [hợp đồng v7](https://deepworkplan.com/schema/plan-contract/v7.json) — hợp đồng v6 cộng thêm dấu đánh tác vụ `parallel_safe` tùy chọn — và mọi [sự kiện nhật ký v7](https://deepworkplan.com/schema/journal-event/v7.json) cũng có thể ghi lại một `delegation` (đã khởi chạy, đã hoàn tất, thất bại, đã hủy), vốn không bao giờ tự nó là bằng chứng: kết quả của agent được ủy quyền vẫn chỉ là khẳng định cho đến khi runner của chính kế hoạch quan sát được nó. Snapshot trực tiếp và manifest ngữ cảnh tác vụ được dùng chung với v6. Một kế hoạch không bao giờ trộn lẫn các thế hệ, và một yêu cầu `v6` rõ ràng vẫn tạo ra kế hoạch v6.

v6 giữ nguyên phương pháp v5 và bổ sung cấu trúc kỹ thuật chặt chẽ hơn cho kế hoạch mới. Manifest nhận dạng trỏ đến hợp đồng có phiên bản; nhật ký chỉ ghi thêm lưu quyền hạn và sự kiện; manifest ngữ cảnh làm rõ việc chọn ngữ cảnh theo từng tác vụ; bộ lập lịch chỉ phân phối công việc đủ điều kiện; và projection trực tiếp `state.json` là snapshot được tạo từ nhật ký. Danh sách cho phép rỗng sẽ bị từ chối. Đây là quyết định kiến trúc, không phải bằng chứng về kết quả agent tốt hơn: tính không kém hơn của kết quả chưa được đo lường.

Schema manifest và snapshot trực tiếp v6:

- `manifest.json` — https://deepworkplan.com/schema/plan-manifest/v6.json (v7: https://deepworkplan.com/schema/plan-manifest/v7.json)
- `state.json` live projection — https://deepworkplan.com/schema/plan-snapshot/v6.json
- Contract — https://deepworkplan.com/schema/plan-contract/v6.json (v7: https://deepworkplan.com/schema/plan-contract/v7.json)
- Journal events — https://deepworkplan.com/schema/journal-event/v6.json (v7: https://deepworkplan.com/schema/journal-event/v7.json)
- Task context manifest — https://deepworkplan.com/schema/context-manifest/v6.json

Projection trực tiếp v6 là snapshot, không phải tệp trạng thái v5 được đổi tên. `plan-state/v5.json` vẫn được công bố cho kế hoạch v5; không có `plan-state/v6.json`. Kế hoạch v1, v2 và v5 hiện có giữ nguyên thế hệ schema đã ghi nhận và không bị viết lại âm thầm.

Các kế hoạch mới nhận ID số tăng đơn điệu, có ít nhất ba chữ số (ví dụ `PLAN_001_add_payment_webhooks/`). Schema v5 đã cố định tính ID số là một từ, nên slug v5 có 2–4 từ; slug v6, v7 và v8 có 2–5 từ. Các thư mục cũ không đánh số `PLAN_<slug>/` vẫn đọc được và không bao giờ bị đổi tên. Khi có kế hoạch được đánh số, `latest` trỏ đến kế hoạch có ID số cao nhất.
