---
title: "DWP v8: spec-first, khép kín vòng lặp"
description: "Deep Work Plan v8 kết hợp kế hoạch spec-first, kho mã làm harness, Loop engineering và hiệu quả đo lường; vòng lặp hoàn tất kế hoạch đã duyệt."
date: 2026-11-16
version: "v8 · Loop engineering"
kind: release
lang: vi
order: 0
featured: true
sourceLabel: "Bản phát hành skill v8.0.0"
sourceUrl: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
sourceLinks:
  - label: "Bản phát hành skill v8.0.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
  - label: "Bản phát hành skill v8.0.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.1"
  - label: "Bản phát hành skill v8.0.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.6"
  - label: "Bản phát hành skill v8.1.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.0"
  - label: "Bản phát hành skill v8.1.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.1"
  - label: "Bản phát hành skill v8.1.2"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.2"
  - label: "Bản phát hành skill v8.1.3"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.3"
  - label: "Bản phát hành skill v8.1.4"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.4"
  - label: "Bản phát hành skill v8.1.5"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.5"
  - label: "Bản phát hành skill v8.1.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.6"
  - label: "Bản phát hành skill v8.1.7"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.7"
  - label: "Bản phát hành skill v8.1.8"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.8"
  - label: "Bản phát hành skill v8.2.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.2.0"
  - label: "LOOP_ENGINEERING.md (chuẩn tắc, v8)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/spec/LOOP_ENGINEERING.md"
  - label: "Loop engineering trong trình đọc đặc tả"
    url: "https://deepworkplan.com/spec/loop-engineering"
  - label: "Lược đồ plan-contract/v8"
    url: "https://deepworkplan.com/schema/plan-contract/v8.json"
  - label: "Lược đồ journal-event/v8"
    url: "https://deepworkplan.com/schema/journal-event/v8.json"
  - label: "Lược đồ plan-snapshot/v8"
    url: "https://deepworkplan.com/schema/plan-snapshot/v8.json"
  - label: "Bộ ghi hàng đợi kế hoạch (shared/queue.py)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/shared/queue.py"
  - label: "Bản phát hành skill v7.11.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.11.0"
  - label: "Bản phát hành skill v7.12.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.12.0"
  - label: "Bản phát hành skill v7.12.2"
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

Deep Work Plan v8 kết hợp bốn ý tưởng: phát triển spec-first, kho mã là harness của tác nhân, Loop engineering và hiệu quả được đo lường. Câu định hướng là: “Spec-first, loop-closed: kho mã là harness và kế hoạch tự chạy đến khi hoàn tất.”

## Bốn trụ cột

1. **Spec-first.** Kế hoạch và đặc tả là nguồn sự thật bền vững, với tiêu chí chấp nhận và cổng xác thực rõ ràng.
2. **Kho mã là harness.** Ngữ cảnh, công cụ, quy tắc điều khiển và trạng thái có thể tiếp tục nằm cùng mã để các tác nhân khác nhau làm việc trên cùng kho mã.
3. **Loop engineering.** Kế hoạch đã được phê duyệt có thể đi theo vòng đời đã ghi nhận cho đến khi hoàn tất.
4. **Hiệu quả được đo lường.** Hiệu quả được báo cáo bằng byte chỉ dẫn trên mỗi luồng, kèm đường dẫn đo lường công khai; không suy ra phần trăm token.

## Loop engineering nghĩa là gì

Kế hoạch đăng ký người dẫn dắt và danh sách kế nhiệm theo thứ tự. Một người khởi chạy daemon Herdr tùy chọn bằng `herdr-peers autopilot --loop`; lời nhắc yêu cầu người dẫn dắt tiếp tục mà không cấp thêm quyền. Nếu người dẫn dắt không còn, vòng lặp có thể yêu cầu người kế nhiệm đã liệt kê tiếp quản. Sự kiện kế hoạch có thể gửi đến bộ thông báo Dailybot của gói, còn chế độ xem fleet hiển thị tác nhân và kế hoạch trên các máy đã bật. Người dùng vẫn chịu trách nhiệm khởi chạy daemon; addon Herdr là tùy chọn.

