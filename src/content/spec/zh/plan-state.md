---
title: Plan state
description: "v5 计划状态层（manifest.json、state.json 与验证关卡记录），以及 v6、v7、v8 计划使用的分代日志派生快照。"
order: 8
lang: zh
section: State
---

# Plan state

> **版本范围：** 本页规定 **v5 状态层**，v5 计划在其整个生命周期内都保留它。当前技能包（DWP 8.0.0，发布版本 `v8.0.0`）创建的计划改用[记录层](/spec/record-layer)。 在 v6 和 v7 计划中，结果契约（`contract.json`）是权威，仅追加日志（`journal.ndjson`）是事实来源，`state.json` 是符合 `plan-snapshot/v6` 的派生快照。v8 计划则使用 `plan-snapshot/v8`。ledger 通过 `ledger.py project` 重新生成该文件，MUST NOT 手动编辑。

## 适用哪一个状态层

| 计划代际 | 事实来源 | `state.json` | 模式 |
| --- | --- | --- | --- |
| v5（以及更早的 v1/v2 计划） | Markdown 计划，本 JSON 层是其投影 | 由代理在下文的协议节点处写入 | [`plan-manifest/v5`](https://deepworkplan.com/schema/plan-manifest/v5.json)、[`plan-state/v5`](https://deepworkplan.com/schema/plan-state/v5.json)（v1 与 v2 对较旧的计划仍然有效） |
| v6 与 v7 | 契约加上仅追加日志 | 从日志投影出的快照，绝不手动写入 |  [`plan-manifest/v7`](https://deepworkplan.com/schema/plan-manifest/v7.json)、[`plan-contract/v7`](https://deepworkplan.com/schema/plan-contract/v7.json)、[`journal-event/v7`](https://deepworkplan.com/schema/journal-event/v7.json)（或其 v6 对应版本） |
| v8 | 契约加上仅追加日志 | 从日志投影出的快照，绝不手动写入 |  [`plan-manifest/v7`](https://deepworkplan.com/schema/plan-manifest/v7.json), [`plan-contract/v8`](https://deepworkplan.com/schema/plan-contract/v8.json), [`journal-event/v8`](https://deepworkplan.com/schema/journal-event/v8.json), [`plan-snapshot/v8`](https://deepworkplan.com/schema/plan-snapshot/v8.json) |

v8 计划使用 `plan-manifest/v7`，以及 `plan-contract/v8`、`journal-event/v8` 和 `plan-snapshot/v8`；v7 清单和日志事件架构仍支持现有计划。
计划绝不会隐式地改变代际：v5 计划保留这些规则，而将其迁移到 v6 是一次明确的、可预览的迁移（[记录层](/spec/record-layer#coexistence-and-migration)）。规范来源：[V6_LIFECYCLE.md](https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.1.5/skills/deepworkplan/spec/V6_LIFECYCLE.md) · [V7_CONTRACT.md](https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.1.5/skills/deepworkplan/spec/V7_CONTRACT.md)。

**版本 5.0.0。状态：稳定。** 本文档规定了 Deep Work Plan 方法论的机器可读计划状态层，现已与 DWP 标准自身的版本号对齐——此次重新编号不削弱任何既有要求。本次修订还记录了受保护的状态更新器、经验证的计划发布，以及一份已完成计划必须满足的证据真实性规则（见下文）。关键词 MUST、MUST NOT、SHOULD、SHOULD NOT 与 MAY 应按 RFC 2119 中所述加以解释。

两个 JSON 产物——`manifest.json`（计划的静态标识）与 `state.json`（包含验证关卡结果的实时逐任务执行状态）——每份计划 MAY 将其与 Markdown 文件一并携带，而无人值守执行（参见 [代理协议](/spec/agent-protocol#execution-profiles)）与无 git 的工作区（参见 [原型](/spec/archetypes) §3）MUST 携带。

Markdown 计划仍是**人类可读的事实来源**。JSON 层是一份**派生投影**：由代理在既定的协议节点处重新生成，从不手动编辑，也绝不允许与 Markdown 静默地产生分歧。其目的是实现互操作性——代码检查、符合性核验、差异对比、仪表板、注册表发现，以及与外部会话基础设施的同步——而这些都无法可靠地建立在散文之上。

## 为何需要它

在 v1.1 之前，计划仅为散文 Markdown。这保持了其可审计性与代理无关性，但没有留下任何工具可以验证、差异对比或消费的内容：没有符合性关卡，没有 `README.md` 与 `PROGRESS.md` 之间的去同步检测，守护进程或云端会话也无法在不解析散文的情况下知晓计划的状态。v1.2 在不降低 Markdown 地位的情况下添加了 JSON 投影——该投影从 Markdown 派生，就如同锁文件从清单派生一样。

## 存放位置

使用状态层的计划具有以下布局：

```text
.dwp/plans/PLAN_{name}/
├── README.md            ← 人类事实来源（不变）
├── PROGRESS.md          ← 叙事日志（不变）
├── PROMPTS.md           ← 不变
├── manifest.json        ← 静态标识（在物化时写入）
├── state.json           ← 实时状态（在协议节点处重写）
├── analysis_results/
└── {N}.task_{...}.md
```

`manifest.json` MUST 在 `create` 流程物化计划时恰好写入一次，此后 MUST NOT 更改，除非在 `PROGRESS.md` 中记录了规范版本迁移。

`state.json` MUST 由代理在以下每个协议节点处重写：计划物化（所有任务 `pending`）、任务开始（`in_progress`）、每次验证关卡运行（关卡记录追加或更新）、任务完成（`completed`，作为 [DWP 规范](/spec/dwp-specification#task-completion-protocol) 中任务完成协议的一部分）、任何计划内中断之前的一个检查点，以及一次 `blocked` 停止。

两个文件均 MUST 原子性写入：先向同目录下的临时文件写入，再重命名覆盖目标文件。崩溃写入 MUST NOT 在原位留下被截断的 JSON 文件。

## 何时需要该层

- 对于在 git 代码仓库中进行的**交互式**执行，状态层对新计划 RECOMMENDED，对 v1.2 之前的计划 OPTIONAL。没有它的计划仍然符合规范。
- 对于**无人值守**执行，状态层 REQUIRED。
- 在没有 git 的**代理工作区**中，状态层 REQUIRED：`state.json` 携带了 git 日志在代码仓库中所携带的恢复信息。

## `manifest.json` —— 计划标识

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

`schema`、`spec_version`、`name`、`archetype`、`rigor`、`created_at`、`task_count` 与 `plan_format` 为 REQUIRED。

`archetype` MUST 为 `individual`、`orchestrator-hub`、`agent-workspace` 之一。

`rigor` MUST 为 `micro`、`standard`、`deep` 之一（参见 [比例严格度](/spec/dwp-specification#proportional-rigor)）。

`plan_format` MUST 为 `lite`、`full` 之一——即创建时所选择的形态（参见 [Lite 计划](/spec/lite-plans)）。它在清单层面是不可变的：后续从 Lite 到 Full 的晋升记录在 `state.json` 中，绝不通过重写清单来完成。

`parent_plan` 将子计划链接至其编排者计划（`{repo}:{plan_name}`，或 `null`）。

`created_by` SHOULD 标识创建代理与模型。它 MUST NOT 包含机密信息、令牌或显示名称以外的用户标识符。

## `state.json` —— 实时执行状态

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

一份 Lite 计划的任务条目使用 `inline` 定位符，指向该任务在 `README.md` 中的锚点，而非单独的文件——条目的其余部分（关卡、outcome、状态）工作方式完全相同：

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

### 格式、物化、批准与晋升

`format` MUST 为 `lite`、`full` 之一，并与清单的 `plan_format` 保持一致——但此处可变，与清单不同，因为一份 Lite 计划 MAY 之后晋升为 Full。`materialization` MUST 为 `materializing`（计划文件夹正在写入）、`ready`（物化已完成）或 `promoting`（一次 Lite 到 Full 的晋升正在进行）之一。`approval` MUST 为 `pending`、`approved`、`pre_approved` 之一；它在本模式中是 OPTIONAL 的，使得在其被记录之前写入的计划仍然符合规范——当它缺失时，将 README 的 `Approval` 行视为其值，若两者皆无则视为 `pending`。`promotion` 在晋升之外为 `null`，或者在 `materialization` 为 `promoting` 期间，是一个记录晋升意图与目标任务的对象。这些字段所编码的完整生命周期参见 [Lite 计划](/spec/lite-plans)。

### 任务条目

每项任务——在 Full 计划中是单独的文件，在 Lite 计划中是内联的 `{#task-N}` 记录——MUST 在 `tasks` 中恰好有一条记录，以其编号（`id`）与其 `locator` 为键。`locator.kind` MUST 为 `file`（Full——`value` 是任务的文件名）或 `inline`（Lite——`value` 是任务的锚点，`#task-N`）。

`status` MUST 为 `pending`、`in_progress`、`completed`、`blocked`、`skipped` 之一。`skipped` 仅在用户通过 `refine` 明确将任务从范围中移除时有效；`state.json` MUST NOT 被用于静默跳过工作。

`completed` 条目 MUST 携带 `completed_at`，以及在计划提交的情况下，携带短 `commit` 哈希——这是计划到代码的可追溯性链接。

### 关卡记录

验证命令的每次运行都 SHOULD 被记录为一条关卡记录：`command`、`passes`（布尔值）、`exit_code`、`last_run`，以及一段简短的人类可读 `evidence` 字符串（摘要行或 计划自身 `analysis_results/`（位于计划自身的文件夹内，绝不在仓库根目录）下的路径，绝非完整的命令输出）。

任务 MUST NOT 在 `state.json` 中被标记为 `completed`，如果其任何关卡记录的 `passes: false` 且没有后续通过的运行。关卡记录是"在没有证据的情况下绝不标记完成"这一模式的机器等价物——每条记录中 `passes` 标志防止过早完成的模式。

### 作为情节记忆的 outcome 记录

已 `completed` 的任务 SHOULD 携带一条 `outcome` 记录：尝试了什么（`tried`）、失败了什么（`failed`）、有效的是什么（`worked`），以及自由格式的 `notes`。每条记录保持一行。

outcome 记录使已完成的计划成为可检索的**情节记忆**：代理（或记忆索引平台）日后可以回想起某个问题是如何解决的，而不仅仅是知道它被解决了。它们馈送给任务内的技能处置与 Final Review 的技能决策核对，后者在挖掘模式时读取它们。在 Hermes 等对代理记忆建立索引的平台上，`state.json` 中的 outcome 记录使已完成的计划可在未来的会话中直接检索。

### 检查点与阻塞状态

`checkpoint` 记录当前任务内最细粒度的续行点：任务 `id`、自由格式的 `step` 定位符、时间戳，以及一行备注。代理 SHOULD 在任何时候暂停任务内部时更新它；在无人值守模式下的任何计划中断前 MUST 更新它。

`blocked` 为 `null` 或 `{ "task": N, "reason": "...", "since": "...", "needs": "..." }`。遇到停止条件的无人值守代理 MUST 在停止前填充 `blocked`——这是守护进程的下一次心跳或人类了解计划为何停止的方式。

## 投影与协调

Markdown MUST 在每次分歧中获胜。若 `state.json` 显示任务 4 已 `completed`，但计划 README 显示未勾选的复选框，则状态文件已过时。

续行代理 MUST 在继续之前将 README 复选框列表与 `state.json` 进行比较。若出现去同步，它 MUST 从 Markdown（以及在有 git 的情况下从 git 日志）重新生成 `state.json`，在 `PROGRESS.md` 中记录此次协调，然后才能继续。

`verify` 子技能 MUST 将去同步视为符合性发现：报告哪些任务产生分歧以及分歧方向。

执行代理以外的工具 MUST 将两个 JSON 文件视为只读。

## 受保护的状态更新

日常进度写入通过一个随技能一同分发的定向更新器完成，而非整份文件重写。它会直接拒绝格式错误的状态，并且拒绝在没有附带非空关卡证据的情况下将任务标记为 `completed`——对于自身输出包含竖线字符的命令，提供了 `--gate-json` 形式，更新器接受上文所述的同一个封闭关卡对象。重试仅替代其自身命令；不同的命令各自保留独立的记录。`--block-reason` 记录一个阻塞；`--resolve-blocker` 仅解除当前任务的阻塞，绝不涉及其他任务。被跳过的工作永远不能使一份计划变为 `completed`。`--reopen-reason` 记录调用者通过 `refine` 修订计划的意图——该修订及其使之失效的任何证据 MUST 首先记录在任务日志中。`--expected-sha256` 会拒绝针对已经发生变化的状态快照的写入。一个协作式的 `.lock` 目录对并发写入者进行序列化；在移除之前，MUST 先检查已崩溃写入者的锁，且不对绕过该锁的编辑器提供任何保护。这些记录只是断言结果——它们本身并不能证明某条命令确实执行过，或其输出在语义上被接受。

## 经验证的计划发布

在宣布完成之前，已完成的任务日志（每条都携带其**技能处置**，以及在 Final Review 中的**文档决定**）、README 索引与 `PROGRESS.md` MUST 基于已获得的来源与验收结果撰写。计划的最终任务随后通过随技能分发的终结器关闭：其终结转换会在写入状态之前，对照计划的每一项产物验证已完成的候选，之后再核验文件，并记录一份 `analysis_results/FINALIZATION.json` 收据。绝不能用一个凭空捏造的通过关卡来支撑此次转换——该收据是对实际检查内容的外部证据，绝非自身的前提条件。随后针对磁盘上的真实产物运行 `bash ../verify/conformance.sh --plan PLAN_name`。

一次被中断的发布会留下一个 `.finalizing.json` 标记；在检视证据、且恢复辅助工具针对同一候选成功运行之前，常规验证会失败——不会凭假设恢复任何发布。一个过期的协作锁在移除之前，需要确认没有写入者仍处于活动状态。此层中的任何内容都不会提交、推送、执行已存储的关卡命令，也不会静默修复计划的 Markdown。缺少 Python 解释器会产生 `UNVERIFIED`，绝不会产生 `completed`。

## 证据真实性与修订

对任务范围、验收标准或延期的每一次变更，都携带一条持久的修订记录：原始标准的原文、观察到的内容、处置方式、理由、其背后的权威来源（用户、开发者或证据）、受影响的任务，以及哪些证据被使无效或被保留。修订被追加，绝不倒填日期；`manifest.json` 保留其创建时的出处，绝不会为匹配已变更的实时范围而被重写。

五种证据状态描述了一条任务记录可以据以关闭的依据：

- **已完成的调查** —— 真实记录的工作；它仅能针对一条点名它的修订标准关闭任务，绝不能针对原始标准本身关闭。
- **未执行的场景** —— 记录为未执行；它在任何时代都不构成通过证据。
- **延期的要求** —— 该标准移至一个具名的目标任务，并附带已记录的权威来源；只有该修订才能关闭源任务。
- **失败的关卡** —— 在同一验收意图被重新运行并通过之前，始终保持失败状态；一次重试仅替代其自身命令。
- **达成的产品成果** —— 按原文所写的标准，由其自身关卡验证；这是唯一能够使任务在不作改动的情况下完成的状态。

只要记录允许，强制执行就是机械化的。标记为「因 refine 而失效」的关卡证据是被保留的历史记录，绝非通过证据，一项仍依赖它的已完成任务会被检查器报告。一条通过记录，若其自身文本承认该检查从未真正运行过（例如「从未进入」「未运行」或「无法测量」），即构成矛盾，会以同样方式被报告——一项完成状态的任务，若其自身日志仍写着 `Status: pending`，同样如此。超出这些范围的叙事性矛盾——例如一份报告的结论与其自身检查清单相悖——需要人工审阅；检查器只报告记录所言，而非散文所暗示的含义。用户 MAY 明确接受一项附带已记录权威来源的有限例外；无人值守的预先批准绝不等同于放弃核心目标的全面许可，一项无法满足的强制性标准是一个阻塞，绝非已完成的工作。

## 计划状态读取接口

技能包之外的工具——守护进程、舰队地图、仪表板——SHOULD 通过 `shared/plan_status.py --dwp <dwp_dir> [--plan <name>] --json` 读取计划状态，而不是解析 `state.json`、日志、快照或交接包，因为这些结构随计划代际而定。输出符合 [`dwp-plan-status/v1`](https://deepworkplan.com/schema/dwp-plan-status/v1.json)，它在 v1 内只做增量变更。

- **每份计划一个状态**，按顺序判定：`unknown`（记录不可读，绝不猜测）、`completed`、`blocked_human`、`blocked_lead`、`pending_handoff`、`in_progress`、`not_started`。
- **循环据以行动的内容：** `approved`（有一项批准引用了现行契约）、`began`、`journal_seq`（只增不减，因此观察方以它作为状态转换的依据）、`last_activity`、`handoff.written_at`，以及 `orchestration`——当前任务的 `routing`、`scheduling.pool`、`scheduling.worker_exhaustion`、`autonomy.appointment` 和 `autonomy.successor_kinds`，缺失时各为 `null`。
- **最终完成：** `completed` 是终态，并带有 `final: true`。如果某项任务仅剩的未满足标准都要靠人工签核才能关闭，它读作 `blocked_human`，并附带 `needs: sign-off: <criterion ids>`，而绝不是 `completed`。
- **Lane 与队列：** `lanes` 列出日志中受委派的 lane，未结束的在前；顶层的 `queue` 报告每个队列项及其 `ready` 判定。
- **只读、不报存活、不泄露：** 该命令不写入任何内容，不说明某个代理此刻是否在工作，并返回相对于 `.dwp` 的路径。退出码：`0` 表示已输出报告，`2` 表示用法错误或 `--plan` 未知。

## 下一步行动步骤

当代理被要求继续一份计划——由它自己的循环、它的 lead 或守护进程提出——时，它运行 `shared/next_action.py --plan <plan-dir> [--json] [--nudge]`，而不是整个续行流程。该步骤恰好指明一个动作：`done`、`blocked`（附带 `needs`）、`accept_handoff`、`complete`、`gate`、`start`、`stalled`（带 `--nudge` 时，参见[循环工程](/zh/spec/loop-engineering)）或 `unknown`（记录不可读或没有契约：改用续行流程）。输出符合 [`dwp-next-action/v1`](https://deepworkplan.com/schema/dwp-next-action/v1.json)，不写入任何内容（带 `--nudge` 时只写入它的计数器文件），并且只携带 id、契约中精确的关卡命令以及阻塞的 `needs`。如果没有任何批准引用某份计划的现行契约，该计划回答 `blocked`（C1，人类）。

每份报告都带有宿主循环裁定 `loop`：只要代理还能行动，它就是 `continue`；当且仅当动作为 `done`、`blocked`、`stalled` 或 `unknown` 时，它才是 `stop`。文本形式以 `loop: continue` 或 `loop: stop (<reason>)` 结尾。宿主循环——Claude Code `/loop`、Codex `/goal`、无头 shell 循环、`shared/loop.sh`——依据这一裁定结束，而不依据代理推断出的任何内容。自技能包 8.1.1 起，JSON 报告还带有 `progress`，它是计划真实进度（状态、已开始和已关闭的任务、已满足的标准、阻塞、交接）的不透明指纹：停滞就是一连串指纹保持不变的继续提示，因此一次拒绝或一次失败的关卡运行绝不算作进展；而在计划应做的受保护收尾仍未完成时，它绝不会读作已完成。只比较指纹是否相等。该步骤不增加任何权限：每个动作仍然要经过 ledger 的关卡。一个继续轮次读取 12.3 KB 的指令，而不是续行流程读取的 32–109 KB（以字节计，在技能包中测得，而非 token 数）。

## 模式版本控制

两个模式均通过 URL 进行版本控制。版本内允许添加字段；重命名或重新定义字段类型需要新的模式版本以及规范变更日志中的迁移说明。本次修订为两个模式引入了 `/v2.json`：任务条目的 `file` 字段变为一个带类型的 `locator`（`{"kind": "file" | "inline", "value": ...}`），清单新增 `plan_format`，状态文件新增 `format`、`materialization`、`approval` 与 `promotion`——这些字段共同满足了 Lite 计划的需要（参见 [Lite 计划](/spec/lite-plans)）。`/v1.json` 的清单与状态文件仍然有效，绝不会被静默重写为 v2；一次 `refine` 会话 MAY 有意迁移它。清单中的 `spec_version` 字段固定了计划创建时所依据的 DWP 规范版本；遇到比其已安装规范更新的计划时，代理 SHOULD 明确说明，而非猜测。

## v7 与 v6 架构与兼容性

当前 8.x 技能包默认创建 **v8** 计划。v8 是 v6 记录层的一个契约代际：[v7 清单](https://deepworkplan.com/schema/plan-manifest/v7.json)指向 [v7 契约](https://deepworkplan.com/schema/plan-contract/v7.json)——即 v6 契约加上可选的 `parallel_safe` 任务标记——并且每个 [v7 日志事件](https://deepworkplan.com/schema/journal-event/v7.json)还可以记录一次 `delegation`（launched、completed、failed、cancelled）；它本身绝不构成证据：受托代理的结果在计划自己的运行器观察到之前始终只是断言。实时快照与任务上下文清单与 v6 共用。一个计划绝不混用代际，明确的 `v6` 请求仍会生成 v6 计划。

v6 保留 v5 方法论，并为新计划增加更严格的工程结构。身份清单指向有版本的契约；只追加的日志记录授权和事件；任务上下文清单明确上下文选择；调度器只派发符合条件的工作；实时投影是由日志生成的快照 `state.json`。空能力允许列表会被拒绝。这些变化是架构决策，并非代理结果更好的证据：尚未测量代理结果的非劣效性。

v6 清单与实时快照的架构地址：

- `manifest.json` — https://deepworkplan.com/schema/plan-manifest/v6.json (v7: https://deepworkplan.com/schema/plan-manifest/v7.json)
- `state.json` live projection — https://deepworkplan.com/schema/plan-snapshot/v6.json
- Contract — https://deepworkplan.com/schema/plan-contract/v6.json (v7: https://deepworkplan.com/schema/plan-contract/v7.json)
- Journal events — https://deepworkplan.com/schema/journal-event/v6.json (v7: https://deepworkplan.com/schema/journal-event/v7.json)
- Task context manifest — https://deepworkplan.com/schema/context-manifest/v6.json

v6 实时投影是快照，而不是重命名的 v5 状态文件。`plan-state/v5.json` 仍为 v5 计划发布；不存在 `plan-state/v6.json`。现有 v1、v2 和 v5 计划保留记录的架构代际，不会被静默重写。

新计划会获得至少三位数、单调递增的数字 ID（例如 `PLAN_001_add_payment_webhooks/`）。冻结的 v5 schema 会把数字 ID 计作一个单词，因此 v5 slug 为 2–4 个单词；v6 与 v7 slug 为 2–5 个单词。现有未编号的 `PLAN_<slug>/` 文件夹继续可读，且永不重命名。存在编号计划时，`latest` 指向数字 ID 最大的计划。
