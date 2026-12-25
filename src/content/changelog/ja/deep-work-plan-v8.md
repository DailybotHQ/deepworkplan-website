---
title: "DWP v8：spec-first と閉じたループ"
description: "Deep Work Plan v8 は spec-first、リポジトリ harness、Loop engineering、測定効率で計画完了を支えます。"
date: 2026-11-16
version: "v8 · Loop engineering"
kind: release
lang: ja
order: 0
featured: true
sourceLabel: "Skill リリース v8.0.0"
sourceUrl: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
sourceLinks:
  - label: "Skill リリース v8.0.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
  - label: "Skill リリース v8.0.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.1"
  - label: "Skill リリース v8.0.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.6"
  - label: "Skill リリース v8.1.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.0"
  - label: "Skill リリース v8.1.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.1"
  - label: "Skill リリース v8.1.2"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.2"
  - label: "Skill リリース v8.1.3"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.3"
  - label: "Skill リリース v8.1.4"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.4"
  - label: "Skill リリース v8.1.5"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.5"
  - label: "Skill リリース v8.1.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.6"
  - label: "Skill リリース v8.1.7"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.7"
  - label: "Skill リリース v8.1.8"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.8"
  - label: "Skill リリース v8.2.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.2.0"
  - label: "LOOP_ENGINEERING.md（v8 規範）"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/spec/LOOP_ENGINEERING.md"
  - label: "仕様リーダーの Loop engineering"
    url: "https://deepworkplan.com/spec/loop-engineering"
  - label: "plan-contract/v8 スキーマ"
    url: "https://deepworkplan.com/schema/plan-contract/v8.json"
  - label: "journal-event/v8 スキーマ"
    url: "https://deepworkplan.com/schema/journal-event/v8.json"
  - label: "plan-snapshot/v8 スキーマ"
    url: "https://deepworkplan.com/schema/plan-snapshot/v8.json"
  - label: "計画キューの書き込み元（shared/queue.py）"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/shared/queue.py"
  - label: "Skill リリース v7.11.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.11.0"
  - label: "Skill リリース v7.12.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.12.0"
  - label: "Skill リリース v7.12.2"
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

Deep Work Plan v8 は、spec-first 開発、エージェント harness としてのリポジトリ、Loop engineering、測定可能な効率という4つの考え方をまとめます。作業文は「Spec-first, loop-closed: リポジトリが harness となり、計画は完了まで自走する」です。

## 4つの柱

1. **Spec-first。** 計画と仕様を永続的な情報源とし、明確な受け入れ基準と検証ゲートを設けます。
2. **リポジトリが harness。** コンテキスト、ツール、制御ルール、再開可能な状態をコードと共に置き、異なるエージェントが同じリポジトリで作業できるようにします。
3. **Loop engineering。** 承認済み計画は、記録されたライフサイクルに沿って完了まで進められます。
4. **測定可能な効率。** フローごとの指示バイト数と公開された測定手順で効率を示し、トークン割合は推定しません。

## Loop engineering とは

計画にはリードと順序付き後継者を登録します。人が任意の Herdr daemon を `herdr-peers autopilot --loop` で起動します。通知は新しい権限を与えず、リードに続行を促します。リードが不在の場合、登録済み後継者に引き継ぎを求められます。計画イベントはパックの Dailybot 通知機能に送信でき、fleet ビューは有効なマシンのエージェントと計画を表示します。daemon は人が起動し、Herdr addon は任意です。

## 機能を担うリリース

パック v7.11.0 の強化と、v7.12.x の計画登録・通知リリースが計画側の機能を提供します。herdr-peers v1.3.x はループ、レポート、fleet ビューを追加し、v2.0.0 は protocol 2 の brain とキューコンシューマーを追加します。coding-agents-kit v1.3.0 は pick-v2 起動契約を提供し、v1.4.0 は検証済みアップデーターを追加します。herdr-peers v2.1.0 は v8 の構造化 blocker を読み取り、coding-agents-kit v1.5.0 は報告された値だけを扱うトークン計測を追加します。パック 8.0.0 の addon 記述子は herdr-peers v2.1.0、coding-agents-kit v1.5.0、devcontainer-kit v1.3.0 を固定します。タグ付きリリースは上にリンクしています。これらの任意 addon がなくてもパックを利用できます。

## v8 契約

