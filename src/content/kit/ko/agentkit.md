---
title: Agentkit
description: "모든 터미널 코딩 에이전트를 하나의 명령으로. 프로필마다 계정, 여유가 가장 많은 계정을 고르는 ak pick, 옵트아웃 가능한 자율, 헤드리스 실행."
kind: addon
lang: ko
order: 8
---

# Agentkit 애드온

터미널 코딩 에이전트는 저마다 세션을 이어 가는 고유한 플래그, 두 번째 계정을 분리하는 고유한 방식, 고유한 헤드리스 모드, 그리고 권한 프롬프트를 건너뛰는 고유한 스위치를 갖고 있습니다. [**coding-agents-kit**](https://github.com/DailybotHQ/coding-agents-kit)는 그 모두 위에 하나의 명령 체계를 얹습니다: `ak <kind> [@profile]`.

이 애드온은 이 키트를 **DWP v8**(팩 `v8.2.0`)에 **헤드리스** 위임 전송 방식으로 통합합니다. 선택형이며, 이것이 없으면 모든 작업은 이전과 똑같이 현재 세션에서 실행됩니다. 키트 자체는 Deep Work Plan 없이도 동작하는 MIT 제품입니다.

Deep Work Plan의 네 가지 기둥은 스펙 우선, 리포지토리가 곧 하니스, Loop engineering, 측정된 효율입니다. 애드온과 통합 기능은 하니스와 루프를 확장할 수 있지만, 방법론은 단독으로도 작동합니다.

## 키트가 제공하는 것

- **모든 CLI에 하나의 문법.** `ak claude`, `ak codex`, `ak cursor`, `ak opencode`, `ak pi`, `ak cline`, `ak grok`, `ak antigravity`, 그리고 제공자 경로(Z.AI GLM, Azure OpenAI, xAI, Gemini API)가 같은 세션 플래그를 사용합니다. `-c`는 이어 가고, `-r <id>`는 재개합니다.
- **프로필.** `ak claude @work`는 두 번째 계정을 자체 홈에서 실행해 첫 번째 계정과 분리합니다.
- **헤드리스 실행.** `ak run <kind> -- "<prompt>"`는 하나의 프롬프트를 비대화형으로 실행하고 문서화된 종료 코드를 반환하며, 선택적으로 하나의 JSON 객체로 반환할 수 있습니다.
- **이미지와 오디오.** `ak image`, `ak audio`, `ak media`를 사용하면 어떤 에이전트나 스크립트든 Codex 계정을 통해 미디어 파일을 얻을 수 있습니다([작동 방식](#이미지와-오디오)).
- **진단 도구.** `ak doctor --json`은 설치된 CLI, 프로필, 그리고 설정된 키의 이름을 보고합니다. 그 값은 결코 보고하지 않습니다.
- **검증된 설치.** `ak install <cli>`는 누락된 CLI를 벤더의 공식 채널에서 고정된 버전으로 설치하며, 고정된 sha256 또는 npm 레지스트리의 무결성 정보와 대조해 확인합니다.
- **익숙한 이름.** 켜기 전까지는 꺼져 있는 두 가지 별칭 프리셋: `classic`(`claudex`, `codexx`, `cursorx`, `opencodex`, `pix`, `clinex`, `grokx`)과 `providers`(`claude-glm`, `codex-azure`, `codex-xai`, `pi-glm`, …). 각각은 하나의 `ak <kind>`입니다.

## 계정, 할당량, 계정 선택

`v1.0.1`부터 `@default`를 포함한 모든 프로필은 프로필 루트 아래의 독립된 디렉터리에 있는 별도의 계정으로 처리되어 상태 누출과 자격 증명 충돌을 방지합니다. `ak profiles`는 이들을 로그인 상태 및 키 이름과 함께 나열하고, `ak profiles --json`은 도구에 같은 목록을 제공합니다(스키마 `profiles-v1`). `v0.5.1`부터는 Claude Code 토큰이 실제로 어디에 있는지 — `file`, `keychain`(macOS), `none`, `unknown` — 를 비밀 값을 읽지 않고 존재 여부만으로 보고하며, 컨테이너 안이든 Linux 호스트든 Linux의 Cursor 로그인도 인식합니다. `v0.5.2`부터는 `AGENTKIT_DEFAULT_PROFILE_<CLI>`가 인자 없는 `ak <cli>`가 사용할 계정을 지정하며(위치 인자 `@profile`이 여전히 우선합니다), 개발 컨테이너는 이 방식으로 공유하는 호스트 계정을 고릅니다. `v0.5.3`부터는 다른 머신과 공유하는 Codex home에 이 머신에 없는 백그라운드 데몬이 기록되어 있으면 `ak codex`가 `--no-daemon`을 추가합니다.

`ak usage`(`ak status`로도 실행 가능)는 키트가 아는 모든 CLI의 모든 계정을 해당 CLI 아래에 계정과 프로필마다 한 줄씩 보여 줍니다. Claude Code 구독(5시간, 주간, 모델별 창), ChatGPT로 로그인한 Codex, Z.AI 코딩 플랜 키, 그리고 `v0.7.0`부터는 Linux와 컨테이너에서 Google로 로그인한 Antigravity(agy 자체 `/usage` 패널의 5시간 및 주간 창)의 할당량을 실시간으로 조회합니다. 할당량을 읽을 수 없는 계정도 자체 행을 가지며, 연결 방식과 이유와 함께 `n/d`로 표시되거나(Cursor, Grok, xAI, Azure OpenAI, Gemini API 키, 또는 macOS 키체인에 보관된 Antigravity 로그인) 로그인에 쓸 명령과 함께 `no login`으로 표시되므로, 이 표로 각 CLI의 어떤 계정이 연결되어 있는지도 알 수 있습니다.읽기 전용이므로 로그인을 갱신하지 않고, 토큰을 출력하지 않으며, 프로필 안에 아무것도 쓰지 않습니다. `--json`은 도구에 같은 목록을 제공합니다(스키마 `usage-v1`). 사용량 엔드포인트는 공급업체 내부용이며 비공식입니다.

`ak pick <kind>`는 같은 행을 읽고 여유가 가장 많은 계정을 알려 줍니다. `--count N`은 좋은 순서로 최대 N개의 계정을 반환하고, `--exclude @<profile>`은 바쁜 계정을 제외하며, `--model`은 한 모델의 주간 창으로 계산하고, `--need 5h:40`은 그만큼의 여유가 없으면 선택을 거부합니다. `--json`은 스키마 `pick-v1`을 제공합니다.

```bash
ak usage                   # 모든 계정과 프로필의 할당량
ak pick claude --count 3   # 여유가 가장 많은 Claude 계정 세 개
ak claude @work --trust-cwd  # 두 번째 계정, 폴더 미리 신뢰
ak profiles --json         # 도구용 profiles-v1
ak setup verify            # 순서대로 진행되는 점검, 각각 복구 명령 포함
```

`--trust-cwd`(또는 `AGENTKIT_TRUST_CWD=1`)는 에이전트가 시작하는 폴더를 미리 신뢰하므로, Claude Code와 Codex가 폴더 신뢰 화면 없이 열립니다. `ak setup probe | verify | docker`는 `agentkit-setup` 스킬이 사용하는 읽기 전용 도우미로, 머신을 점검하고 설치를 검증하며 태그로 고정되고 검증된 컨테이너 레시피를 만들어 줍니다.

## 여러 에이전트, 여러 계정

`agentkit-orchestrate` 스킬(`ak --skill orchestrate`)은 에이전트에게 작업을 여러 에이전트, 계정, 벤더에 나누는 방법을 가르칩니다. 키트 1.6.0부터는 수동 루프 대신 두 명령을 사용합니다. `ak run <kind> --pick --failover N`은 `ak pick`이 지정한 계정으로 헤드리스 위임 대상 하나를 실행하고, 시도가 아예 시작되지 않았거나 새로 읽은 사용량에서 계정이 소진된 것으로 나타날 때만 다른 계정(`--fallback`이면 다른 종류)으로 옮겨 갑니다. `ak fanout run --tasks FILE`은 작업 N개를 레인 N개로 실행하며, 각 레인은 새 브랜치의 자체 git worktree에서 작동하고, `fanout-v1` 결과 하나를 출력합니다. 리포지토리 자체의 게이트는 여전히 모든 결과를 검사합니다. `ak fanout`은 merge, push, rebase를 결코 하지 않으며, `ak fanout clean`은 따로 지시하지 않는 한 커밋하지 않은 작업과 머지하지 않은 커밋을 보존합니다. 키트는 관찰하고, 계산하고, 실행할 뿐 스케줄링하지 않습니다. 결정은 리드(여러분, 또는 여러분이 요청한 에이전트)가 내리며, 자신의 계정만 사용하고 각 벤더의 약관을 지킵니다.

길고 상호작용이 필요한 레인은 각각 [Herdr](/kit/herdr) 페인에서 자신의 계정으로 실행됩니다. 방법론 장 [여러 에이전트 운영하기](/methodology/06-orchestration)는 전체 모델을 설명합니다. 리드와 레인, 여유량으로 고른 계정, herdr-peers 조율, 그리고 리포지토리마다 하나의 브랜치와 하나의 릴리스입니다. [스웜 자율](/ko/methodology/07-swarm-autonomy)은 여기에 용량 확인, 핸드오프, 리드 승계를 더합니다.

## 용량과 리스

`v0.6.0`부터 에이전트는 모든 작업 경계에서 자신의 계정에 여유가 얼마나 남았는지 적은 비용으로 물을 수 있습니다. 이 신호 덕분에 스웜은 계정이 바닥나기 전에 작업을 넘길 수 있습니다([스웜 자율](/ko/methodology/07-swarm-autonomy)).

- **`ak capacity --self --json`**(스키마 `capacity-v1`)은 실행 중인 계정의 `headroom_pct`, `binding_window`, `resets_at`, 그리고 `verdict`를 제공합니다. `verdict`는 `ok`, `low`(25 % 이하), `critical`(10 % 이하 또는 속도 제한), `unknown`(할당량 출처 없음: Cursor, Grok 또는 macOS의 Antigravity) 중 하나입니다. `ak pick`과 같은 계산을 쓰므로 둘의 판단은 결코 어긋나지 않으며, 300초 동안 유지되는 사용량 캐시(`--max-age`)를 읽으므로 작업 경계마다 확인해도 비용이 적습니다. `--self`는 `ak`가 시작한 계정을 찾아내며, `ak` 실행 밖에서는 종료 코드 3으로 끝나고 결코 추측하지 않습니다. `ak usage`는 여전히 실시간으로 읽고 캐시를 갱신합니다.
- **임계값과 훈련.** `AGENTKIT_CAPACITY_LOW`와 `AGENTKIT_CAPACITY_CRITICAL`(또는 `--low`와 `--critical`)로 임계값을 옮깁니다. `AGENTKIT_CAPACITY_CAP=@<profile>=<pct>`는 측정값을 낮추기만 할 수 있습니다. 훈련에서 계정을 여유가 없는 것처럼 보이게 하는 방법이며, 계정을 더 여유 있게 보이게 하는 일은 결코 없습니다.
- `ak lease <kind> @<profile> --owner <addr>`는 하나의 레인을 위해 계정을 잡아 둡니다. `ak lease release …`는 후임이 핸드오프를 수락한 뒤 계정을 풀어 주고, `ak lease ls`는 리스를 나열합니다(스키마 `leases-v1`). Codex 프로필은 리스를 하나만 받습니다(인증 파일마다 작성자 하나). 리스를 해제하는 것은 소유자뿐입니다. 리스는 만료되며 숫자, 프로필 이름, 페인 주소만 담는 권고용 기록일 뿐, 결코 자격 증명이 아닙니다.
- `ak pick <kind> --owner <lead>`는 소유자 자신의 리스를 포함해 모든 활성 리스를 셉니다. 후보를 `headroom / (1 + leases)`로 순위를 매기며, 리스된 Codex 계정은 그 보유자에게도 결코 제시하지 않습니다. `--reuse @<profile>`는 소유자 자신의 리스 하나를 넘겨줍니다. 예를 들어 레인의 후임에게 넘길 때 씁니다. `--owner`가 없으면 순위는 바뀌지 않습니다.

```bash
ak capacity --self --json                        # 이 에이전트 자신의 여유와 판정
ak lease claude @work --owner local:w2:p1        # 레인을 위해 계정 잡아 두기
ak pick codex --owner local:w1:p1 --count 2      # 다른 소유자에게 리스된 계정 건너뛰기
```

작업은 계획에 선언한 계정들 사이에서만, 각 벤더의 약관 안에서 이동합니다. 어떤 에이전트도 계정을 만들거나, 로그인을 갱신하거나, Codex 리셋을 소모하지 않습니다. Deep Work Plan 팩은 자체 헬퍼로 판정을 읽고 이를 계속, 준비, 핸드오프 중 하나로 바꿉니다. 키트가 없거나 오래된 키트라면 용량은 unknown으로 보고되며, 결코 ok로 보고되지 않습니다.

## 이미지와 오디오

키트 1.8.0부터 어떤 에이전트나 스크립트든 Codex 계정에 이미지와 오디오를 요청할 수 있습니다. Codex는 자체 로그인으로 생성하고, `ak`는 파일을 검사해 요청한 위치에 배치한 뒤 경로를 출력합니다. 현재 생성할 수 있는 에이전트는 Codex뿐입니다.

```bash
ak image -o hero.png --aspect 16:9 -- "A lighthouse at dusk, flat illustration, no text"
ak audio -o ding.mp3 --type sfx --seconds 2 -- "One soft bell, close and dry"
ak media -o cover.png -o theme.mp3 -- "A cover and a short theme for a podcast about the sea"
ak media check --json   # 생성할 수 있는 계정과 빠진 것
```

**필요한 것**

- 이미지: ChatGPT로 로그인한 Codex 계정.
- 오디오: 추가로 Sound 플러그인(`audiogen`)이 필요하며, 프로필마다 한 번씩 설치합니다. `ak codex @work`를 열고 `/plugins`를 입력한 다음 Sound를 선택하세요. `ak`는 플러그인 설치나 로그인을 결코 대신하지 않습니다.
- `ffmpeg`: PNG와 WAV를 제외한 모든 형식에 필요합니다.

**알아 둘 점**

- `ak`는 파일이 온전하고 이름이 나타내는 형식과 일치함을 증명합니다. 보기에 어떤지, 듣기에 어떤지는 판단하지 않으므로 결과는 직접 확인하세요.
- `--overwrite` 없이는 기존 파일을 결코 교체하지 않습니다. `--skip-existing`은 유효한 파일을 유지하고 없는 파일만 만듭니다.
- 생성할 때마다 해당 계정 자체의 한도에 반영되므로, 어떤 것도 자동으로 재시도하지 않습니다.
- 생성하는 에이전트는 권한 정책과 관계없이 비공개 작업 폴더에만 쓸 수 있습니다.
- 요청 하나에는 이미지 최대 8개, 참조 파일 최대 8개(`--ref`), 오디오 최대 180초까지 담을 수 있습니다. `ak media batch FILE`은 작업을 최대 32개까지, 한 번에 최대 4개씩 실행합니다.
- `--new-voice`는 에이전트가 계정에 음성 하나를 만들어 저장하도록 허용합니다. 이 플래그가 없으면 새 음성이 필요한 요청은 `blocked`로 중단됩니다.

다른 페인에 이미 열려 있는 Codex 에이전트에게 요청할 때는 `ak media brief`가 요청문을 작성하고, `ak media verify`가 돌려받은 파일을 검사합니다. 모든 옵션은 키트의 [미디어 가이드](https://github.com/DailybotHQ/coding-agents-kit/blob/v1.8.0/docs/media.md)에 있습니다.

## 설치

```bash
git clone --branch v1.8.0 https://github.com/DailybotHQ/coding-agents-kit && ./coding-agents-kit/install.sh
ak doctor
```

요구 사항: macOS 또는 Linux의 `bash`, 그리고 `python3` 3.9 이상. 그 밖에는 필요 없습니다. Windows는 `install.ps1`을 사용합니다. `v1.8.0`에 고정하세요. `v0.2.0`과 `v0.2.1`은 지원되지 않습니다. 릴리스는 해당 `SHA256SUMS` 자산으로 검증하세요.

| 항목 | 값 |
|---|---|
| 제품 | `DailybotHQ/coding-agents-kit`, 태그 `v1.8.0`, 인터페이스 1 |
| 레지스트리 키 | `.dwp/config.json`의 `agentkit` |
| 전송 방식 | 헤드리스: 위임 대상마다 전용 git worktree에서 `ak run` 한 번 |
| 제공 | `subagents`, `cancel_children`, `model_routing` |
| 요구 | 계획 계약의 `agent_delegation` 부여 |

**`v1.0.0`부터 안정 버전입니다.** 키트의 공개 인터페이스는 시맨틱 버저닝을 따르며, 호환되지 않는 변경은 새 메이저 버전에서만 이루어집니다. 명령 표면(`providers.toml`의 모든 종류에 대한 `ak <kind> [@profile]`, 그리고 문서화된 플래그를 포함한 모든 동사), 권한 정책, 인터페이스 1(`ak doctor --json`, `ak env`, `ak run` 문법과 엔벨로프), JSON 스키마(`doctor-v1`, `usage-v1`, `pick-v1`, `capacity-v1`, `leases-v1`, `profiles-v1`, `setup-probe-v1`, `setup-verify-v1`), 그리고 설치 레이아웃과 env 파일 변수 이름이 그 대상입니다. `v1.0.0`은 `v0.7.1`에서 명령, 플래그, 키, 스키마를 하나도 바꾸지 않습니다.

릴리스 1.2.0은 `ak last`를 추가합니다. 모든 대화형 실행은 작업 디렉터리별로 kind와 프로필을 기록하고, `ak last`는 아무 터미널에서나 `-c`와 함께 다시 실행(그 디렉터리에서 최신 세션 계속)하며, `ak last -r`은 해당 계정의 CLI 피커를 열고, `ak last ls`는 기록을 나열합니다. Herdr 패인 안의 실행도 Herdr 재시작이나 재부팅을 견딥니다. 패인은 같은 계정으로 `ak --resume`를 통해 돌아오고, 키는 env 파일에서, 권한 자세도 그대로입니다(`AGENTKIT_HERDR_RESUME=0`으로 끌 수 있습니다).

킷 v1.3.0(인터페이스 1 불변)은 **pick-v2**를 추가합니다. `ak pick --kinds codex,claude`는 kind를 가로질러 순위를 매기고, `--model-for KIND=NAME`은 kind별로 모델을 재정의하며, `--json`은 실행 계약을 반환합니다. `launch.argv`와 `launch.permissions`(`auto` 또는 `ask`), 그리고 `qualifies: false` 형태입니다. `--model`은 각 CLI 고유의 플래그(codex는 `-m`)로 매핑되는 헤드 플래그가 되어, `--model`을 그대로 전달하던 스크립트에는 동작 변화입니다.

킷 v1.4.0(인터페이스 1 불변)은 `ak update`를 추가합니다. 사람이 직접 호출하는 것만을 위해 설계되었으며, `ak install`의 검증과 함께 CLI를 공급업체의 최신 릴리스로 만듭니다. 발견, 검증, 설치, 그리고 이 킷의 `providers.toml`을 원자적으로 다시 고정합니다(`.bak` 보존). `--take-over`는 공급업체 관리 심볼릭 링크를 교체할 때 필요하고, 다운그레이드는 이름으로 지정하지 않으면 거부되며, PATH가 새 릴리스를 해석할 때만 업데이트가 성립합니다.

## coding-agents-kit 1.5.0부터 (인터페이스 1)

이 릴리스는 `ak run --json`에 `tokens` 필드를 추가하며, CLI가 보고한 수치(`input`, `output`, `cache_read`, `cache_write`, `total`)만 담습니다. 보고되지 않은 값은 `null`로 남고 kit은 추정하지 않습니다. `ak usage --json`에는 `runs`, `tokens`, `coverage`가 포함된 `advisory` 블록이 추가됩니다. 이는 참고 정보이며 공급자 할당량 구간, 용량 판정, `ak pick` 선택 자격을 바꾸지 않습니다.

`--ask` 또는 `AGENTKIT_PERMISSIONS=ask`가 활성화되면 `ak`는 각 CLI의 명시적 ask 모드를 강제합니다. ask 플래그가 없는 CLI는 변경되지 않습니다. 이 옵트아웃이 활성화된 상태에서 pick-v2의 `launch.argv`는 `--ask`로 끝납니다. herdr-peers (v2.0.2) 이상은 이 끝의 인수를 받아들이며 v2.0.1은 거부합니다.

## coding-agents-kit 1.5.1부터 (인터페이스 1)

패치 릴리스이며 `ak doctor --json` 형식은 바뀌지 않습니다. `ak install`과 `ak update`는 이제 npm CLI를 `--include=optional`로 설치하므로 Codex가 플랫폼별 네이티브 바이너리를 유지합니다. 설치된 CLI는 실행되어야 합니다(`--version`이 0으로 종료되며, 키 변수 없이 확인합니다). 그렇지 않으면 `ak`가 한 번 다시 설치하고, 그래도 실행되지 않으면 CLI 자체의 오류와 함께 설치 실패로 보고합니다. `ak doctor`는 찾을 수는 있지만 실행되지 않는 CLI를 문제로 표시하고 복구 방법을 알려 줍니다.

## coding-agents-kit 1.6.0부터 (인터페이스 1)

모든 변경은 추가이며, 새 플래그를 쓰지 않으면 `ak run` 엔벨로프, 각 CLI가 받는 argv, 종료 코드는 그대로입니다.

- `ak run --pick`은 자체 계정을 직접 고르며, `--failover N`(0–3), `--fallback KIND,…`, 시도마다 리스를 두는 `--owner ADDR`, `--exclude @profile`과 함께 씁니다. `--cwd`가 처음 그대로 남아 있는 git work tree일 때만 다음으로 넘어가며, 단순 실패나 타임아웃은 결코 재시도하지 않습니다.
- `ak fanout run|ls|clean`은 작업 N개를 각자의 worktree에서 병렬 레인 N개로 실행하고 `fanout-v1` 결과 하나를 출력합니다.
- `ak ps [--all] [--json]`은 실행 중인 대화형 세션과 각 세션이 사용하는 계정(`sessions-v1`)을 나열하며 벤더에 조회하지 않습니다. herdr-peers 2.4.0은 이를 읽어 플릿 맵에 계정과 사용량을 표시합니다.
- **선언된 계정 풀**: `--only @a,@b` 또는 `AGENTKIT_POOL`은 장애 조치를 포함한 모든 선택을 그 프로필 안으로 제한합니다.
- **모델 정책**: `~/.config/agentkit/models.toml`은 종류별 또는 CLI별 기본 모델, 작업 클래스별 모델(`--class reasoning|execution`), 거부 목록, 버전 하한을 정합니다. 종료 코드 2로 거부하며 다른 모델을 결코 대체하지 않습니다. 파일이 없으면 아무것도 바뀌지 않습니다.
- `ak usage`는 지금은 읽을 수 없는 계정의 마지막으로 알려진 판독값을 계속 표시하되 흐리게 날짜와 함께 보여 주며, 계정을 고르는 데 결코 사용하지 않습니다.
- 새 스키마 `sessions-v1`, `fanout-v1`, `run-envelope-v1`; `usage-v1`의 선택 키 `last_known`과 `pick-v2`의 선택 키 `class`.

키트 v1.6.2은 런타임 변경이 없는 유지보수 릴리스입니다.

## coding-agents-kit 1.7.0부터 (인터페이스 1)

마이너 릴리스이며 인터페이스 1은 그대로입니다.

- **Qwen Code**(`ak qwen`): `QWEN_HOME`을 통한 프로필, 자율 플래그로서의 `--yolo`, 옵트아웃 시 `--approval-mode default`, npm 무결성에 고정된 `ak install qwen`.
- **로컬 모델**: `claude-local`, `codex-local`, `opencode-local`, `pi-local`, `qwen-local`은 각 CLI를 LM Studio(기본 주소), Ollama, llama.cpp 또는 vLLM이 제공하는 모델로 연결합니다. `LOCAL_LLM_MODEL`이 모델을 지정하며 모델은 결코 추정하지 않고, `LOCAL_LLM_HOST`로 서버를 옮깁니다.
- **종류 별칭**(`AGENTKIT_KIND_ALIASES`): 모든 명령이 받아들이는, 어떤 종류에든 붙이는 나만의 이름입니다. 별칭은 종류나 CLI를 결코 가리지 않습니다.
- **Omarchy**: `@default`는 Omarchy가 Claude, Codex, Grok용으로 선택한 구독 계정을 따르며, `ak doctor`는 Omarchy 섹션을 보여 줍니다. `AGENTKIT_OMARCHY=0`으로 끌 수 있습니다. `ak update`는 배포판 패키지가 소유한 CLI를 건너뛰며, 시스템 쪽에 가려질 사본을 설치하지 않습니다.

키트 v1.7.1은 패치입니다. 로컬 모델 종류는 기본적으로 최대 8192개의 출력 토큰을 요청하며(`LOCAL_LLM_MAX_TOKENS`, 이전 4096), 키트에 포함된 스킬은 팩 8.1.7, herdr-peers 2.4.3, AI Diff Reviewer 3.4.5로 이동합니다. 인터페이스 1은 그대로입니다.

## coding-agents-kit 1.8.0부터 (인터페이스 1)

마이너 릴리스입니다. 키와 플래그가 추가되기만 했으므로 인터페이스 1은 그대로입니다.

- **미디어 명령**: [이미지와 오디오](#이미지와-오디오)에서 설명하는 `ak image`, `ak audio`, `ak media`와 `agentkit-media` 스킬(`ak --skill media`).
- `ak run --resume ID`는 헤드리스 세션에 턴을 한 번 더 줍니다. Claude, Codex, Cursor, OpenCode, Pi, Grok, Antigravity, Qwen Code에서 사용할 수 있습니다. 이제 실행 엔벨로프에 재개할 때 쓰는 `session_id`가 포함됩니다.
- **더 다양한 실행 방법**: `--with <options> -- "<prompt>"`는 CLI 자체의 옵션을 전달하고, `--image FILE`은 이미지를 첨부하며(Codex), `--prompt-file FILE`은 프롬프트를 파일에서 읽습니다. `ak <kind> --headless`는 `ak run <kind>`를 쓰는 또 다른 방법입니다.
- **모델**: 이제 `--model`, `--class`, 모델 정책이 Cursor, Grok, Antigravity에도 적용됩니다.

## 기본은 자율 실행, 옵트아웃이 항상 우선한다

`v0.2.0`부터 `ak <kind>`는 모든 에이전트를 **자율 모드**로 실행합니다. CLI 자체의 자율 플래그를 추가하며, 그 플래그는 키트의 `providers.toml`에만 보관됩니다. 자율 모드는 개발 컨테이너처럼 일회용이거나 샌드박스화된 환경을 위한 것입니다.

**옵트아웃이 항상 우선합니다**: 한 명령에 `--ask`를 붙이거나 환경 또는 키트의 env 파일에 `AGENTKIT_PERMISSIONS=ask`를 설정하면, 같은 명령에 `--auto`가 있더라도 플래그가 억제됩니다. 옵트아웃한 세션은 자신이 시작하는 에이전트에게도 옵트아웃을 전달합니다. 호스트에서는 옵트아웃을 설정하세요.

이 애드온은 자율 플래그를 직접 명시하지 않으며 `--auto`를 결코 전달하지 않습니다. 계획에 옵트아웃이 기록되어 있으면 `--ask`를 전달합니다. 호스트에서 `agent_delegation`을 부여하는 계획은 각자의 worktree에 갇힌 자율 위임 대상을 받아들이는 것이며, worktree는 샌드박스가 아닙니다.

## 계획에 무엇을 더하는가

계약이 `agent_delegation`을 부여한 v7 또는 v8 계획에서 `execute`는 `parallel_safe` 작업을 다른 CLI에 넘길 수 있습니다. 전용 git worktree를 만들고, 그 안에서 타임아웃을 걸어 `ak run`을 실행하고, 결과를 계획의 `analysis_results/delegations/`에 수집합니다. 그 결과는 계획 자체의 게이트 러너가 관찰할 때까지 `asserted` 증거입니다. 위임 대상을 취소하면 그 프로세스 트리 전체가 중지됩니다.

## Agentkit 또는 Herdr

| 상황 | 사용 |
|---|---|
| 출력이 선언된, 범위가 정해진 `parallel_safe` 작업 | Agentkit(헤드리스) |
| 작업에 상호작용이 필요하거나, 오래 실행되거나, 다른 머신에 있음 | [Herdr](/kit/herdr)(페인 안의 피어) |

둘은 함께 쓸 수 있습니다. herdr-peers는 `ak env <kind> @profile`이 출력하는 환경으로 페인 안에 피어를 실행할 수 있습니다. 여러 레인을 한꺼번에 운영하려면 [여러 에이전트 운영하기](/methodology/06-orchestration)를 참고하십시오.

herdr-peers 2.0.0은 선택적 autopilot brain에 이 인터페이스를 사용합니다. `ak pick --kinds ... --json`이 pick-v2 실행 계약을 반환하면 Herdr가 이를 검증하고 `launch.permissions: ask`를 요구한 뒤 반환된 `launch.argv`를 실행합니다. brain은 autonomy 또는 bypass 플래그를 활성화할 수 없습니다. `ak update`는 계속 사람이 직접 실행하며 brain은 CLI를 업데이트하지 않습니다.

## 참고

선택형이며 결코 필수가 아닙니다. API 키 값은 결코 출력되거나, 로그에 남거나, 설정 파일에 기록되지 않습니다. 문서화된 예외는 Cline으로, 명령줄에서 키를 받습니다. OpenCode, Pi, Cline, Grok의 결과 추출은 벤더 문서를 바탕으로 만들어졌으며 아직 실제 계정을 대상으로 실행해 보지 않았습니다. 알 수 없는 출력은 원시 텍스트로 대체됩니다.
