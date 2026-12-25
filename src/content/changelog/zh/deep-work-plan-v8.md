---
title: "DWP v8：spec-first，闭环执行"
description: "Deep Work Plan v8 汇集 spec-first 计划、仓库 harness、Loop engineering 与可测效率，推动已批准计划持续运行并完成。"
date: 2026-11-16
version: "v8 · Loop engineering"
kind: release
lang: zh
order: 0
featured: true
sourceLabel: "Skill v8.0.0 发布"
sourceUrl: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
sourceLinks:
  - label: "Skill v8.0.0 发布"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
  - label: "Skill v8.0.1 发布"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.1"
  - label: "Skill v8.0.6 发布"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.6"
  - label: "Skill v8.1.0 发布"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.0"
  - label: "Skill v8.1.1 发布"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.1"
  - label: "Skill v8.1.2 发布"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.2"
  - label: "Skill v8.1.3 发布"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.3"
  - label: "Skill v8.1.4 发布"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.4"
  - label: "Skill v8.1.5 发布"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.5"
  - label: "Skill v8.1.6 发布"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.6"
  - label: "Skill v8.1.7 发布"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.7"
  - label: "Skill v8.1.8 发布"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.8"
  - label: "Skill v8.2.0 发布"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.2.0"
  - label: "LOOP_ENGINEERING.md（v8 规范）"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/spec/LOOP_ENGINEERING.md"
  - label: "规范阅读器中的 Loop engineering"
    url: "https://deepworkplan.com/spec/loop-engineering"
  - label: "plan-contract/v8 架构"
    url: "https://deepworkplan.com/schema/plan-contract/v8.json"
  - label: "journal-event/v8 架构"
    url: "https://deepworkplan.com/schema/journal-event/v8.json"
  - label: "plan-snapshot/v8 架构"
    url: "https://deepworkplan.com/schema/plan-snapshot/v8.json"
  - label: "计划队列写入器（shared/queue.py）"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/shared/queue.py"
  - label: "Skill v7.11.0 发布"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.11.0"
  - label: "Skill v7.12.0 发布"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.12.0"
  - label: "Skill v7.12.2 发布"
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

Deep Work Plan v8 汇集四个理念：spec-first 开发、仓库作为智能体 harness、Loop engineering 与可测效率。工作句是：“Spec-first, loop-closed: 仓库就是 harness，计划自行运行直至完成。”

## 四大支柱

1. **Spec-first。** 计划及其规范是持久的事实来源，并设有明确的验收标准和验证门槛。
2. **仓库就是 harness。** 上下文、工具、控制规则和可恢复状态与代码共存，让不同智能体都能基于同一仓库工作。
3. **Loop engineering。** 已批准的计划可以沿着记录的生命周期持续推进，直到完成。
4. **可测效率。** 效率以每个流程的指令字节数报告，并提供公开的测量路径；不推算 token 百分比。

## Loop engineering 的含义

计划登记负责人及有序继任者。由人启动可选的 Herdr daemon：`herdr-peers autopilot --loop`；其提醒要求负责人继续，但不会授予新权限。负责人离开后，循环可请求指定继任者接手。计划事件可发送至技能包的 Dailybot 通知器，fleet 视图展示已启用机器上的智能体和计划。daemon 由人负责启动，Herdr addon 为可选项。

## 承载这些机制的版本

技能包 v7.11.0 的加固以及 v7.12.x 的计划注册和通知版本提供计划侧机制。herdr-peers v1.3.x 增加循环、报告和 fleet 视图；v2.0.0 增加 protocol 2 brain 和队列消费者。coding-agents-kit v1.3.0 提供 pick-v2 启动合约，v1.4.0 增加经验证的更新器。herdr-peers v2.1.0 可读取 v8 结构化阻塞，coding-agents-kit v1.5.0 增加仅报告已有数据的 token 计量；技能包 8.0.0 addon 描述符固定使用 herdr-peers v2.1.0、coding-agents-kit v1.5.0 和 devcontainer-kit v1.3.0。上方链接列出了这些已标记版本。没有这些可选 addon，技能包仍可使用。