## Các bản phát hành mang đến cơ chế

Các cải tiến độ bền vững của gói v7.11.0 và các bản v7.12.x về đăng ký kế hoạch, thông báo cung cấp cơ chế phía kế hoạch. herdr-peers v1.3.x bổ sung vòng lặp, báo cáo và chế độ xem fleet; v2.0.0 bổ sung brain protocol 2 và bộ tiêu thụ hàng đợi. coding-agents-kit v1.3.0 cung cấp hợp đồng khởi chạy pick-v2, còn v1.4.0 bổ sung trình cập nhật đã xác minh. herdr-peers v2.1.0 đọc blocker có cấu trúc của v8; coding-agents-kit v1.5.0 bổ sung đo token chỉ khi giá trị được báo cáo. Bộ mô tả addon của gói 8.0.0 ghim herdr-peers v2.1.0, coding-agents-kit v1.5.0 và devcontainer-kit v1.3.0. Các bản phát hành có tag được liên kết phía trên. Gói vẫn hoạt động khi không có các addon tùy chọn này.

## Hợp đồng v8

Bản phát hành 8.0.0 triển khai tiêu chuẩn DWP 8.0.0. Kế hoạch mới được tạo theo `plan-contract/v8`; kế hoạch v7, v6 và v5 giữ nguyên thế hệ đã ghi và chỉ chuyển đổi bằng thao tác `refine migrate` rõ ràng. Kế hoạch v8 tiếp tục dùng dòng `plan-manifest/v7`, còn `journal-event/v7` vẫn được hỗ trợ cho kế hoạch hiện có. Nguồn chuẩn tắc là `LOOP_ENGINEERING.md`, cùng ba lược đồ đã công bố.

- **Khối `autonomy`.** Khối tùy chọn, đóng trong `plan-contract/v8`, ghi lại quyền của vòng lặp: `stall_budget` (1–10, mặc định 3), pane `promptable` (mặc định chỉ người dẫn dắt), đích `notify` (mặc định không có), `brain` (mặc định `false`) và `queue` (`prompt-lead`, `launch` hoặc `none`, mặc định `none`). Nếu không có khối này, mọi giá trị mặc định được áp dụng và con người vẫn là người giải quyết.
- **Blocker có cấu trúc.** Blocker là sự kiện `blocker` trong `journal-event/v8`, chỉ được tạo và giải quyết qua helper ledger, gồm tác vụ, lý do, một dòng `needs`, lớp bắt buộc C1–C7 và resolver tùy chọn. `resolver: lead` bị từ chối với C1, C2, C5 và C6; vòng lặp chỉ yêu cầu người dẫn dắt giải quyết blocker mà chính kế hoạch đánh dấu `resolver: lead`. `state.json` trở thành `plan-snapshot/v8`, có blocker đang hoạt động và trạng thái `blocked` được suy ra; `PROGRESS.md` mở đầu bằng header bốn dòng: mục tiêu, tác vụ hiện tại, hành động tiếp theo và nhu cầu.
- **Hàng đợi kế hoạch.** Chỉ `shared/queue.py` của gói hoặc con người được ghi `.dwp/queue.json` (`dwp-queue-v1`); khi được phê duyệt, `create` thêm kế hoạch và daemon Herdr chỉ đọc hàng đợi. Hàng đợi chứa tối đa 64 kế hoạch, chạy từng kế hoạch một cho mỗi kho mã trừ khi kế hoạch đặt `parallel: true`. Hàng đợi hỏng không làm gián đoạn vòng đời.

## Bản phát hành 8.1.0: vòng lặp của host

