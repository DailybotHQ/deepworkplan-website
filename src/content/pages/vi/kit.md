---
title: "Bộ kit Deep Work Plan"
description: "Skill và chín sub-skill của nó, các command, bộ chuyển đổi agent, preset khởi tạo, các addon tự nguyện và ví dụ giúp Deep Work Plan chạy được ở mọi nơi."
lastUpdated: 2026-11-16
---

Deep Work Plan có bốn trụ cột: đặc tả trước, repository là harness, loop engineering và hiệu quả đo được. Addon và các tích hợp có thể mở rộng harness và vòng lặp; phương pháp vẫn hoạt động độc lập.

## Bộ kit Deep Work Plan

Bộ kit là mọi thứ bạn cần để chạy phương pháp luận trong thực tế. Nó được cài từ
`DailybotHQ/deepworkplan-skill`:

```bash
npx --yes skills add https://github.com/DailybotHQ/deepworkplan-skill/tree/v8.2.0 --skill deepworkplan -y
```

Gói 8.x hiện tại mặc định tạo kế hoạch mới bằng hợp đồng v8 (`plan-contract/v8`). Các kế hoạch v7, v6 và v5 giữ nguyên thế hệ đã ghi nhận; việc di chuyển chỉ diễn ra qua một lần di chuyển `refine` rõ ràng.

### Skill và các sub-skill của nó

Skill Deep Work Plan là một bộ định tuyến cùng chín sub-skill:

- **create** — phân rã một mục tiêu thành một kế hoạch có cấu trúc (`/dwp-create`).
- **execute** — chạy một kế hoạch từng tác vụ một, kiểm chứng mỗi cổng (`/dwp-execute`).
- **refine** — thêm, bớt hoặc sắp xếp lại các tác vụ trong khi giữ nguyên công việc đã hoàn tất (`/dwp-refine`).
- **resume** — tái dựng trạng thái và tiếp tục một kế hoạch bị gián đoạn (`/dwp-resume`).
- **status** — báo cáo tiến độ mà không thay đổi gì (`/dwp-status`).
- **verify** — kiểm tra một cách khách quan sự tuân thủ của repository và kế hoạch (`/dwp-verify`).
- **onboard** — biến một repository thành AI-first (`/deepworkplan-onboard`).
- **author** — tạo hoặc phát triển skill, agent và command của riêng repo (`/skill-create`, `/agent-create`).
- **upgrade** — đưa skill đã cài sang bản phát hành mới hơn một cách an toàn (`/dwp-upgrade`).

### Command

Các slash command mỏng ủy thác tới các sub-skill và addon:

- `dwp-create`, `dwp-execute`, `dwp-refine`, `dwp-resume`, `dwp-status`, `dwp-verify`, `dwp-upgrade` — vòng lặp lập kế hoạch–thực thi–kiểm chứng.
- `skill-create`, `agent-create` — ủy thác tới sub-skill author.
- `lib-upgrade` — ủy thác tới addon dependency-upgrade (chỉ được cài khi addon đó được chấp nhận).

### Bộ chuyển đổi

Các tích hợp mỏng cho từng agent: Claude Code, Cursor, OpenAI Codex, GitHub Copilot, Google Gemini, OpenCode, Windsurf, Cline, Antigravity, OpenClaw, Hermes, và cloud/background agent (tác vụ từ xa Claude Code, Codex cloud, lớp Jules). OpenClaw và Hermes là các nền tảng agent tự chủ chạy các kế hoạch dưới hồ sơ thực thi không có giám sát, được điều khiển bởi lập lịch heartbeat hay cron.

### Preset khởi tạo

Các hướng dẫn suy luận theo từng stack mà luồng onboard dùng để thích ứng tài liệu, skill và lệnh kiểm chứng —
không bao giờ là mẫu cứng. Sáu preset: Django, Vue + Vite, Astro/Svelte, dịch vụ Node/TS, gói/CLI Python,
và một phương án dự phòng chung.

### Addon (tùy chọn)

Các năng lực mà luồng onboard bổ sung vào một repo. Bảy addon là tùy chọn và không bao giờ là phần lõi của nền tảng AI-first; đánh giá cục bộ AI Diff Reviewer là bắt buộc kể từ chuẩn 2.3.0:

