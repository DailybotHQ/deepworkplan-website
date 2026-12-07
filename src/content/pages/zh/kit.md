---
title: "Deep Work Plan 套件"
description: "让 Deep Work Plan 可在任何地方运行的技能及其九个子技能、命令、代理适配器、接入预设、可选附加组件与示例。"
lastUpdated: 2026-11-16
---

Deep Work Plan 有四大支柱：规范先行、代码仓库就是 harness、Loop engineering 和可测量的效率。插件与集成可以扩展 harness 和循环；方法论本身即可独立运作。

## Deep Work Plan 套件

套件是你在实践中运行这套方法论所需的一切。它从
`DailybotHQ/deepworkplan-skill` 安装：

```bash
npx --yes skills add https://github.com/DailybotHQ/deepworkplan-skill/tree/v8.1.4 --skill deepworkplan -y
```

当前 8.x 技能包默认使用 v8 契约（`plan-contract/v8`）创建新计划。v7、v6 和 v5 的计划保留其记录的代际；只有通过明确的 `refine` 迁移才会进行迁移。

### 技能及其各子技能

Deep Work Plan 技能是一个路由器外加九个子技能：

- **create** —— 把一个目标分解为一份结构化的计划（`/dwp-create`）。
- **execute** —— 逐任务运行一份计划，验证每一道关卡（`/dwp-execute`）。
- **refine** —— 在保全已完成工作的同时增加、删除或重排任务（`/dwp-refine`）。
- **resume** —— 重建状态并继续一份被中断的计划（`/dwp-resume`）。
- **status** —— 报告进展而不做任何改动（`/dwp-status`）。
- **verify** —— 客观地核查仓库与计划的符合性（`/dwp-verify`）。
- **onboard** —— 让一个仓库 AI-first（`/deepworkplan-onboard`）。
- **author** —— 创建或演化仓库自己的技能、代理与命令（`/skill-create`、`/agent-create`）。
- **upgrade** —— 将已安装的技能安全地升级到新版本（`/dwp-upgrade`）。

### 命令

轻量的斜杠命令委派给各子技能与附加组件：

- `dwp-create`、`dwp-execute`、`dwp-refine`、`dwp-resume`、`dwp-status`、`dwp-verify`、`dwp-upgrade` —— “规划-执行-验证”循环。
- `skill-create`、`agent-create` —— 委派给 author 子技能。
- `lib-upgrade` —— 委派给 dependency-upgrade 附加组件（仅在该附加组件被采纳时才安装）。

### 适配器

面向 Claude Code、Cursor、OpenAI Codex、GitHub Copilot、Google Gemini、OpenCode、Windsurf、Cline 与 Antigravity 的轻量化逐代理集成，以及面向自主代理平台的集成：OpenClaw 与 Hermes（通过心跳或 cron 调度以无人值守执行配置文件运行计划），以及云端与后台代理（Claude Code 远程任务、Codex 云端、Jules 类代理）。

### 接入预设

onboard 流程所使用的逐技术栈推理指南，用于适配文档、技能与验证命令——
绝非模板。共六个预设：Django、Vue + Vite、Astro/Svelte、Node/TS 服务、Python 包/CLI，
以及一个通用兜底预设。

### 附加组件（可选）

onboard 流程向仓库叠加的各项能力。其中七个是可选的，绝非 AI-first 基线的一部分；自标准 2.3.0 起，AI Diff Reviewer 本地审查为必备：

- **Devcontainer** —— 一个可复现、隔离的开发容器，具备持久的 AI-CLI 认证。
- **Dailybot** —— 面向使用 Dailybot 的团队的计划生命周期报告（kickoff、significant task、blocked、completion），此外还可使用完整的 Dailybot 代理技能（3.25.6：聊天、签到、表单、Ask AI、Plan、每仓库 API 密钥等）。
- **Dependency upgrade** —— 包管理器无关、分批次、经验证、可回退的升级。
- **Design system** —— 一份限定于界面范围的 `DESIGN.md`（位于 `docs/DESIGN.md`，从 `AGENTS.md` 引用），从仓库真实的设计来源推理而来，并为可视化 UI、带样式的 CLI 输出与会话式消息提供配置档，使代理生成契合品牌的界面输出；检测到设计系统时提供该提案是必须的，而安装以明确接受为前提——可视化配置档在检测到时受到强烈推荐，CLI 与会话式配置档在检测到时被推荐且始终先询问。
- **AI Diff Reviewer** —— 必备的本地审查：接入时安装 [AI Diff Reviewer](https://github.com/DailybotHQ/ai-diff-reviewer) v3 与 `.review/extension.md`，且每份 Final Review 的安全审查环节都会运行它；可选的 Flow B 添加一个共享同一扩展的 CI PR 合并门控——明确提供，绝不未经请求安装。
- **[Herdr](/zh/kit/herdr)** —— 交互式委托：计划把一项有界任务交给另一个 Herdr 窗格中的编码代理，并记录其唯一一次获授权的回复。
- **[DeepWorkPlan Vim](/zh/kit/vim)** —— Deep Work Plan 的终端编辑器，提供命令索引、只读计划浏览器和 Markdown 查看器。
- **[Agentkit](/zh/kit/agentkit)** —— 一个 `ak` 命令覆盖所有终端编码代理，并以无头方式委托有界的计划任务。

### 生态系统

**方法论可以独立运作。附加组件让它更强。** 每个附加组件都是 Deep Work Plan 技能中的一个轻量集成层，按 tag 固定到一个拥有独立仓库、发布版本和接口版本的产品。每个产品都可以脱离 Deep Work Plan 独立运行，且不需要任何附加组件。

- **Deep Work Plan 技能** — 创建、执行、验证、恢复和完善计划。无需任何附加组件。
- **[herdr](/zh/kit/herdr)** — 在任意机器上的 Herdr 窗格中协作的对等方：交互式委派，仅允许一次经授权的回复。固定于：`herdr-peers@v2.4.2`。
- **[agentkit](/zh/kit/agentkit)** — 一个 ak 命令适用于所有终端编码代理：默认自主运行并可选择退出，并在 worktree 中进行无界面委派。固定于：`coding-agents-kit@v1.6.1`。
- **[devcontainer](/zh/kit/devcontainer)** — 用一个模板生成每个仓库自己的开发容器：代理经由 ak 运行，Herdr 双向互通，仅在选择启用时才放入 SSH 密钥。固定于：`devcontainer-kit@v1.5.1`。
- **[vim](/zh/kit/vim)** — 终端编辑器，带有只读的计划浏览器和 Markdown 查看器。固定于：`deepworkplan-vim@v1.1.3`。

附加组件注册表和描述文件随 Deep Work Plan v8 发布： `v8.1.4`

### 示例

完整的前后对比演示。

- [浏览套件](/kit)
- [快速开始](/quickstart)
- [查看示例](/examples)