Bản phát hành 8.1.0 chỉ bổ sung. Giờ đây một kế hoạch chạy đến khi xong ngay trong vòng lặp riêng của một tác nhân: Claude Code `/loop`, Codex `/goal`, hoặc bất kỳ CLI headless nào qua `shared/loop.sh` (`claude -p`, `codex exec`, `gemini -p`, `cursor-agent -p`, `ak run`). Mỗi lượt chạy bước hành động tiếp theo (`dwp-next-action/v1`), bước này nêu đúng một hành động và kết thúc bằng `loop: continue` hoặc `loop: stop`; quy tắc đình trệ ghi lại một blocker thay vì quay vòng vô ích. Daemon đọc kế hoạch qua `dwp-plan-status/v1`, và `plan-contract/v8` có thêm các trường tùy chọn `tasks[].routing`, `autonomy.appointment` và `autonomy.successor_kinds`. Đã đo: một kế hoạch hai tác vụ chạy đến khi xong qua `loop.sh` với `claude -p` trong 34 giây và với `codex exec` trong 2 phút 25 giây; các phiên tương tác `/loop` và `/goal` chưa được đo. Bộ mô tả addon ghim herdr-peers v2.4.0, coding-agents-kit v1.6.0, devcontainer-kit v1.4.4, deepworkplan-vim v1.1.1, AI Diff Reviewer v3.4.0 và Dailybot v3.25.1.

## Bản phát hành 8.1.1: sửa lỗi vòng lặp không giám sát

Bản phát hành 8.1.1 là bản vá từ một đợt kiểm toán độc lập các bề mặt vòng lặp. Kế hoạch v8 không còn hiển thị là đã hoàn thành khi phần đóng có bảo vệ vẫn còn nợ; `plan_status` và `next_action` dùng chung một phép kiểm tra hoàn thành. Đình trệ giờ được đo bằng một dấu vân tay tiến độ, được cung cấp qua trường bổ sung `progress` của `dwp-next-action/v1`, nên các lần từ chối và các lần chạy cổng thất bại không còn trông như tiến độ. Bên ngoài Herdr, mỗi lần chạy `loop.sh` nhận một danh tính phiên để lần chạy tiếp theo có thể nhận bàn giao, và ngân sách nhàn rỗi của vòng lặp mặc định theo `autonomy.stall_budget` của kế hoạch. Các lần chạy headless đến khi xong đã được xác minh với `claude -p`, `codex exec`, `cursor-agent -p`, `ak run claude --pick` và `agy -p` của Antigravity; không khẳng định lần chạy Gemini CLI nào, vì tài khoản thử nghiệm không đăng nhập được. Việc soạn tác nhân không còn ghi tầng trừu tượng làm `model:` của tác nhân, và verify cảnh báo tác nhân nào làm vậy. Bộ mô tả AI Diff Reviewer chuyển lên v3.4.1. Bản phát hành 8.1.2 chỉ thay đổi bộ mô tả Dailybot, chuyển lên v3.25.2 với cùng giao diện và 18 khả năng. Bản phát hành 8.1.3 khiến bước hành động tiếp theo nêu, trong `needs` của một lần hoàn thành, bất biến nào chưa từng được đánh giá hoặc được đánh giá trước khi tác vụ bắt đầu, và nêu rõ rằng phép kiểm tra sẵn sàng của bộ lập lịch chỉ xếp hạng tác vụ, còn authorize và complete mới là điểm dừng; không có thay đổi giao diện. Bản phát hành 8.1.4 tính mỗi lần ủy quyền còn mở là một mục riêng của phần đóng còn nợ và chuyển mọi bộ mô tả addon lên các bản phát hành cuối cùng của đợt: herdr-peers v2.4.2, coding-agents-kit v1.6.1, devcontainer-kit v1.5.0 và deepworkplan-vim v1.1.2. 8.1.5 chuyển các bộ mô tả addon lên các bản vá tiếp theo: coding-agents-kit v1.6.2, devcontainer-kit v1.5.1, deepworkplan-vim v1.1.4, Dailybot v3.25.6 và AI Diff Reviewer v3.4.4.

## Bản phát hành 8.1.6: khép lại các lỗ hổng kiểm chứng