## v8 合约

8.0.0 版本实现 DWP 标准 8.0.0。新计划使用 `plan-contract/v8`；v7、v6 和 v5 计划保留各自记录的代际，只能通过显式的 `refine migrate` 迁移。v8 计划继续使用 `plan-manifest/v7`，并继续支持现有计划的 `journal-event/v7`。规范来源是 `LOOP_ENGINEERING.md`，另有三个已发布架构。

- **`autonomy` 块。** `plan-contract/v8` 中可选且封闭的块，用于记录计划的循环权限：`stall_budget`（1–10，默认 3）、`promptable` 面板（默认仅负责人）、`notify` 目标（默认无）、`brain`（默认 `false`）和 `queue`（`prompt-lead`、`launch` 或 `none`，默认 `none`）。缺少该块时采用全部默认值，仍由人类解决问题。
- **结构化阻塞。** 阻塞是 `journal-event/v8` 的 `blocker` 事件，只能通过 ledger helper 创建和解决，包含任务、原因、一行 `needs`、C1–C7 必需类别以及可选 resolver。C1、C2、C5 和 C6 不接受 `resolver: lead`；循环只会请求负责人处理计划自身标记为 `resolver: lead` 的阻塞。`state.json` 转为 `plan-snapshot/v8`，包含当前阻塞和派生的 `blocked` 状态；`PROGRESS.md` 以四行头部开篇：目标、当前任务、下一步行动和需求。
- **计划队列。** `.dwp/queue.json`（`dwp-queue-v1`）只能由技能包的 `shared/queue.py` 或人类写入；获批时 `create` 会追加计划，Herdr daemon 只读取队列。队列最多包含 64 个计划；每个仓库一次运行一个计划，除非计划设置 `parallel: true`；队列损坏不会中断生命周期。

## 8.1.0 版本：宿主循环

8.1.0 版本是增量式的。现在，计划可以在单个智能体自身的循环中运行至结束：Claude Code `/loop`、Codex `/goal`，或通过 `shared/loop.sh` 运行的任何无头 CLI（`claude -p`、`codex exec`、`gemini -p`、`cursor-agent -p`、`ak run`）。每一轮都运行下一步行动步骤（`dwp-next-action/v1`），该步骤恰好指明一个动作，并以 `loop: continue` 或 `loop: stop` 结束；停滞规则会记录一个阻塞，而不是空转。daemon 通过 `dwp-plan-status/v1` 读取计划，`plan-contract/v8` 新增可选的 `tasks[].routing`、`autonomy.appointment` 和 `autonomy.successor_kinds`。已测量：一个包含两个任务的计划通过 `loop.sh` 运行至结束，使用 `claude -p` 用时 34 s，使用 `codex exec` 用时 2 min 25 s；交互式 `/loop` 和 `/goal` 会话未测量。addon 描述符固定为 herdr-peers v2.4.0、coding-agents-kit v1.6.0、devcontainer-kit v1.4.4、deepworkplan-vim v1.1.1、AI Diff Reviewer v3.4.0 和 Dailybot v3.25.1。

## 8.1.1 版本：无人值守循环修复

