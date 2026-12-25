---
title: Agentkit
description: "一条命令驱动所有终端编码代理：每个配置档对应一个账户，ak pick 选出剩余配额最多的账户，默认完全自主且可退出，并支持无头运行。"
kind: addon
lang: zh
order: 8
---

# Agentkit 附加组件

每个终端编码代理都有自己的一套参数用于继续会话，有自己的方式隔离第二个账户，有自己的无头模式，也有自己用于跳过权限提示的开关。**[coding-agents-kit](https://github.com/DailybotHQ/coding-agents-kit)** 在它们之上提供统一的命令界面：`ak <kind> [@profile]`。

这个附加组件把该工具包集成进 **DWP v8**（技能包 `v8.2.0`），作为**无头**委派传输方式。它是可选的：没有它，每项任务都在当前会话中运行，与以往完全一样。工具包本身是一个 MIT 产品，脱离 Deep Work Plan 也能使用。

Deep Work Plan 有四大支柱：规范先行、代码仓库就是 harness、Loop engineering 和可测量的效率。插件与集成可以扩展 harness 和循环；方法论本身即可独立运作。

## 工具包为你提供什么

- **所有 CLI 共用一套语法。** `ak claude`、`ak codex`、`ak cursor`、`ak opencode`、`ak pi`、`ak cline`、`ak grok` 和 `ak antigravity`，以及各提供方路由（Z.AI GLM、Azure OpenAI、xAI 和 Gemini API），使用相同的会话参数：`-c` 继续，`-r <id>` 恢复。
- **配置档。** `ak claude @work` 在独立的主目录中运行第二个账户，与第一个账户相互隔离。
- **无头运行。** `ak run <kind> -- "<prompt>"` 以非交互方式运行一条提示，并返回有文档说明的退出码，也可选择以单个 JSON 对象返回。
- **图片与音频。** `ak image`、`ak audio` 和 `ak media` 让任何代理或脚本都能通过 Codex 账户获取媒体文件（[工作方式](#图片与音频)）。
- **诊断工具。** `ak doctor --json` 报告已安装哪些 CLI、有哪些配置档，以及已设置的密钥的名称——绝不报告其值。
- **经校验的安装。** `ak install <cli>` 从供应商的官方渠道以固定版本安装缺失的 CLI，并对照固定的 sha256 或 npm 注册表的完整性信息进行校验。
- **熟悉的名称。** 两个别名预设，在你启用之前保持关闭：`classic`（`claudex`、`codexx`、`cursorx`、`opencodex`、`pix`、`clinex`、`grokx`）和 `providers`（`claude-glm`、`codex-azure`、`codex-xai`、`pi-glm`、…），每个都对应一个 `ak <kind>`。

## 账户、配额与账户选择

自 `v1.0.1` 起，每个配置档（包括 `@default`）都是配置文件根目录下独立目录中的独立账户，可防止状态泄漏与凭据冲突。 `ak profiles` 列出它们及其登录状态和密钥名称；`ak profiles --json` 为工具提供同一份列表（schema `profiles-v1`）。自 `v0.5.1` 起，它会报告 Claude Code 令牌的实际位置——`file`、`keychain`（macOS）、`none` 或 `unknown`——仅检测其是否存在，从不读取机密；并且能识别 Linux 上的 Cursor 登录，无论是在容器中还是在 Linux 主机上。自 `v0.5.2` 起，`AGENTKIT_DEFAULT_PROFILE_<CLI>` 指定不带参数的 `ak <cli>` 所使用的账户（位置参数 `@profile` 仍然优先），开发容器正是借此选择它所共享的主机账户。自 `v0.5.3` 起，当与另一台机器共享的 Codex home 记录了一个不在本机上的后台守护进程时，`ak codex` 会添加 `--no-daemon`。

`ak usage`（也可用 `ak status`）列出工具包所知的每个 CLI 的每个账户，在其所属 CLI 下每个账户和配置文件一行：Claude Code 订阅（5 小时、每周和按模型的窗口）、通过 ChatGPT 登录的 Codex、Z.AI 编程套餐密钥，以及自 `v0.7.0` 起在 Linux 和容器中通过 Google 登录的 Antigravity（agy 自身 `/usage` 面板中的五小时和每周窗口）均显示实时配额。无法读取配额的账户仍有自己的一行：显示 `n/d` 并附上其连接方式和原因——Cursor、Grok、xAI、Azure OpenAI、Gemini API 密钥，或保存在 macOS 钥匙串中的 Antigravity 登录——或者显示 `no login` 并附上用于登录的命令，因此该表也能显示每个 CLI 的哪些账户已连接。该命令只读：从不刷新登录、从不打印令牌，也从不在配置文件中写入任何内容。`--json` 为工具提供同一份列表（schema `usage-v1`）。这些用量端点属于厂商内部接口，并非官方接口。

`ak pick <kind>` 读取同样的行，选出余量最多的账户。`--count N` 返回最多 N 个账户，按优劣排序；`--exclude @<profile>` 排除一个忙碌的账户；`--model` 计算单个模型的每周窗口；`--need 5h:40` 在余量不足时拒绝选择。`--json` 输出 schema `pick-v1`。

```bash
ak usage                   # 每个账户和配置文件的配额
ak pick claude --count 3   # 余量最多的三个 Claude 账户
ak claude @work --trust-cwd  # 第二个账户，文件夹已预先信任
ak profiles --json         # profiles-v1，供工具使用
ak setup verify            # 按顺序的检查，每项附带修复命令
```

`--trust-cwd`（或 `AGENTKIT_TRUST_CWD=1`）预先信任代理启动时所在的文件夹，使 Claude Code 与 Codex 打开时不再出现文件夹信任界面。`ak setup probe | verify | docker` 是由 `agentkit-setup` 技能驱动的只读助手，用于检查机器、验证安装，并生成按标签固定且经过校验的容器配方。

## 多个代理，多个账户

`agentkit-orchestrate` 技能（`ak --skill orchestrate`）教代理把工作分摊到多个代理、账户和厂商上。自工具包 1.6.0 起，它改用两条命令来代替手动循环：`ak run <kind> --pick --failover N` 在 `ak pick` 选出的账户上运行一个无头被委派者，并且只有当该次尝试根本没有启动，或一次新的用量读数表明该账户额度已耗尽时，才会转到另一个账户（若带有 `--fallback`，则转到另一种 kind）；`ak fanout run --tasks FILE` 把 N 个任务作为 N 条通道运行，每条通道都在自己的 git worktree 中使用一个新分支，并输出一个 `fanout-v1` 结果。仓库自己的验证关卡仍会检查每个结果。`ak fanout` 从不合并、推送或变基，而且除非另有指示，`ak fanout clean` 会保留未提交的工作和未合并的提交。工具包负责观察、计算和运行；它从不调度。由主导者——你，或你委托的代理——做决定，只使用你自己的账户，并遵守每个厂商的条款。

对于长时间的交互式通道，每条通道在 [Herdr](/kit/herdr) 窗格中以自己的账户运行。方法论章节[运行多个代理](/methodology/06-orchestration)描述了完整的模型：主导者与其通道、按余量选择的账户、herdr-peers 协调，以及每个仓库一个分支、一次发布；[集群自主](/zh/methodology/07-swarm-autonomy)则补充了容量检查、交接与主导者继任。

## 容量与租约

自 `v0.6.0` 起，代理可以在每个任务边界以低成本查询自己的账户还剩多少余量——正是这一信号，让代理集群能在账户耗尽之前把工作交接出去（[集群自主](/zh/methodology/07-swarm-autonomy)）。

- **`ak capacity --self --json`**（schema `capacity-v1`）给出正在运行的账户的 `headroom_pct`、其 `binding_window`、`resets_at` 以及一个 `verdict`：`ok`、`low`（25 % 或更低）、`critical`（10 % 或更低，或已被限流）或 `unknown`（没有配额来源：Cursor、Grok，或 macOS 上的 Antigravity）。它使用与 `ak pick` 相同的算法，因此两者从不矛盾；它读取保留 300 秒的用量缓存（`--max-age`），因此在每个任务边界检查一次的成本依然很低。`--self` 解析出由 `ak` 启动的那个账户；不在 `ak` 启动的环境中时，它以退出码 3 退出，从不猜测。`ak usage` 仍然实时读取并刷新缓存。
- **阈值与演练。** `AGENTKIT_CAPACITY_LOW` 和 `AGENTKIT_CAPACITY_CRITICAL`（或 `--low` 和 `--critical`）用于调整阈值。`AGENTKIT_CAPACITY_CAP=@<profile>=<pct>` 只能调低读数——演练正是借此让一个账户显得余量不足——绝不能让账户显得余量更多。
- **`ak lease <kind> @<profile> --owner <addr>`** 为一条通道占用一个账户；继任者接受交接后，`ak lease release …` 将其释放，`ak lease ls` 列出各租约（schema `leases-v1`）。一个 Codex 配置档只接受一个租约——每个认证文件一个写入者——并且只有租约所有者才能释放租约。租约会过期，它们只是记录数字、配置档名称和窗格地址的建议性记录，绝不是凭据。
- **`ak pick <kind> --owner <lead>`** 计入每个有效租约，包括所有者自己的租约：它按 `headroom / (1 + leases)` 对候选账户排序，并且从不提供已被租用的 Codex 账户，即使对其持有者也不提供。`--reuse @<profile>` 将所有者自己的某个租约转交出去，例如交给某条通道的继任者。不带 `--owner` 时，排序不变。

```bash
ak capacity --self --json                        # 本代理自身的余量与判定
ak lease claude @work --owner local:w2:p1        # 为一条通道占用一个账户
ak pick codex --owner local:w1:p1 --count 2      # 跳过已租给他人的账户
```

工作只在你为计划声明的账户之间转移，并遵守每个厂商的条款：任何代理都不会创建账户、续期登录或使用 Codex 的重置额度。Deep Work Plan 技能包通过自己的辅助程序读取判定结果，并把它转化为继续、准备或交接；没有该工具包，或工具包版本较旧时，容量报告为未知（unknown），绝不报告为 ok。

## 图片与音频

自工具包 1.8.0 起，任何代理或脚本都可以向 Codex 账户请求图片和音频。Codex 使用自己的登录进行生成；`ak` 检查文件，把它们放到你指定的位置，并打印其路径。目前只有 Codex 这一个代理能够生成。

```bash
ak image -o hero.png --aspect 16:9 -- "A lighthouse at dusk, flat illustration, no text"
ak audio -o ding.mp3 --type sfx --seconds 2 -- "One soft bell, close and dry"
ak media -o cover.png -o theme.mp3 -- "A cover and a short theme for a podcast about the sea"
ak media check --json   # 哪些账户能够生成，以及还缺什么
```

**你需要准备什么**

- 图片：一个通过 ChatGPT 登录的 Codex 账户。
- 音频：还需要 Sound 插件（`audiogen`），在每个配置档中各安装一次：打开 `ak codex @work`，输入 `/plugins`，然后选择 Sound。`ak` 从不替你安装插件或登录。
- `ffmpeg`：除 PNG 和 WAV 之外的所有格式都需要它。

**你可以预期什么**

- `ak` 证明文件是完整的，并且格式与其文件名所示一致。它不评判画面或声音的好坏：请自行检查结果。
- 没有 `--overwrite` 时，绝不会替换已有文件。`--skip-existing` 保留有效的文件，只生成缺失的文件。
- 每次生成都计入该账户自身的限额，因此不会自动重试任何内容。
- 无论权限姿态如何，负责生成的代理都只能在一个私有的作业文件夹中写入。
- 一次请求最多可包含 8 张图片、8 个参考文件（`--ref`）和 180 秒音频。`ak media batch FILE` 最多运行 32 个作业，同时最多运行 4 个。
- `--new-voice` 允许代理在账户中创建并保存一个声音。不带该参数时，需要新声音的请求会以 `blocked` 状态停止。

如果要向已在另一个窗格中打开的 Codex 代理提出请求，`ak media brief` 会写出请求内容，`ak media verify` 会检查它返回的文件。全部选项见工具包的[媒体指南](https://github.com/DailybotHQ/coding-agents-kit/blob/v1.8.0/docs/media.md)。

## 安装

```bash
git clone --branch v1.8.0 https://github.com/DailybotHQ/coding-agents-kit && ./coding-agents-kit/install.sh
ak doctor
```

要求：macOS 或 Linux 上的 `bash`，以及 `python3` 3.9 或更新版本；仅此而已。Windows 使用 `install.ps1`。请固定 `v1.8.0`：`v0.2.0` 和 `v0.2.1` 不受支持。可使用发布版本的 `SHA256SUMS` 资产对其进行校验。

| 项目 | 值 |
|---|---|
| 产品 | `DailybotHQ/coding-agents-kit`，标签 `v1.8.0`，接口 1 |
| 注册表键 | `.dwp/config.json` 中的 `agentkit` |
| 传输方式 | 无头：每个被委派者在专用的 git worktree 中执行一次 `ak run` |
| 提供 | `subagents`、`cancel_children`、`model_routing` |
| 要求 | 计划契约中的 `agent_delegation` 授权 |

**自 `v1.0.0` 起稳定。** 工具包的公共接口遵循语义化版本，仅在新的主版本中才会发生不兼容的变更：命令面（`providers.toml` 中每种类型对应的 `ak <kind> [@profile]`，以及每个动词及其文档化的参数）、权限姿态、接口 1（`ak doctor --json`、`ak env`、`ak run` 的语法与信封）、JSON 模式（`doctor-v1`、`usage-v1`、`pick-v1`、`capacity-v1`、`leases-v1`、`profiles-v1`、`setup-probe-v1`、`setup-verify-v1`），以及安装布局和 env 文件中的变量名。`v1.0.0` 相对 `v0.7.1` 没有改动任何命令、参数、键或模式。

1.2.0 版本新增 **`ak last`**：每个交互式启动都会按工作目录记录其 kind 和 profile；`ak last` 在任意终端用 `-c` 重新启动它（在该目录继续最近的会话），`ak last -r` 在该账号打开 CLI 的选择器，`ak last ls` 列出记录。在 Herdr 面板内的启动也能在 Herdr 重启或机器重启后恢复：面板通过 `ak --resume` 回到同一账号，密钥来自环境文件，权限姿态保持不变（`AGENTKIT_HERDR_RESUME=0` 可关闭）。

套件 1.3.0 版（接口 1 不变）新增 **pick-v2**：`ak pick --kinds codex,claude` 跨 kind 排序，`--model-for KIND=NAME` 按 kind 覆盖模型，`--json` 返回启动契约——带 `launch.permissions`（`auto` 或 `ask`）的 `launch.argv` 以及 `qualifies: false` 形式。`--model` 成为映射到各 CLI 自身旗标的主旗标（codex 为 `-m`）——对透传 `--model` 的脚本来说是行为变更。

套件 1.4.0 版（接口 1 不变）新增 **`ak update`**，仅可由人类调用：它以 `ak install` 的验证方式将 CLI 带到供应商的最新版本——发现、验证、安装并原子性地重新固定本套件的 `providers.toml`（保留 `.bak`）。`--take-over` 用于替换供应商管理的符号链接，除非指名否则拒绝降级，且只有当 PATH 解析到新版本时更新才算生效。

## coding-agents-kit 1.5.0 起（接口 1）

此版本为 `ak run --json` 增加 `tokens` 字段，其中只包含 CLI 报告的计数（`input`、`output`、`cache_read`、`cache_write` 和 `total`）。未报告的值保持为 `null`；kit 不会推算。`ak usage --json` 增加包含 `runs`、`tokens` 和 `coverage` 的 `advisory` 块。该块仅供参考，不会改变供应商配额窗口、容量判定或 `ak pick` 的资格。

启用 `--ask` 或 `AGENTKIT_PERMISSIONS=ask` 时，`ak` 现在会强制使用各 CLI 明确的 ask 模式；没有 ask 标志的 CLI 行为不变。启用此退出选项时，pick-v2 的 `launch.argv` 以 `--ask` 结尾。herdr-peers (v2.0.2) 或更高版本接受这个尾随参数；v2.0.1 会拒绝它。

## coding-agents-kit 1.5.1 起（接口 1）

这是一个补丁版本，`ak doctor --json` 的格式不变。`ak install` 和 `ak update` 现在使用 `--include=optional` 安装 npm CLI，因此 Codex 会保留各平台的原生二进制文件。已安装的 CLI 必须能够启动（`--version` 以 0 退出，在没有密钥变量的情况下探测）；否则 `ak` 会重新安装一次，若仍无法启动，则附上该 CLI 自身的错误并报告安装失败。`ak doctor` 会标出能被找到但无法启动的 CLI，并给出修复方法。

## coding-agents-kit 1.6.0 起（接口 1）

每一项变更都是增量性的；在不使用新标志的情况下，`ak run` 信封、每个 CLI 收到的 argv 以及退出码都保持不变。

- **`ak run --pick`** 自行选择账户，并支持 `--failover N`（0–3）、`--fallback KIND,…`、用于为每次尝试持有一个租约的 `--owner ADDR` 以及 `--exclude @profile`。只有当 `--cwd` 是一个保持原样的 git worktree 时，它才会转移到下一个；单纯的失败或超时从不重试。
- **`ak fanout run|ls|clean`** 把 N 个任务作为 N 条并行通道在各自的 worktree 中运行，并输出一个 `fanout-v1` 结果。
- **`ak ps [--all] [--json]`** 列出正在运行的交互式会话以及各自使用的账户（`sessions-v1`），不查询任何厂商；herdr-peers 2.4.0 读取它，以便在其舰队地图上显示账户和用量。
- **声明的账户池**：`--only @a,@b` 或 `AGENTKIT_POOL` 把每一次选择（包括故障转移）都限定在这些配置档之内。
- **模型策略**：`~/.config/agentkit/models.toml` 中的模型策略为每种 kind 或 CLI 设置默认模型，为每个任务类别设置模型（`--class reasoning|execution`），并设置拒绝列表和版本下限。它以退出码 2 拒绝，绝不会替换为其他模型；没有该文件时，一切不变。
- 对于当前无法读取的账户，`ak usage` 会继续显示其最后一次已知读数，以变暗并标注日期的方式呈现，并且绝不会用它来选择账户。
- 新增 schema `sessions-v1`、`fanout-v1` 和 `run-envelope-v1`；`usage-v1` 中的可选键 `last_known` 和 `pick-v2` 中的 `class`。

工具包 v1.6.2 是一个维护版本，没有运行时变更。

## coding-agents-kit 1.7.0 起（接口 1）

这是一个次要版本；接口 1 不变。

- **Qwen Code**（`ak qwen`）：通过 `QWEN_HOME` 管理配置，以 `--yolo` 作为自主标志，退出自主模式时使用 `--approval-mode default`，`ak install qwen` 固定到 npm 完整性校验。
- **本地模型**：`claude-local`、`codex-local`、`opencode-local`、`pi-local` 和 `qwen-local` 将各个 CLI 指向由 LM Studio（默认地址）、Ollama、llama.cpp 或 vLLM 提供的模型。`LOCAL_LLM_MODEL` 指定模型，绝不擅自假定；`LOCAL_LLM_HOST` 用于更换服务器。
- **类型别名**（`AGENTKIT_KIND_ALIASES`）：为任意类型起的自定义名称，所有命令都接受；别名绝不会遮蔽某个类型或 CLI。
- **Omarchy**：`@default` 跟随 Omarchy 为 Claude、Codex 和 Grok 选定的订阅账户，`ak doctor` 会显示 Omarchy 部分；`AGENTKIT_OMARCHY=0` 可将其关闭。`ak update` 会跳过归发行版软件包所有的 CLI，而不是安装一份会被系统版本遮蔽的副本。

工具包 v1.7.1 是一个补丁版本：本地模型类型默认最多请求 8192 个输出 token（`LOCAL_LLM_MAX_TOKENS`，原为 4096），工具包内置的技能升级到技能包 8.1.7、herdr-peers 2.4.3 和 AI Diff Reviewer 3.4.5。接口 1 不变。

## coding-agents-kit 1.8.0 起（接口 1）

这是一个次要版本；接口 1 不变，因为只新增了键和参数。

- **媒体命令**：`ak image`、`ak audio` 和 `ak media`（见[图片与音频](#图片与音频)），以及 `agentkit-media` 技能（`ak --skill media`）。
- **`ak run --resume ID`** 让无头会话再进行一轮，适用于 Claude、Codex、Cursor、OpenCode、Pi、Grok、Antigravity 和 Qwen Code。运行信封现在带有用于恢复会话的 `session_id`。
- **更多运行方式**：`--with <options> -- "<prompt>"` 传递 CLI 自身的选项，`--image FILE` 附加一张图片（Codex），`--prompt-file FILE` 从文件读取提示，而 `ak <kind> --headless` 是 `ak run <kind>` 的另一种写法。
- **模型**：`--model`、`--class` 和模型策略现在也涵盖 Cursor、Grok 和 Antigravity。

## 默认自主运行，退出选项始终优先

自 `v0.2.0` 起，`ak <kind>` 以**自主模式**启动每个代理：它会添加 CLI 自身的自主参数，该参数只保存在工具包的 `providers.toml` 中。自主模式面向可丢弃或沙箱化的环境，例如开发容器。

**退出选项始终优先**：在单条命令上使用 `--ask`，或在环境或工具包的 env 文件中设置 `AGENTKIT_PERMISSIONS=ask`，即可抑制该参数，即使同一条命令带有 `--auto` 也是如此。已选择退出的会话会把退出选项传递给它启动的代理。在主机上，请设置退出选项。

该附加组件不写入任何自主参数，也从不传递 `--auto`。当计划记录了退出选项时，它会传递 `--ask`。在主机上授予 `agent_delegation` 的计划，即接受被限制在各自 worktree 中的自主被委派者，而 worktree 并不是沙箱。

## 它为计划添加了什么

在契约授予 `agent_delegation` 的 v7 或 v8 计划中，`execute` 可以把一项 `parallel_safe` 任务交给另一个 CLI：它创建一个专用的 git worktree，在其中带超时地运行 `ak run`，并把结果收集到计划的 `analysis_results/delegations/` 中。在计划自身的门控运行器观察到之前，该结果都属于 `asserted` 证据。取消一个被委派者会停止其整个进程树。

## Agentkit 还是 Herdr

| 情形 | 使用 |
|---|---|
| 一项有边界、声明了输出的 `parallel_safe` 任务 | Agentkit（无头） |
| 任务需要交互、运行时间长，或位于另一台机器上 | [Herdr](/kit/herdr)（窗格中的一个对等方） |

二者可以组合：herdr-peers 可以使用 `ak env <kind> @profile` 输出的环境，在窗格中启动一个对等方。同时运行多条通道时，请参阅[运行多个代理](/methodology/06-orchestration)。

herdr-peers 2.0.0 使用此接口运行可选的 autopilot brain：`ak pick --kinds ... --json` 返回 pick-v2 启动契约；Herdr 会验证该契约，要求 `launch.permissions: ask`，然后启动返回的 `launch.argv`。brain 不能启用 autonomy 或 bypass 标志。`ak update` 仍只能由人调用；brain 不会更新 CLI。

## 备注

可选且绝非必需。API 密钥的值绝不会被打印、记录到日志或写入配置文件；有文档说明的例外是 Cline，它通过命令行接收密钥。OpenCode、Pi、Cline 和 Grok 的结果提取依据供应商文档构建，尚未在真实账户上实际运行过；无法识别的输出会回退为原始文本。
