---
title: "Deep Work Plan のキット"
description: "スキルとその九つのサブスキル、コマンド、エージェントアダプター、オンボーディングプリセット、オプトイン式アドオン、そして Deep Work Plan をどこでも実行可能にする事例。"
lastUpdated: 2026-11-16
---

Deep Work Plan には4つの柱があります。仕様ファースト、リポジトリこそがハーネス、Loop engineering、計測された効率です。アドオンと統合機能はハーネスとループを拡張できますが、方法論はそれ単体でも機能します。

## Deep Work Plan のキット

キットは、この方法論を実際に実行するために必要なものすべてです。`DailybotHQ/deepworkplan-skill` からインストールします。

```bash
npx --yes skills add https://github.com/DailybotHQ/deepworkplan-skill/tree/v8.2.0 --skill deepworkplan -y
```

現在の 8.x パックは新しい計画を既定で v8 コントラクト（`plan-contract/v8`）で作成します。v7、v6、v5 の計画は記録された世代を維持し、移行は明示的な `refine` による移行でのみ行われます。

### スキルとそのサブスキル

Deep Work Plan スキルは、ルーターと九つのサブスキルです。

- **create** — 目標を構造化された計画へと分解する（`/dwp-create`)。
- **execute** — 計画をタスクごとに実行し、各ゲートを検証する（`/dwp-execute`)。
- **refine** — 完了済みの作業を保持しながら、タスクを追加、削除、並べ替える（`/dwp-refine`)。
- **resume** — 状態を再構築し、中断された計画を続行する（`/dwp-resume`)。
- **status** — 変更を加えずに進捗を報告する（`/dwp-status`)。
- **verify** — リポジトリと計画の適合性を客観的に確認する（`/dwp-verify`)。
- **onboard** — リポジトリを AI-first にする（`/deepworkplan-onboard`)。
- **author** — リポジトリ自身のスキル、エージェント、コマンドを作成または進化させる（`/skill-create`、`/agent-create`)。
- **upgrade** —— インストール済みスキルを新しいリリースへ安全に移行します（`/dwp-upgrade`）。

### コマンド

薄いスラッシュコマンドが、サブスキルとアドオンへ委譲します。

- `dwp-create`、`dwp-execute`、`dwp-refine`、`dwp-resume`、`dwp-status`、`dwp-verify`、`dwp-upgrade` — 計画・実行・検証のループ。
- `skill-create`、`agent-create` — author サブスキルへ委譲する。
- `lib-upgrade` — dependency-upgrade アドオンへ委譲する（そのアドオンが受け入れられたときにのみインストールされる)。

### アダプター

Claude Code、Cursor、OpenAI Codex、GitHub Copilot、Google Gemini、OpenCode、Windsurf、Cline、Antigravity、OpenClaw、Hermes、そしてクラウド／バックグラウンドエージェント（Claude Code リモートタスク、Codex クラウド、Jules クラス）のための、エージェントごとの薄い統合。OpenClaw と Hermes は、ハートビートまたはクロンスケジューリングで駆動される、無人実行プロファイルのもとで計画を実行する自律エージェントプラットフォームです。

### オンボーディングプリセット

onboard フローがドキュメント、スキル、検証コマンドを適応させるために用いる、スタックごとの推論ガイドです。テンプレートではありません。六つのプリセット。Django、Vue + Vite、Astro/Svelte、Node/TS service、Python package/CLI、そして汎用のフォールバック。

### アドオン（オプトイン）

onboard フローがリポジトリに重ねる各機能です。七つはオプションであり、AI-first の基本構成には決して含まれません。AI Diff Reviewer のローカルレビューは標準 2.3.0 以降、必須です。

- **Devcontainer** — 永続的な AI CLI 認証を備えた、再現可能で隔離された開発コンテナ。
- **Dailybot** — Dailybot を使うチームのための計画ライフサイクルの報告（kickoff、重要タスク、ブロック、完了）と、Dailybot エージェントスキル全体（3.25.7: チャット、チェックイン、フォーム、AI への質問、Plan、リポジトリごとの API キーなど）へのアクセス。
- **Dependency upgrade** — パッケージマネージャー非依存で、バッチ化され、検証され、取り消し可能な更新。
- **Design system** — インターフェイスに限定された `DESIGN.md`（`docs/DESIGN.md` に置かれ、`AGENTS.md` から参照される）で、リポジトリの実際のデザインソースから推論され、ビジュアル UI、スタイルづけされた CLI 出力、会話のメッセージングのプロファイルを備え、エージェントがオンブランドのインターフェイス出力を生成できるようにします。デザインシステムが検出されたときは提供が必須ですが、インストールは受け入れによってゲートされます：ビジュアルのプロファイルは検出されたとき強く推奨され、CLI と会話のプロファイルは検出されたとき推奨され、必ず尋ねられます。
- **AI Diff Reviewer** — 必須のローカルレビューです。オンボーディングが [AI Diff Reviewer](https://github.com/DailybotHQ/ai-diff-reviewer) v3 と `.review/extension.md` をインストールし、すべての Final Review のセキュリティパスがこれを実行します。オプションの Flow B は同じ extension を共有する CI PR マージゲートを追加し、明示的に提案され、要求なしにインストールされることは決してありません。
- **[Herdr](/ja/kit/herdr)** — 対話型委任です。計画は範囲の限られたタスクを別の Herdr ペインにいるコーディングエージェントに渡し、認可された返信を一つだけ記録します。
- **[DeepWorkPlan Vim](/ja/kit/vim)** — コーディングエージェントが変更した内容をレビューするターミナルエディターで、ファイルエクスプローラー、ファイル検索、左右に並んだ git 差分を備えます。
- **[Agentkit](/ja/kit/agentkit)** — あらゆるターミナル型コーディングエージェントに使える一つの `ak` コマンドと、範囲の限られた計画タスクのヘッドレス委任です。

### エコシステム

**方法論は単独で機能します。アドオンはそれを強化します。** 各アドオンは Deep Work Plan スキル内の薄いインテグレーターであり、独自のリポジトリ、リリース、インターフェースバージョンを持つ製品にタグで固定されています。どの製品も Deep Work Plan なしで動作し、必須のアドオンはありません。

- **Deep Work Plan スキル** — 計画の作成、実行、検証、再開、改善を行います。アドオンは不要です。
- **[herdr](/ja/kit/herdr)** — 任意のマシン上の Herdr ペインにいるピア：認可された返信を一つだけ受け取る対話型委任。固定バージョン：`herdr-peers@v2.6.0`。
- **[agentkit](/ja/kit/agentkit)** — あらゆるターミナル型コーディングエージェントに使える一つの ak コマンド：デフォルトで自律実行（オプトアウト可）、そして worktree 内でのヘッドレス委任。固定バージョン：`coding-agents-kit@v1.8.0`。
- **[devcontainer](/ja/kit/devcontainer)** — 一つのテンプレートから作る、リポジトリごとの開発コンテナ：エージェントは ak 経由、Herdr は双方向、SSH 鍵はオプトイン時のみ。固定バージョン：`devcontainer-kit@v1.6.0`。
- **[vim](/ja/kit/vim)** — エージェントが変更した内容をレビューするターミナルエディタ。エクスプローラー、ファイル検索、左右に並んだ差分を備えます。固定バージョン：`deepworkplan-vim@v2.0.1`。

アドオンのレジストリと記述子は Deep Work Plan v8 に含まれています： `v8.2.0`

### 事例

実例つきの、ビフォー・アフターのウォークスルー。

- [キットを見る](/kit)
- [クイックスタート](/quickstart)
- [事例を見る](/examples)
