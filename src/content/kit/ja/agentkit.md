---
title: Agentkit
description: "全ターミナルエージェントを一つのコマンドで。プロファイルごとのアカウント、余裕最大を選ぶ ak pick、オプトアウト可能な自律とヘッドレス実行。"
kind: addon
lang: ja
order: 8
---

# Agentkit アドオン

ターミナルで動くコーディングエージェントは、それぞれが独自のフラグでセッションを継続し、独自の方法で二つめのアカウントを分離し、独自のヘッドレスモードと、権限プロンプトを飛ばすための独自のスイッチを持っています。**[coding-agents-kit](https://github.com/DailybotHQ/coding-agents-kit)** は、それらすべての上に一つのコマンド体系を被せます：`ak <kind> [@profile]`。

このアドオンは、このキットを **DWP v8**（パック `v8.2.0`）に**ヘッドレス**な委任トランスポートとして統合します。任意のアドオンであり、これがなければ、すべてのタスクはこれまでとまったく同じく現在のセッションで実行されます。キット自体は MIT のプロダクトで、Deep Work Plan がなくても動作します。

Deep Work Plan には4つの柱があります。仕様ファースト、リポジトリこそがハーネス、Loop engineering、計測された効率です。アドオンと統合機能はハーネスとループを拡張できますが、方法論はそれ単体でも機能します。

## キットが提供するもの

- **すべての CLI に共通の文法。** `ak claude`、`ak codex`、`ak cursor`、`ak opencode`、`ak pi`、`ak cline`、`ak grok`、`ak antigravity`、さらにプロバイダーごとのルート（Z.AI GLM、Azure OpenAI、xAI、Gemini API）が、同じセッションフラグを使います。`-c` で継続し、`-r <id>` で再開します。
- **プロファイル。** `ak claude @work` は二つめのアカウントを専用のホームで実行し、一つめのアカウントから分離します。
- **ヘッドレス実行。** `ak run <kind> -- "<prompt>"` は一つのプロンプトを非対話で実行し、文書化された終了コードを返します。任意で一つの JSON オブジェクトとして返すこともできます。
- **画像とオーディオ。** `ak image`、`ak audio`、`ak media` を使うと、どのエージェントやスクリプトからでも、Codex アカウントを通じてメディアファイルを取得できます（[仕組み](#画像とオーディオ)）。
- **ドクター。** `ak doctor --json` は、インストール済みの CLI、プロファイル、そして設定済みのキーの名前を報告します。値を報告することはありません。
- **検証済みのインストール。** `ak install <cli>` は、不足している CLI をベンダーの公式チャネルから固定バージョンでインストールし、固定された sha256 または npm レジストリの完全性情報と照合します。
- **なじみのある名前。** 二つのエイリアスプリセットがあり、有効にするまではオフです：`classic`（`claudex`、`codexx`、`cursorx`、`opencodex`、`pix`、`clinex`、`grokx`）と `providers`（`claude-glm`、`codex-azure`、`codex-xai`、`pi-glm`、…）。いずれも一つの `ak <kind>` に対応します。

## アカウント、クォータ、アカウントの選び方

`v1.0.1` 以降、すべてのプロファイル（`@default` を含む）はプロファイルルート直下の個別ディレクトリにある独立したアカウントとなり、状態の漏洩や認証情報の衝突を防ぎます。 `ak profiles` はそれらをログイン状態とキーの名前とともに一覧表示し、`ak profiles --json` はツール向けに同じ一覧を返します（スキーマ `profiles-v1`）。`v0.5.1` 以降は、Claude Code のトークンが実際にどこにあるか（`file`、`keychain`（macOS）、`none`、`unknown`）を、シークレットを読まずに存在の有無だけで報告します。また、コンテナ内でも Linux ホスト上でも、Linux 上の Cursor ログインを認識します。`v0.5.2` 以降は、`AGENTKIT_DEFAULT_PROFILE_<CLI>` で引数なしの `ak <cli>` が使うアカウントを指定できます（位置引数の `@profile` が引き続き優先されます）。開発コンテナはこの仕組みで、共有するホストアカウントを選びます。`v0.5.3` 以降、別のマシンと共有している Codex home に、このマシン上にないバックグラウンドデーモンが記録されている場合、`ak codex` は `--no-daemon` を付けます。

`ak usage`（`ak status` でも可）は、キットが把握しているすべての CLI のすべてのアカウントを、CLI ごとにアカウントとプロファイル単位で 1 行ずつ一覧表示します。Claude Code のサブスクリプション（5 時間、週次、モデル別のウィンドウ）、ChatGPT での Codex ログイン、Z.AI コーディングプランのキー、そして `v0.7.0` 以降は Linux とコンテナ内での Antigravity の Google ログイン（agy 自身の `/usage` パネルにある 5 時間と週次のウィンドウ）のクォータをライブで取得します。クォータを読み取れないアカウントにも行があり、接続方法と理由を添えて `n/d`（Cursor、Grok、xAI、Azure OpenAI、Gemini API キー、または macOS のキーチェーンに保存された Antigravity ログイン）と表示するか、ログインするためのコマンドを添えて `no login` と表示します。そのため、この表で各 CLI のどのアカウントが接続済みかもわかります。読み取り専用で、ログインを更新することも、トークンを表示することも、プロファイル内に書き込むこともありません。`--json` はツール向けに同じ一覧を返します（スキーマ `usage-v1`）。使用量のエンドポイントはベンダー内部の非公式なものです。

`ak pick <kind>` は同じ行を読み、余裕の最も大きいアカウントを示します。`--count N` は余裕の大きい順に最大 N 個のアカウントを返し、`--exclude @<profile>` は使用中のアカウントを除外し、`--model` は一つのモデルの週次ウィンドウで数え、`--need 5h:40` はそれだけの余裕がなければ選択を拒みます。`--json` はスキーマ `pick-v1` を返します。

```bash
ak usage                   # すべてのアカウントとプロファイルのクォータ
ak pick claude --count 3   # 余裕が最も大きい Claude アカウント 3 つ
ak claude @work --trust-cwd  # 2 つ目のアカウント、フォルダは事前に信頼
ak profiles --json         # ツール向けの profiles-v1
ak setup verify            # 順序付きのチェック（それぞれに修復コマンド付き）
```

`--trust-cwd`（または `AGENTKIT_TRUST_CWD=1`）は、エージェントが起動するフォルダを事前に信頼するため、Claude Code と Codex はフォルダ信頼の画面なしで開きます。`ak setup probe | verify | docker` は `agentkit-setup` スキルが使う読み取り専用のヘルパーで、マシンを調べ、インストールを検証し、タグで固定され検証済みのコンテナレシピを生成します。

## 複数のエージェント、複数のアカウント

`agentkit-orchestrate` スキル（`ak --skill orchestrate`）は、作業を複数のエージェント、アカウント、ベンダーに分散させる方法をエージェントに教えます。キット 1.6.0 以降は、手動のループの代わりに 2 つのコマンドを使います。`ak run <kind> --pick --failover N` は、`ak pick` が示すアカウントでヘッドレスの委任先を 1 つ実行し、その試行がまったく起動しなかったか、新しい使用量の読み取り値でそのアカウントの残りが尽きたことが示された場合にだけ、別のアカウント（`--fallback` があれば別の kind）へ移ります。`ak fanout run --tasks FILE` は、N 個のタスクを N 本のレーンとして、それぞれ専用の git worktree の新しいブランチで実行し、`fanout-v1` の結果を 1 つ出力します。リポジトリ自身のゲートは引き続きすべての結果を検査します。`ak fanout` はマージもプッシュもリベースもせず、`ak fanout clean` は指示がない限りコミットしていない作業とマージされていないコミットを保持します。キットは観測し、計算し、実行しますが、スケジューリングはしません。判断するのはリード（あなた、またはあなたが依頼したエージェント）であり、使うのは自分のアカウントだけで、各ベンダーの規約の範囲内に留めます。

長時間の対話的なレーンでは、各レーンが [Herdr](/kit/herdr) のペインで自分のアカウントを使って動きます。方法論の章[多数のエージェントを動かす](/methodology/06-orchestration)は、モデル全体を説明しています。リードとそのレーン、余裕で選ぶアカウント、herdr-peers による調整、そしてリポジトリごとに一つのブランチと一つのリリースです。[スウォームの自律性](/ja/methodology/07-swarm-autonomy)は、キャパシティの確認、ハンドオフ、リードの継承を加えます。

## キャパシティとリース

`v0.6.0` 以降、エージェントは自分のアカウントにどれだけ余裕があるかを、すべてのタスクの境目で低コストに尋ねられます。これが、アカウントが尽きる前にスウォームが作業を引き渡すための合図です（[スウォームの自律性](/ja/methodology/07-swarm-autonomy)）。

- **`ak capacity --self --json`**（スキーマ `capacity-v1`）は、実行中のアカウントの `headroom_pct`、その `binding_window`、`resets_at`、そして `verdict` を返します。`verdict` は `ok`、`low`（25 % 以下）、`critical`（10 % 以下、またはレート制限中）、`unknown`（クォータの情報源がない：Cursor、Grok、または macOS 上の Antigravity）のいずれかです。`ak pick` と同じ計算を使うため両者が食い違うことはなく、300 秒保持される使用量キャッシュ（`--max-age`）を読むため、タスクの境目ごとの確認も低コストに保たれます。`--self` は `ak` が起動したアカウントを解決します。`ak` による起動の外では終了コード 3 で終了し、推測することは決してありません。`ak usage` は引き続きライブで読み取り、キャッシュを更新します。
- **しきい値と訓練。** `AGENTKIT_CAPACITY_LOW` と `AGENTKIT_CAPACITY_CRITICAL`（または `--low` と `--critical`）でしきい値を動かせます。`AGENTKIT_CAPACITY_CAP=@<profile>=<pct>` は読み取り値を下げることしかできません。訓練でアカウントを余裕のないように見せる方法であり、アカウントをより余裕があるように見せることは決してできません。
- **`ak lease <kind> @<profile> --owner <addr>`** は一つのレーンのためにアカウントを確保します。後継がハンドオフを受け入れたら `ak lease release …` で解放し、`ak lease ls` でリースを一覧表示します（スキーマ `leases-v1`）。Codex のプロファイルが受け付けるリースは一つだけで（認証ファイルごとに書き手は一人）、リースを解放できるのはその所有者だけです。リースは期限切れになり、数値、プロファイル名、ペインのアドレスを記録した助言的な記録にすぎず、認証情報では決してありません。
- **`ak pick <kind> --owner <lead>`** は、所有者自身のものも含め、有効なリースをすべて数えます。候補を `headroom / (1 + leases)` で順位付けし、リース中の Codex アカウントは保有者自身にも決して提示しません。`--reuse @<profile>` は所有者自身のリースの一つを引き継がせます。たとえばレーンの後継に渡す場合です。`--owner` がなければ順位付けは変わりません。

```bash
ak capacity --self --json                        # このエージェント自身の余裕と判定
ak lease claude @work --owner local:w2:p1        # レーンのためにアカウントを確保する
ak pick codex --owner local:w1:p1 --count 2      # 他者にリースされたアカウントを飛ばす
```

作業が移るのは、計画のために宣言したアカウントの間だけであり、各ベンダーの規約の範囲内です。どのエージェントもアカウントを作成せず、ログインを更新せず、Codex のリセットを使いません。Deep Work Plan のパックは自身のヘルパーを通じて判定を読み、それを継続、準備、ハンドオフのいずれかに変えます。キットがない場合や古いキットの場合、キャパシティは unknown として報告され、ok として報告されることは決してありません。

## 画像とオーディオ

キット 1.8.0 以降、どのエージェントやスクリプトからでも、Codex アカウントに画像とオーディオを依頼できます。Codex は自身のログインで生成し、`ak` はファイルを検査して、指定された場所に配置し、そのパスを出力します。現時点で生成できるエージェントは Codex だけです。

```bash
ak image -o hero.png --aspect 16:9 -- "A lighthouse at dusk, flat illustration, no text"
ak audio -o ding.mp3 --type sfx --seconds 2 -- "One soft bell, close and dry"
ak media -o cover.png -o theme.mp3 -- "A cover and a short theme for a podcast about the sea"
ak media check --json   # 生成できるアカウントと、足りないもの
```

**必要なもの**

- 画像：ChatGPT でログインした Codex アカウント。
- オーディオ：上記に加えて Sound プラグイン（`audiogen`）。プロファイルごとに一度だけインストールします。`ak codex @work` を開き、`/plugins` と入力して Sound を選びます。`ak` がプラグインのインストールやサインインを代行することは決してありません。
- `ffmpeg`：PNG と WAV 以外のすべての形式で必要です。

**動作について**

- `ak` は、ファイルが完全であり、その名前が示す形式であることを証明します。見た目や音の良し悪しは判断しないため、結果は自分で確認してください。
- `--overwrite` がない限り、既存のファイルが置き換えられることは決してありません。`--skip-existing` は有効なファイルを残し、足りないものだけを生成します。
- 生成は毎回そのアカウント自身の上限に算入されるため、自動で再試行されるものはありません。
- 生成を行うエージェントが書き込めるのは、権限の方針にかかわらず、専用の非公開ジョブフォルダの中だけです。
- 一つのリクエストで扱えるのは、画像 8 枚、参照ファイル 8 個（`--ref`）、オーディオ 180 秒までです。`ak media batch FILE` は最大 32 個のジョブを、同時に最大 4 個まで実行します。
- `--new-voice` は、エージェントがアカウントに声を一つ作成して保存することを許可します。これがない場合、新しい声が必要なリクエストは `blocked` として停止します。

別のペインですでに開いている Codex エージェントに依頼する場合は、`ak media brief` が依頼文を書き、`ak media verify` が返されたファイルを検査します。すべてのオプションは、キットの[メディアガイド](https://github.com/DailybotHQ/coding-agents-kit/blob/v1.8.0/docs/media.md)にあります。

## インストール

```bash
git clone --branch v1.8.0 https://github.com/DailybotHQ/coding-agents-kit && ./coding-agents-kit/install.sh
ak doctor
```

要件：macOS または Linux 上の `bash`、および `python3` 3.9 以降。それ以外は不要です。Windows では `install.ps1` を使います。`v1.8.0` に固定してください。`v0.2.0` と `v0.2.1` はサポート対象外です。リリースは、その `SHA256SUMS` アセットで検証してください。

| 項目 | 値 |
|---|---|
| プロダクト | `DailybotHQ/coding-agents-kit`、タグ `v1.8.0`、インターフェース 1 |
| レジストリキー | `.dwp/config.json` 内の `agentkit` |
| トランスポート | ヘッドレス：委任先ごとに専用の git worktree で `ak run` を一回 |
| 提供するもの | `subagents`、`cancel_children`、`model_routing` |
| 必要なもの | 計画コントラクトの `agent_delegation` 付与 |

**`v1.0.0` 以降は安定版です。** キットの公開インターフェースはセマンティックバージョニングに従い、互換性のない変更は新しいメジャーバージョンでのみ行われます。対象は、コマンドサーフェス（`providers.toml` 内のすべての種別に対する `ak <kind> [@profile]`、およびすべての動詞とそのドキュメント化されたフラグ）、権限の方針、インターフェース 1（`ak doctor --json`、`ak env`、`ak run` の文法とエンベロープ）、JSON スキーマ（`doctor-v1`、`usage-v1`、`pick-v1`、`capacity-v1`、`leases-v1`、`profiles-v1`、`setup-probe-v1`、`setup-verify-v1`）、そしてインストールされるレイアウトと env ファイルの変数名です。`v1.0.0` は `v0.7.1` からコマンド、フラグ、キー、スキーマを一切変えていません。

リリース 1.2.0 は **`ak last`** を追加します。対話式の起動は作業ディレクトリごとに kind とプロファイルを記録し、`ak last` で任意のターミナルから `-c` 付きで再起動（そこで最新のセッションを続行）、`ak last -r` でそのアカウントの CLI ピッカーを開き、`ak last ls` で記録を一覧します。Herdr ペイン内での起動は、Herdr の再起動やマシンの再起動後も復活します。ペインは同じアカウントで `ak --resume` 経由で戻り、キーは env ファイルから、権限ポストゥアもそのままです（`AGENTKIT_HERDR_RESUME=0` で無効化）。

キット v1.3.0（インターフェース 1 は不変）は **pick-v2** を追加します。`ak pick --kinds codex,claude` が kind を横断してランク付けし、`--model-for KIND=NAME` が kind ごとにモデルを上書きし、`--json` は起動契約を返します。`launch.argv` と `launch.permissions`（`auto` または `ask`）、そして `qualifies: false` 形式です。`--model` は各 CLI 固有のフラグ（codex は `-m`）にマップされるヘッドフラグになり、`--model` を通していたスクリプトは動作が変わります。

キット v1.4.0（インターフェース 1 は不変）は **`ak update`** を追加します。人間が呼び出すことだけを意図した機能で、`ak install` の検証とともに CLI をベンダーの最新リリースへ更新します。発見、検証、インストール、そしてこのキットの `providers.toml` をアトミックに再固定（`.bak` を保持）。`--take-over` はベンダー管理のシンボリックリンクを置き換えるために必須で、ダウングレードは名指しでない限り拒否され、PATH が新しいリリースを解決したときだけ更新は成立します。

## coding-agents-kit 1.5.0 から（インターフェース 1）

このリリースでは `ak run --json` に `tokens` フィールドが加わり、CLI が報告した件数（`input`、`output`、`cache_read`、`cache_write`、`total`）だけを含みます。報告されない値は `null` のままで、kit が推定することはありません。`ak usage --json` には `runs`、`tokens`、`coverage` を含む `advisory` ブロックが加わります。これは参考情報であり、ベンダーのクォータ枠、キャパシティ判定、`ak pick` の選択適格性を変えません。

`--ask` または `AGENTKIT_PERMISSIONS=ask` が有効な場合、`ak` は各 CLI 固有の明示的な ask モードを強制するようになりました。ask フラグを持たない CLI の動作は変わりません。このオプトアウトが有効な場合、pick-v2 の `launch.argv` の末尾に `--ask` が付きます。herdr-peers (v2.0.2) 以降はこの末尾の引数を受け付けますが、v2.0.1 は拒否します。

## coding-agents-kit 1.5.1 から（インターフェース 1）

パッチリリースで、`ak doctor --json` の形式は変わりません。`ak install` と `ak update` は npm の CLI を `--include=optional` 付きでインストールするようになり、Codex はプラットフォームごとのネイティブバイナリを保持します。インストールした CLI は起動できなければなりません（`--version` が 0 で終了すること。キーの変数なしで確認します）。起動できない場合、`ak` は一度だけ再インストールし、それでも起動しなければ CLI 自身のエラーを添えてインストール失敗として報告します。`ak doctor` は、見つかるのに起動しない CLI を問題として示し、修復方法を示します。

## coding-agents-kit 1.6.0 から（インターフェース 1）

すべての変更は追加的なものであり、新しいフラグを使わなければ、`ak run` のエンベロープ、各 CLI が受け取る argv、終了コードは変わりません。

- **`ak run --pick`** は自分でアカウントを選び、`--failover N`（0–3）、`--fallback KIND,…`、試行ごとのリースのための `--owner ADDR`、`--exclude @profile` を備えます。`--cwd` が git worktree であり、それが元のまま残されている場合にだけ、次へ移ります。単純な失敗やタイムアウトが再試行されることは決してありません。
- **`ak fanout run|ls|clean`** は、N 個のタスクを N 本の並列レーンとして、それぞれ専用の worktree で実行し、`fanout-v1` の結果を 1 つ出力します。
- **`ak ps [--all] [--json]`** は、実行中の対話式セッションと、それぞれが使うアカウントを一覧表示します（`sessions-v1`）。ベンダーに問い合わせることはありません。herdr-peers 2.4.0 はこれを読み取り、フリートマップにアカウントと使用量を表示します。
- **宣言されたアカウントプール**：`--only @a,@b` または `AGENTKIT_POOL` は、フェイルオーバーを含むすべての選択を、それらのプロファイルの中に留めます。
- **モデルポリシー**：`~/.config/agentkit/models.toml` のモデルポリシーは、kind または CLI ごとのデフォルトモデル、タスククラスごとのモデル（`--class reasoning|execution`）、拒否リスト、バージョンの下限を設定します。終了コード 2 で拒否し、決して別のモデルに置き換えません。このファイルがなければ何も変わりません。
- `ak usage` は、今は読み取れないアカウントについて、最後に既知の読み取り値を薄い表示と日付付きで示し続け、それをアカウントの選択に使うことは決してありません。
- 新しいスキーマ `sessions-v1`、`fanout-v1`、`run-envelope-v1`。`usage-v1` の任意キー `last_known` と `pick-v2` の `class`。

キット v1.6.2 は、ランタイムに変更のないメンテナンスリリースです。

## coding-agents-kit 1.7.0 から（インターフェース 1）

マイナーリリースです。インターフェース 1 は変わりません。

- **Qwen Code**（`ak qwen`）：`QWEN_HOME` によるプロファイル、自律フラグとしての `--yolo`、オプトアウト時の `--approval-mode default`、npm の integrity に固定された `ak install qwen`。
- **ローカルモデル**：`claude-local`、`codex-local`、`opencode-local`、`pi-local`、`qwen-local` は、各 CLI を LM Studio（既定のアドレス）、Ollama、llama.cpp、vLLM が提供するモデルにつなぎます。`LOCAL_LLM_MODEL` がモデルを指定し（推測はしません）、`LOCAL_LLM_HOST` でサーバーを変更できます。
- **種別エイリアス**（`AGENTKIT_KIND_ALIASES`）：任意の種別に付ける独自の名前で、すべてのコマンドが受け付けます。エイリアスが種別や CLI を覆い隠すことはありません。
- **Omarchy**：`@default` は Omarchy が Claude、Codex、Grok 向けに選んだサブスクリプションアカウントに従い、`ak doctor` は Omarchy のセクションを表示します。`AGENTKIT_OMARCHY=0` で無効になります。`ak update` は、ディストリビューションのパッケージが所有する CLI について、システム側に隠れてしまうコピーをインストールせずにスキップします。

キット v1.7.1 はパッチです。ローカルモデルの種別は既定で最大 8192 出力トークンを要求し（`LOCAL_LLM_MAX_TOKENS`、従来は 4096）、キットに同梱されるスキルはパック 8.1.7、herdr-peers 2.4.3、AI Diff Reviewer 3.4.5 に移ります。インターフェース 1 は変わりません。

## coding-agents-kit 1.8.0 から（インターフェース 1）

マイナーリリースです。キーとフラグの追加だけなので、インターフェース 1 は変わりません。

- **メディアコマンド**：[画像とオーディオ](#画像とオーディオ)で説明している `ak image`、`ak audio`、`ak media` と、`agentkit-media` スキル（`ak --skill media`）。
- **`ak run --resume ID`** は、ヘッドレスセッションにもう一度ターンを与えます。対象は Claude、Codex、Cursor、OpenCode、Pi、Grok、Antigravity、Qwen Code です。実行結果のエンベロープには、再開に使う `session_id` が含まれるようになりました。
- **実行方法の追加**：`--with <options> -- "<prompt>"` は CLI 自身のオプションを渡し、`--image FILE` は画像を添付し（Codex）、`--prompt-file FILE` はプロンプトをファイルから読み込みます。`ak <kind> --headless` は `ak run <kind>` の別の書き方です。
- **モデル**：`--model`、`--class`、モデルポリシーは、Cursor、Grok、Antigravity にも対応するようになりました。

## デフォルトは自律実行、オプトアウトが常に優先

`v0.2.0` 以降、`ak <kind>` はすべてのエージェントを**自律モード**で起動します。CLI 自身の自律フラグを追加し、そのフラグはキットの `providers.toml` にのみ保持されます。自律モードは、開発コンテナのような使い捨ての環境やサンドボックス化された環境を想定しています。

**オプトアウトが常に優先されます**：一つのコマンドに `--ask` を付けるか、環境またはキットの env ファイルに `AGENTKIT_PERMISSIONS=ask` を設定すると、同じコマンドに `--auto` があってもフラグは抑止されます。オプトアウトしたセッションは、自らが起動するエージェントにもオプトアウトを引き継ぎます。ホスト上では、オプトアウトを設定してください。

このアドオンは自律フラグを一切記述せず、`--auto` を渡すこともありません。計画がオプトアウトを記録している場合は `--ask` を渡します。ホスト上で `agent_delegation` を付与する計画は、それぞれの worktree に閉じ込められた自律的な委任先を受け入れることになりますが、worktree はサンドボックスではありません。

## 計画に追加されるもの

コントラクトが `agent_delegation` を付与している v7 または v8 の計画では、`execute` が `parallel_safe` なタスクを別の CLI に渡せます。専用の git worktree を作成し、そこでタイムアウト付きで `ak run` を実行し、結果を計画の `analysis_results/delegations/` に収集します。結果は、計画自身のゲートランナーが観測するまで `asserted` な証拠です。委任先をキャンセルすると、そのプロセスツリー全体が停止します。

## Agentkit か Herdr か

| 状況 | 使うもの |
|---|---|
| 出力が宣言された、範囲の限定された `parallel_safe` なタスク | Agentkit（ヘッドレス） |
| タスクに対話が必要、長時間実行される、または別のマシン上にある | [Herdr](/kit/herdr)（ペイン内のピア） |

二つは組み合わせられます。herdr-peers は、`ak env <kind> @profile` が出力する環境を使って、ペイン内にピアを起動できます。多数のレーンを同時に動かす場合は、[多数のエージェントを動かす](/methodology/06-orchestration)を参照してください。

herdr-peers 2.0.0 の任意機能である autopilot brain はこのインターフェースを使います。`ak pick --kinds ... --json` が pick-v2 の起動契約を返し、Herdr はそれを検証して `launch.permissions: ask` を必須とし、返された `launch.argv` を実行します。brain が autonomy や bypass のフラグを有効にすることはありません。`ak update` は引き続き人が実行し、brain は CLI を更新しません。

## 補足

任意であり、必須となることはありません。API キーの値が出力されたり、ログに記録されたり、設定ファイルに書き込まれたりすることはありません。文書化された例外は Cline で、コマンドライン上でキーを受け取ります。OpenCode、Pi、Cline、Grok の結果抽出はベンダーのドキュメントに基づいて構築されており、実際のアカウントに対してはまだ検証されていません。認識できない出力は生のテキストにフォールバックします。