Bản phát hành 8.1.6 khép lại các lỗ hổng kiểm chứng. `ledger.py gate` chỉ ghi nhận bằng chứng quan sát được cho phép kiểm tra mà `gate_intent` của tác vụ khai báo cho tiêu chí đó, so sánh theo từng từ của shell; mọi lệnh khác đều bị từ chối và không có gì được ghi nhận, và kiểm tra tuân thủ thất bại với một nhật ký đã chứa lần chạy như vậy. Một kế hoạch v8 không bao giờ được báo là đã xong khi Final Review của nó vẫn còn nợ: `done` của bước hành động tiếp theo mang trường bổ sung `final_review` (`owed` hoặc `recorded`), và khi review vẫn còn nợ, `loop.sh` chạy agent một lần với prompt Final Review rồi thoát với mã 7 thay vì báo kế hoạch đã hoàn tất. Bên tiêu thụ nào xác thực đầu ra này theo một bản sao cũ của schema `dwp-next-action/v1` phải làm mới bản sao đó. `materialize` của một hợp đồng v8 yêu cầu `analysis_results/HUMAN_NOTE.md`, tức yêu cầu nguyên văn, và review có hướng dẫn được định nghĩa trước bước materialize. Các tuyên bố về tính di động nêu rõ mức bằng chứng theo từng agent, và tự động hóa phát hành cài đặt bằng skills CLI 1.11.0, phiên bản từ chối `--force`. Bản phát hành 8.1.7 chuyển các descriptor addon sang coding-agents-kit v1.7.0, devcontainer-kit v1.5.2 và Dailybot v3.25.7. Bản phát hành 8.1.8 chỉ thay đổi các phiên bản được ghim trong descriptor: herdr-peers v2.4.3, AI Diff Reviewer v3.4.5, coding-agents-kit v1.7.1 và devcontainer-kit v1.5.3.

## Bản phát hành 8.2.0: hình ảnh và âm thanh, cùng một trình soạn thảo mới

Bản phát hành 8.2.0 hỗ trợ các bản phát hành mới của bốn sản phẩm addon; không có hợp đồng hay schema nào thay đổi. Các descriptor ghim coding-agents-kit v1.8.0, herdr-peers v2.6.0, deepworkplan-vim v2.0.1 và devcontainer-kit v1.6.0.

- **Hình ảnh và âm thanh trong một kế hoạch.** Một tác vụ nêu tên các tệp cần tạo có thể để một tài khoản Codex tạo chúng bằng `ak image` hoặc `ak audio`, hoặc yêu cầu một agent ngang hàng qua Herdr. Việc này cần quyền `agent_delegation` của kế hoạch và một tài khoản Codex đã đăng nhập bằng ChatGPT; âm thanh còn cần plugin Sound. Bộ kit kiểm tra rằng một tệp còn nguyên vẹn, chứ không phải rằng nó trông hay nghe đúng ý.
- **Các lượt tiếp nối.** Khi tác vụ vẫn còn mở, một lead có thể gửi một chỉnh sửa cho một agent được ủy thác headless bằng `ak run --resume`, trong cùng worktree.
- **DeepWorkPlan Vim 2** là một trình soạn thảo mới để xem lại những gì các agent đã thay đổi, theo giấy phép MIT và không có plugin. Nó không có trình duyệt kế hoạch, chế độ xem lane hay phần xem trước Markdown, nên một agent chỉ nâng cấp bản cài phiên bản 1 sau khi có lời đồng ý rõ ràng.
- **Windows.** Công cụ hỗ trợ của herdr-peers và autopilot của nó chạy trực tiếp trên đó.
- **Một cảnh báo rõ ràng hơn.** Một sản phẩm `vim` hoặc `devcontainer` đã cài mà pack không hỗ trợ giao diện của nó giờ đưa ra cảnh báo; trước đây nó im lặng.

Bản phát hành v7 cuối cùng là **7.12.2**.

Bản phát hành skill đã cài đặt: **8.2.0**.