リリース 8.0.0 は DWP 標準 8.0.0 を実装します。新しい計画は `plan-contract/v8` で作成します。v7、v6、v5 の計画は記録済み世代を保持し、明示的な `refine migrate` でのみ移行します。v8 計画でも `plan-manifest/v7` の系列を維持し、既存計画向けの `journal-event/v7` を引き続きサポートします。規範となる文書は `LOOP_ENGINEERING.md` で、公開済みスキーマが3つあります。

- **`autonomy` ブロック。** `plan-contract/v8` の任意かつ閉じたブロックで、計画のループ権限を記録します。`stall_budget`（1–10、既定値3）、`promptable` pane（既定値はリードのみ）、`notify` 先（既定値なし）、`brain`（既定値 `false`）、`queue`（`prompt-lead`、`launch`、`none`、既定値 `none`）を含みます。ブロックがない場合はすべて既定値となり、解決者は人です。
- **構造化 blocker。** blocker は `journal-event/v8` の `blocker` イベントで、ledger helper を介してのみ起票・解決します。タスク、理由、1行の `needs`、必須の C1〜C7 クラス、任意の resolver を含みます。C1、C2、C5、C6 では `resolver: lead` を拒否し、計画自身が `resolver: lead` と記録した blocker だけをリードに解決依頼します。`state.json` は `plan-snapshot/v8` となり、アクティブな blocker と派生した `blocked` 状態を含みます。`PROGRESS.md` は目標、現在のタスク、次のアクション、必要事項の4行ヘッダーで始まります。
- **計画キュー。** `.dwp/queue.json`（`dwp-queue-v1`）を書き込めるのはパックの `shared/queue.py` または人だけです。承認時に `create` が計画を追加し、Herdr daemon は読み取りのみです。キューは最大64計画を保持し、`parallel: true` の指定がなければリポジトリごとに一度に1計画を実行します。キューが破損してもライフサイクルは中断しません。

## リリース 8.1.0：ホストループ

リリース 8.1.0 は追加的な変更です。計画は、Claude Code の `/loop`、Codex の `/goal`、または `shared/loop.sh` 経由の任意のヘッドレス CLI（`claude -p`、`codex exec`、`gemini -p`、`cursor-agent -p`、`ak run`）で、1つのエージェント自身のループの中で完了まで実行できるようになりました。すべてのターンが次のアクションのステップ（`dwp-next-action/v1`）を実行します。このステップはちょうど1つのアクションを指し、`loop: continue` または `loop: stop` で終わります。停滞ルールは空回りする代わりに blocker を記録します。daemon は `dwp-plan-status/v1` を通じて計画を読み取り、`plan-contract/v8` には任意の `tasks[].routing`、`autonomy.appointment`、`autonomy.successor_kinds` が加わります。測定結果：2タスクの計画が `loop.sh` 経由で完了まで実行され、`claude -p` では 34 s、`codex exec` では 2 min 25 s でした。対話型の `/loop` と `/goal` のセッションは測定されていません。addon 記述子は herdr-peers v2.4.0、coding-agents-kit v1.6.0、devcontainer-kit v1.4.4、deepworkplan-vim v1.1.1、AI Diff Reviewer v3.4.0、Dailybot v3.25.1 を固定します。

## リリース 8.1.1：無人ループの修正

リリース 8.1.1 は、ループの各サーフェスに対する独立した監査に由来するパッチです。v8 計画は、ガードされた完了処理がまだ果たされていない間、完了と読まれることがなくなりました。`plan_status` と `next_action` は同じ完了チェックを共有します。停滞は進捗のフィンガープリントで測定されるようになりました。このフィンガープリントは `dwp-next-action/v1` の追加フィールド `progress` として公開されるため、拒否や失敗したゲートの実行が進捗のように見えることはなくなりました。Herdr の外では `loop.sh` の各実行にセッション識別情報が与えられ、次の実行がハンドオフを受け入れられるようになります。また、ループのアイドル予算は計画の `autonomy.stall_budget` が既定になります。ヘッドレス実行が完了まで検証されたのは `claude -p`、`codex exec`、`cursor-agent -p`、`ak run claude --pick`、Antigravity の `agy -p` です。テストアカウントがサインインできなかったため、Gemini CLI での実行は確認済みとはしていません。エージェントの作成時に、抽象的な階層をエージェントの `model:` として書き込むことはなくなり、verify はそうしているエージェントについて警告します。AI Diff Reviewer の記述子は v3.4.1 に移ります。リリース 8.1.2 は Dailybot の記述子のみを変更するもので、同じインターフェースと 18 の能力のまま v3.25.2 に移ります。リリース 8.1.3 では、次のアクションのステップが、完了の needs の中で、一度も評価されていない不変条件や、タスク開始前に評価された不変条件を名指しするようになりました。また、スケジューラーの準備チェックはタスクの順位付けを行うだけで、停止点は authorize と complete であることを明記しています。インターフェースの変更はありません。リリース 8.1.4 では、未完了の委任をそれぞれ、まだ果たされていない完了処理の独立した項目として数え、すべての addon 記述子をこのリリースウェーブの最終リリースに移します。対象は herdr-peers v2.4.2、coding-agents-kit v1.6.1、devcontainer-kit v1.5.0、deepworkplan-vim v1.1.2 です。8.1.5 では、addon 記述子をその後のパッチに移します。対象は coding-agents-kit v1.6.2、devcontainer-kit v1.5.1、deepworkplan-vim v1.1.4、Dailybot v3.25.6、AI Diff Reviewer v3.4.4 です。