- **Devcontainer** — một dev container tái lập được, cô lập, với xác thực AI-CLI bền vững.
- **Dailybot** — báo cáo vòng đời kế hoạch (kickoff, task quan trọng, bị chặn, hoàn tất) cho các đội đang dùng Dailybot, cùng quyền truy cập toàn bộ skill agent Dailybot (3.25.7: chat, check-in, biểu mẫu, ask AI, Plan, API key theo repo và hơn thế).
- **Dependency upgrade** — nâng cấp phụ thuộc độc lập với trình quản lý gói, theo lô, được kiểm chứng, hoàn nguyên được.
- **Design system** — một `DESIGN.md` giới hạn ở bề mặt giao diện (tại `docs/DESIGN.md`, được tham chiếu từ `AGENTS.md`) được suy luận từ nguồn thiết kế thực của repo, với các profile cho UI trực quan, đầu ra CLI có phong cách và nhắn tin hội thoại, để agent sinh ra đầu ra giao diện đúng thương hiệu; khi một hệ thống thiết kế được phát hiện, đề xuất là bắt buộc nhưng việc cài đặt được kiểm soát bằng sự chấp nhận — profile trực quan được khuyến nghị mạnh mẽ khi được phát hiện, các profile CLI và hội thoại được khuyến nghị khi được phát hiện và luôn được hỏi.
- **AI Diff Reviewer** — đánh giá cục bộ bắt buộc: onboarding cài [AI Diff Reviewer](https://github.com/DailybotHQ/ai-diff-reviewer) v3 + `.review/extension.md`, và bước rà soát bảo mật của mọi Final Review chạy nó; Flow B tùy chọn thêm cổng merge PR CI dùng chung extension, được đề xuất rõ ràng và không bao giờ được cài khi chưa được yêu cầu.
- **[Herdr](/vi/kit/herdr)** — ủy quyền tương tác: một kế hoạch giao một tác vụ có giới hạn cho một coding agent trong một pane Herdr khác và ghi lại phản hồi được ủy quyền duy nhất của nó.
- **[DeepWorkPlan Vim](/vi/kit/vim)** — trình soạn thảo terminal để xem lại những gì các agent lập trình đã thay đổi: trình duyệt tệp, trình tìm tệp và diff git cạnh nhau.
- **[Agentkit](/vi/kit/agentkit)** — một lệnh `ak` cho mọi coding agent trên terminal, và ủy quyền headless cho các tác vụ kế hoạch có giới hạn.

### Hệ sinh thái

**Phương pháp hoạt động độc lập. Tiện ích bổ sung khuếch đại nó.** Mỗi addon là một lớp tích hợp mỏng bên trong skill Deep Work Plan, được ghim theo tag vào một sản phẩm có repository, bản phát hành và phiên bản giao diện riêng. Mọi sản phẩm đều hoạt động mà không cần Deep Work Plan, và không addon nào là bắt buộc.

- **Skill Deep Work Plan** — Tạo, thực thi, xác minh, tiếp tục và tinh chỉnh kế hoạch. Không cần addon nào.
- **[herdr](/vi/kit/herdr)** — Các agent ngang hàng trong các pane của Herdr, trên bất kỳ máy nào: ủy thác tương tác với đúng một phản hồi được ủy quyền. Ghim tại `herdr-peers@v2.6.0`.
- **[agentkit](/vi/kit/agentkit)** — Một lệnh ak duy nhất cho mọi agent lập trình trên terminal: tự chủ theo mặc định với lựa chọn opt-out, và ủy thác headless trong một worktree. Ghim tại `coding-agents-kit@v1.8.0`.
- **[devcontainer](/vi/kit/devcontainer)** — Dev container riêng của mỗi repository từ một template: agent qua ak, Herdr hai chiều, khóa SSH chỉ khi chủ động bật. Ghim tại `devcontainer-kit@v1.6.0`.
- **[vim](/vi/kit/vim)** — Trình soạn thảo terminal để xem lại những gì các agent đã thay đổi: trình duyệt tệp, trình tìm tệp và diff cạnh nhau. Ghim tại `deepworkplan-vim@v2.0.1`.

Registry addon và các descriptor được phân phối trong Deep Work Plan v8: `v8.2.0`

### Ví dụ

Các bài hướng dẫn trước-và-sau đã thực hiện.

- [Duyệt bộ kit](/kit)
- [Bắt đầu nhanh](/quickstart)
- [Xem ví dụ](/examples)