8.1.1 版本是一个补丁，源自一次对循环各接口的独立审计。在受保护的收尾仍待完成时，v8 计划不再读作已完成；`plan_status` 和 `next_action` 共用同一项完成检查。停滞现在通过进度指纹来度量，该指纹以 `dwp-next-action/v1` 中增量添加的 `progress` 字段暴露，因此拒绝和失败的门槛运行不再显得像进展。在 Herdr 之外，每次 `loop.sh` 运行都会获得一个会话标识，因此下一次运行可以接受交接；循环的空闲预算默认采用计划的 `autonomy.stall_budget`。无头运行至完成已在 `claude -p`、`codex exec`、`cursor-agent -p`、`ak run claude --pick` 以及 Antigravity 的 `agy -p` 上得到验证；不声称 Gemini CLI 的运行，因为测试账号无法登录。智能体编写不再把抽象档位写成智能体的 `model:`，verify 会对仍这样做的智能体发出警告。AI Diff Reviewer 描述符移至 v3.4.1。8.1.2 版本仅变更 Dailybot 描述符，它移至 v3.25.2，接口与 18 项能力保持不变。8.1.3 版本让下一步行动步骤在完成的 needs 中指明从未评估过、或在任务开始之前就已评估的不变量，并说明调度器的就绪检查只对任务排序，真正的停止点是 authorize 和 complete；接口没有变化。8.1.4 版本将每个未结束的委派计为待完成收尾中单独的一项，并把所有 addon 描述符移至这一发布波次的最终版本：herdr-peers v2.4.2、coding-agents-kit v1.6.1、devcontainer-kit v1.5.0 和 deepworkplan-vim v1.1.2。8.1.5 版本把 addon 描述符移至后续补丁版本：coding-agents-kit v1.6.2、devcontainer-kit v1.5.1、deepworkplan-vim v1.1.4、Dailybot v3.25.6 和 AI Diff Reviewer v3.4.4。

## 8.1.6 版本：补上验证缺口

8.1.6 版本补上了验证缺口。`ledger.py gate` 只为任务的 `gate_intent` 针对该标准声明的检查记录观测证据，并按 shell 单词比较；任何其他命令都会被拒绝，且不记录任何内容；已经包含此类运行的日志无法通过一致性检查。只要 Final Review 仍未完成，v8 计划就绝不会被报告为已完成：下一步动作的 `done` 带有增量字段 `final_review`（`owed` 或 `recorded`）；评审仍未完成时，`loop.sh` 会用 Final Review 提示运行一次代理并以退出码 7 结束，而不是报告计划已完成。用 `dwp-next-action/v1` 模式的旧副本校验此输出的使用方必须更新该副本。v8 合约的 `materialize` 需要 `analysis_results/HUMAN_NOTE.md`，即原样记录的请求，并且引导式评审在 materialize 之前定义。可移植性声明按代理注明其证据级别，发布自动化使用拒绝 `--force` 的 skills CLI 1.11.0 进行安装。8.1.7 版本将附加组件描述符移至 coding-agents-kit v1.7.0、devcontainer-kit v1.5.2 和 Dailybot v3.25.7。8.1.8 版本只更改描述符固定的版本：herdr-peers v2.4.3、AI Diff Reviewer v3.4.5、coding-agents-kit v1.7.1 和 devcontainer-kit v1.5.3。

## 8.2.0 版本：图片与音频，以及新的编辑器

8.2.0 版本支持四个附加组件产品的新版本；合约和模式均无变更。描述符固定 coding-agents-kit v1.8.0、herdr-peers v2.6.0、deepworkplan-vim v2.0.1 和 devcontainer-kit v1.6.0。

- **计划中的图片与音频。** 指明了要产出哪些文件的任务，可以让 Codex 账户用 `ak image` 或 `ak audio` 生成它们，也可以通过 Herdr 请求对等代理。这需要计划的 `agent_delegation` 授权，以及一个以 ChatGPT 登录的 Codex 账户；音频还需要 Sound 插件。工具包检查的是文件是否完整，而不是它看起来或听起来是否合适。
- **后续轮次。** 只要任务尚未关闭，主导者就可以用 `ak run --resume` 在同一个 worktree 中向无头被委派者发送更正。
- **DeepWorkPlan Vim 2** 是一款用于审阅代理更改了什么的新编辑器，采用 MIT 许可证，不含任何插件。它没有计划浏览器、通道视图或 Markdown 预览，因此代理只有在得到明确同意后才会升级已安装的版本 1。
- **Windows。** herdr-peers 的辅助程序及其 autopilot 可在 Windows 上原生运行。
- **更清晰的警告。** 如果已安装的 `vim` 或 `devcontainer` 产品的接口不受 pack 支持，现在会给出相应的警告；此前则毫无提示。

v7 的最后一个版本是 **7.12.2**。

已安装的技能版本：**8.2.0**。