## リリース 8.1.6：検証の抜け穴を解消

リリース 8.1.6 は検証の抜け穴を解消します。`ledger.py gate` は、タスクの `gate_intent` がその基準に対して宣言したチェックについてのみ、観測された証拠を記録します（シェルの単語単位で比較）。それ以外のコマンドは拒否され、何も記録されません。そうした実行をすでに含むジャーナルは適合性チェックで不合格になります。v8 の計画は、Final Review が未了のあいだ完了と報告されることはありません。next-action ステップの `done` は追加フィールド `final_review`（`owed` または `recorded`）を持ち、レビューが未了のあいだ、`loop.sh` は計画を完了と報告する代わりに Final Review のプロンプトでエージェントを一度実行し、終了コード 7 で終了します。この出力を `dwp-next-action/v1` スキーマの以前のコピーで検証する利用側は、そのコピーを更新する必要があります。v8 コントラクトの `materialize` には、依頼をそのまま記録した `analysis_results/HUMAN_NOTE.md` が必要になり、ガイド付きレビューは materialize の前に定義されます。移植性の主張はエージェントごとに証拠レベルを明示し、リリース自動化は `--force` を拒否する skills CLI 1.11.0 でインストールします。リリース 8.1.7 はアドオン記述子を coding-agents-kit v1.7.0、devcontainer-kit v1.5.2、Dailybot v3.25.7 に移します。リリース 8.1.8 が変更するのは記述子のピンだけです：herdr-peers v2.4.3、AI Diff Reviewer v3.4.5、coding-agents-kit v1.7.1、devcontainer-kit v1.5.3。

## リリース 8.2.0：画像とオーディオ、そして新しいエディタ

リリース 8.2.0 は、四つのアドオン製品の新しいリリースに対応します。コントラクトやスキーマの変更はありません。記述子は coding-agents-kit v1.8.0、herdr-peers v2.6.0、deepworkplan-vim v2.0.1、devcontainer-kit v1.6.0 に固定されています。

- **計画の中の画像とオーディオ。** 作成するファイルを指定したタスクは、`ak image` や `ak audio` を使って Codex アカウントに生成させるか、Herdr を通じてピアエージェントに依頼できます。これには、計画の `agent_delegation` 付与と、ChatGPT でサインインした Codex アカウントが必要です。オーディオには Sound プラグインも必要です。キットが検査するのはファイルが完全であることであり、見た目や音が適切かどうかではありません。
- **追加のターン。** タスクがまだ完了していない間は、リードは `ak run --resume` を使って、同じ worktree でヘッドレスの委任先に修正を送れます。
- **DeepWorkPlan Vim 2** は、エージェントが変更した内容をレビューするための新しいエディタで、MIT ライセンスで提供され、プラグインはありません。計画ブラウザ、レーンビュー、Markdown プレビューがないため、エージェントがインストール済みのバージョン 1 をアップグレードするのは、明示的な同意を得た後だけです。
- **Windows。** herdr-peers のヘルパーとその autopilot は、Windows でネイティブに動作します。
- **より明確な警告。** インストール済みの `vim` または `devcontainer` 製品のインターフェースに pack が対応していない場合、その警告が表示されるようになりました。以前は何も表示されませんでした。

v7 の最終リリースは **7.12.2** です。

インストール済みスキルのリリースは **8.2.0** です。
