---
title: Devcontainer
description: "모든 저장소에 재현 가능한 개발 컨테이너를 하나의 템플릿으로. ak로 호스트 계정을 쓰는 에이전트, 양방향 Herdr, SSH 키는 옵트인할 때만."
kind: addon
lang: ko
order: 1
---

# Devcontainer 애드온

사람, 편집기, 코딩 에이전트 모두가 사용할 수 있는, 재현 가능하고 격리된 개발 컨테이너를 리포지토리에 제공합니다. **DWP v8**(팩 `v8.2.0`)에서 이 애드온은 Deep Work Plan 없이도 동작하는 MIT 제품인 [**devcontainer-kit**](https://github.com/DailybotHQ/devcontainer-kit)을 통합합니다. 선택형이며, 리포지토리는 이것 없이도 완전히 적합합니다.

Deep Work Plan의 네 가지 기둥은 스펙 우선, 리포지토리가 곧 하니스, Loop engineering, 측정된 효율입니다. 애드온과 통합 기능은 하니스와 루프를 확장할 수 있지만, 방법론은 단독으로도 작동합니다.

## devcontainer-kit이 제공하는 것

- **템플릿.** [Dev Containers](https://containers.dev) 사양을 기반으로 하며, `dck init`이 하나의 고정된 레이아웃으로 리포지토리에 렌더링합니다: `.devcontainer/devcontainer.json`, `docker/local/<service>/Dockerfile`, `docker/local/docker-compose.yaml`, `dev.sh`. 나중에 다시 실행하면 조정할 뿐 여러분의 수정 사항을 결코 덮어쓰지 않습니다. 기존 파일에 대한 모든 변경은 먼저 표시되며 동의가 필요합니다.
- **리포지토리 자체의 컨테이너.** Dockerfile은 다이제스트로 고정된 런타임 공식 이미지 — `node-24`, `python-3.13` 또는 `debian` — 에서 시작하며, 키트의 빌드 단계를 `docker/local/<service>/dck/`에 복사합니다. 공유 베이스 이미지는 전혀 사용하지 않습니다.
- **`dev.sh`와 `dck`.** `bash dev.sh up`은 일반 터미널에서 컨테이너를 빌드하고 시작하고 연결합니다. `shell`, `rebuild`, `doctor` 등 나머지 명령은 VS Code나 Cursor가 있든 없든 동작합니다.
- **Herdr 양방향.** 호스트의 [Herdr](https://herdr.dev)는 루프백 전용 SSH 서버를 통해 각 컨테이너를 하나의 머신으로 연결하며, 컨테이너는 표준 사이드바(App, Editor, Development, Agents)와 함께 열립니다. 모든 워크스페이스와 패인은 나중에 연 것까지 포함해 앱 경로(기본값 `/app`)에서 시작합니다. 컨테이너 안에서는 [herdr-peers](/kit/herdr)를 통해 에이전트가 호스트와 다른 컨테이너의 에이전트에게 질문할 수 있습니다.
- **`dck-dockerfile` 스킬.** 에이전트가 요청에 따라 리포지토리의 컨테이너를 생성하거나 다시 생성하고, 실제 빌드로 이를 증명합니다.

## 설치

```bash
git clone --branch v1.6.0 https://github.com/DailybotHQ/devcontainer-kit && ./devcontainer-kit/install.sh
cd your-repo && dck init && bash dev.sh up
```

요구 사항: Linux 또는 macOS 호스트의 `bash` 3.2 이상과 `python3` 3.11 이상, 그리고 컨테이너 명령을 위한 Docker와 Compose v2. 릴리스는 해당 `SHA256SUMS` 자산으로 검증하세요. `v1.6.0`에 고정하세요. `v0.2.0`은 지원되지 않습니다.

| 항목 | 값 |
|---|---|
| 제품 | `DailybotHQ/devcontainer-kit`, 태그 `v1.6.0`, 인터페이스 2 |
| 레지스트리 키 | `.dwp/config.json`의 `devcontainer` |
| 리포지토리별 설정 | `.devcontainer/dck.toml` |
| 감지 | `dck doctor --json` |

**`v1.0.0`부터 안정 버전입니다.** 공개 인터페이스는 시맨틱 버저닝을 따르며, 호환성을 깨는 변경은 새 메이저 버전에서만 이루어집니다(파일의 경우 새 인터페이스 번호도 함께). 그 대상은 `dck` 동사와 문서화된 플래그 및 종료 코드(`0` 성공, `1` 실패, `2` 사용법, `3` 구성, `4` 환경, `5` 거부), `dck.toml`, 호스트 프로필, `dck doctor --json` 스키마(인터페이스 2), 그리고 렌더링 계약, 즉 `dck init`이 작성하고 소유하는 파일, 그것이 보존하는 `dck:managed` 마커와 사용자 블록, 엔트리포인트가 읽는 환경입니다. `v0.3.7`에서 넘어올 때 깨지는 것은 없습니다. `dck init`과 `dck rebuild`를 실행해 이미지가 현재 고정 버전을 담도록 하세요. `v1.6.0` 이미지에는 Herdr 0.9.5, herdr-peers 2.6.0, coding-agents-kit 1.8.0, DeepWorkPlan Vim 2.0.1가 들어 있습니다.

## 레이어

모든 컨테이너에는 개발 도구 — git, gh, ripgrep, SSH 서버, Herdr, herdr-peers — 가 들어 있으며, [호스트 계정](#컨테이너-안의-호스트-계정)을 옵트인하지 않는 한 비밀 값은 없습니다. 나머지는 `dck.toml`에서 선택하는 레이어입니다:

| 레이어 | 기본값 | 추가되는 것 |
|---|---|---|
| `agents` | 꺼짐 | 검증된 릴리스에서 가져온 [coding-agents-kit](/kit/agentkit)과 여러분이 나열한 CLI. 각 CLI는 자체 영속 볼륨을 가지며, `classic`(`claudex`, `codexx`, …)과 `providers`(`claude-glm`, `codex-azure`, …) 프리셋이 함께 제공됩니다. 에이전트는 기본적으로 자율 모드로 실행됩니다 — 컨테이너가 곧 샌드박스입니다. 옵트아웃: 서비스 `.env`의 `AGENTKIT_PERMISSIONS=ask`. |
| `editor` | 켜짐 | 태그로 고정된 [DeepWorkPlan Vim](/kit/vim)이 포함된 Neovim. 끄면 일반 편집기가 제공됩니다. |
| `dailybot` | 꺼짐 | dailybot 애드온을 위한 Dailybot CLI. |

로그인, `gh`, Herdr 설정, git 신원 정보는 `bash dev.sh rebuild` 후에도 유지됩니다. `agents` 레이어를 켜면 이미지에 coding-agents-kit의 세 가지 스킬(`agentkit`, `agentkit-setup`, `agentkit-orchestrate`)도 포함되며, 시작할 때마다 모든 에이전트의 스킬 디렉터리에 링크되므로 다시 만든 컨테이너에서도 유지됩니다.

상태 볼륨(SSH 호스트 키, `~/.ssh`, `gh` 로그인, Herdr 클라이언트 상태, 기록)의 이름은 `state`입니다. 여러 서비스가 하나의 compose 프로젝트를 공유한다면 `dck.toml`의 `[compose] state_volume`(또는 `dck init --state-volume NAME`)으로 각 서비스에 고유한 이름을 지정하세요. 그렇지 않으면 모두 같은 볼륨을 마운트하며, `dck doctor`가 이를 알려 줍니다.

## 머신을 넘나드는 에이전트

`v0.2.3`부터 Docker Desktop에서 `dck up`은 수작업 없이 양방향 메시를 구성합니다.

- **컨테이너와 호스트.** 컨테이너 안의 에이전트는 호스트, 다른 모든 dck 컨테이너, 그리고 호스트의 Herdr가 이미 관리하는 다른 루프백 컨테이너에 있는 Herdr 에이전트에 접근할 수 있으며, 그쪽에서도 다시 접근할 수 있습니다. 모든 피어는 고정된 호스트 키를 가지며, 최초 사용 시 신뢰되는 것은 없습니다.
- **선택적 호스트 리스너.** `dck setup`은 `127.0.0.1`에서 동작하는 사용자 수준 SSH 서버를 한 번 제안합니다. 이 서버는 dck 키만 받아들이며 launchd(macOS)가 계속 실행되도록 유지합니다. 이미 루프백 리스너를 운영 중이라면 대신 호스트 프로필이 그것을 가리키도록 하세요. `dck host listener disable`로 제거할 수 있습니다.
- **재빌드 후에도 유지.** 컨테이너의 Herdr 머신 카탈로그는 볼륨에 있으므로, `bash dev.sh rebuild` 후에도 내부에 등록된 모든 머신이 유지됩니다. `v0.3.2`부터 `rebuild`, `start`, `restart`는 `up`과 같은 단계를 실행합니다. 컨테이너가 호스트의 Herdr에 다시 등록되고, 호스트 키가 다시 고정되며, 메시가 다시 배포되므로, 처음부터 빌드한 컨테이너도 곧바로 호스트와 피어에 접근할 수 있습니다.
- **컨테이너 안의 Codex 창.** Codex 에이전트가 다른 머신의 피어에게 물으려면 호스트에 저장된 컨테이너의 머신 id인 `HERDR_PEERS_SELF`가 필요합니다. `v0.3.3`부터 키트는 등록할 때마다 그 id를 기록하고 컨테이너의 로그인 셸이 이를 export하므로, 어떤 에이전트도 직접 설정할 필요가 없습니다. 불일치는 `dck doctor`가 표시합니다. `v0.3.4`부터 컨테이너 자체의 Codex 설정은 Codex의 시작 시 업데이트 확인과 백그라운드 데몬을 건너뛰며(키트가 모든 CLI 버전을 고정하므로), 호스트의 Codex home이나 공유 프로필은 결코 건드리지 않습니다.
- **호스트에서도 응답.** `dck setup`은 호스트에 검증된 [herdr-peers](/kit/herdr)를 설치하므로 호스트에서도 `dck agents`와 `dck ask`가 동작하고, 호스트 에이전트는 `herdr-peers reply`로 응답합니다.
- **키트가 만들지 않은 컨테이너.** 그 컨테이너들이 로그인에 쓰는 공개 키를 호스트 프로필의 `[ssh] authorized_extra` 아래에 나열하면, 그 컨테이너들도 dck 컨테이너에 접근할 수 있습니다.

호스트와 컨테이너 양쪽에서 [coding-agents-kit](/kit/agentkit)과 함께 사용하면, 같은 `ak`로 양쪽에서 에이전트를 실행할 수 있습니다.

## 컨테이너 안의 호스트 계정

컨테이너는 호스트에 이미 있는 계정을 사용할 수 있습니다. git이 이미 호스트의 SSH 에이전트를 통해 동작하는 것과 같은 방식이며, 컨테이너 안에서 로그인할 필요가 없습니다. 이는 옵트인이며 설정은 여러분의 **호스트 프로필**에 있고, 리포지토리의 `dck.toml`에는 결코 두지 않습니다.

```toml
[agents]
host_profiles = true          # 기본값 false
host_env_keys = ["ZAI_CODING_API_KEY"]   # 공유할 환경 변수 이름의 허용 목록
```

`host_profiles`를 켜면 `dck up`은 리포지토리가 설치하는 CLI의 프로필만 공유합니다.

- **Claude Code**는 프로필마다 하나의 장기 토큰으로 공유합니다. `@default`에는 `CLAUDE_CODE_OAUTH_TOKEN`, `@name`에는 `CLAUDE_CODE_OAUTH_TOKEN_<SUFFIX>`를 사용합니다(접미사는 대문자로 바꾸고, `A-Z`, `0-9`, `_` 이외의 문자는 `_`로 바꿉니다).
- **Codex**는 인증 파일로, `@default`와 각 프로필에 대해 공유합니다.
- **키트의 env 파일**은 읽기 전용이며 `host_env_keys`에 있는 이름으로만 줄입니다.

agentkit home 전체는 결코 마운트하지 않으며, 호스트 절대 경로를 담은 프로필은 건너뜁니다. 읽기-쓰기로 공유한 Codex 로그인은 두 작성자가 동시에 갱신할 수 있으므로, Codex 계정마다 활성 에이전트를 하나만 두십시오. 호스트 프로필의 `[agents] default_profile`(예: `{ claude = "@work3" }`)을 설정하면 컨테이너 안에서 인자 없는 `ak claude`가 그 공유 계정을 사용합니다(coding-agents-kit ≥ `v0.5.2`). macOS의 `@default` Claude 로그인은 키체인에 있으므로 공유할 수 없습니다. `v0.3.4`부터는 컨테이너의 셸이 인자 없는 `claude`나 `codex`도 그 계정으로 향하게 하므로, Herdr가 복원하는 창은 로그인 화면 대신 그 계정으로 열립니다. 컨테이너 안에서도 같은 `ak <kind> @<profile>`이 호스트에서와 같은 계정으로 실행되며, 덕분에 리드는 `ak pick`이 고른 계정을 컨테이너 레인에 넘길 수 있습니다. [여러 에이전트 운영하기](/methodology/06-orchestration)를 참고하십시오.

## 여러 리포지토리, 하나의 compose 스택

`v0.3.3`부터 서비스가 더 큰 compose 프로젝트의 일부인 리포지토리(API, 웹 앱, 워커, 데이터베이스가 하나의 프로젝트를 공유하는 구성)는 dck가 렌더링하는 내용을 직접 편집하지 않고도 그 프로젝트에 합류할 수 있습니다. 모든 설정은 추가 방식입니다. 이 키를 하나도 설정하지 않은 리포지토리는 이전과 정확히 같게 렌더링됩니다.

- **하나의 프로젝트, 서비스마다 하나의 상태 볼륨.** `[compose] project`는 모든 리포지토리에서 공유 프로젝트의 이름을 지정하고, `state_volume`, `[compose] networks`, `[compose] volumes`는 각 서비스의 상태와 스택의 데이터 볼륨 및 네트워크를 분리합니다.
- **사용자 블록.** dck 서비스 안에서 `# >>> user:<service> >>>`와 `# <<< user:<service> <<<` 사이의 줄은 그대로 보존됩니다. dck가 렌더링하지 않는 항목(`depends_on`, `healthcheck`)에는 일반 키를, dck가 렌더링하는 키에는 `x-dck-merge:`를 사용합니다. dck 마커 중 일부만 있는 파일은 다시 쓰지 않고 수정 방법과 함께 거부됩니다.
- **포트 문자열.** `ssh_port`와 `ports`는 `"${API_PORT:-8000}:8000"` 같은 compose 표현식을 받습니다. 문자열에 호스트 IP가 지정되지 않는 한 `127.0.0.1`에 머뭅니다.
- **공유 빌드와 자체 실행 스크립트.** `[build] context`와 `[build] dockerfile`은 여러 서비스가 공유하는 Dockerfile을 다루고, `dev_sh = false`는 리포지토리 자체의 `dev.sh`를 유지합니다.
- **워크스페이스 위성 인스턴스.** `v0.3.5`부터 자체 compose 프로젝트에 있는 서비스의 두 번째 인스턴스는 dck를 통해 시작하고 중지하므로(`dck --project P --compose-file F --service S up` 또는 `down`), 메인 인스턴스와 같은 호스트 키, 계정, git 신원, Herdr 머신을 얻습니다. `up --seed-state-from VOLUME`은 로그인만 비어 있는 상태 볼륨에 복사합니다. 오버레이 파일에서는 `extends`에 확장하는 파일을 지정해야 합니다.
- **에이전트용 Node.** 에이전트 자체의 Node는 `/opt/dck/node` 아래에 있으며 이미지의 Node를 결코 대체하지 않습니다. 리포지토리의 도구가 필요로 할 때는 `[agents] node_first = true`로 PATH의 맨 앞에 둡니다.

## 컨테이너 안의 호스트 SSH 키

일부 도구는 키 파일만 읽고 전달된 에이전트는 무시합니다. 예를 들어 `gh auth login`은 새 키를 생성하겠다고 제안합니다. `v0.3.2`부터 옵트인할 수 있으며, **호스트 프로필**에서만 설정할 수 있습니다(리포지토리의 `dck.toml`로는 설정할 수 없으며, `dck setup`이 한 번 묻고 기본값은 아니요입니다):

```toml
[ssh]
copy_keys = true              # default false
```

켜져 있는 동안 `dck up`은 호스트의 `~/.ssh`를 읽기 전용으로 `~/.ssh_host`에 바인딩하고, 시작할 때마다 그 안의 `id_*` 키를 컨테이너의 `~/.ssh`로 복사하여(개인 키는 `0600`) 호스트와 맞춰 둡니다. 에이전트 전달은 그대로이며, 끄면 다음 시작 때 복사본이 제거됩니다. 대가는 호스트의 `~/.ssh` 전체를 컨테이너 안에서 읽을 수 있고, 개인 키가 상태 볼륨에 저장된다는 점입니다.

## devcontainer-kit 1.3.0부터(인터페이스 2)

릴리스 1.3.0은 인터페이스 2를 유지하고 옵트인 키 하나를 추가합니다. 이 키를 설정하지 않은 리포지토리는 이전과 정확히 같게 렌더링됩니다.

- **`[compose] container_only`.** 여기에 나열한 워크스페이스 하위 경로는 프로젝트 범위의 이름 있는 볼륨(`co-<path-slug>`, 예를 들어 `/app/node_modules` 위의 `co-app-node_modules`)으로 메인 서비스에 읽기-쓰기로 마운트됩니다. 컨테이너가 그 안에서 빌드한 것은 호스트의 체크아웃에 결코 닿지 않습니다. 이 키가 필요한 경우는 다음과 같습니다. 워크스페이스는 바인드 마운트이고, macOS나 Windows 호스트에서 컨테이너 안의 `npm` 또는 `pnpm` 설치가 `node_modules`를 컨테이너 자체 플랫폼용 빌드로 바꿔 호스트의 설치를 망가뜨립니다.
- **시작할 때마다 소유권 지정.** 엔트리포인트는 컨테이너가 시작할 때마다 각 마운트 지점을 구성된 사용자에게 넘깁니다. 사용자가 이미 소유하고 있으면 아무것도 하지 않습니다.
- **경로마다 하나의 마운트.** 사용자 블록도 마운트하는 경로는 거부되며, 파생된 볼륨 이름이 이미 `compose.state_volume`이나 `[compose] volumes`에서 사용 중인 경우도 마찬가지입니다. `dck.toml` 스키마(`dck-config-v2.json`)에 이 키가 추가됩니다.

1.3.0 이미지에는 1.2.0과 같은 버전이 들어 있었습니다. herdr-peers 1.3.1, coding-agents-kit 1.4.0, DeepWorkPlan Vim 1.0.1이며, 벤더링된 팩 7.12.1도 포함되었습니다.

## devcontainer-kit 1.4.0부터(인터페이스 2)

릴리스 1.4.0은 인터페이스 2를 유지하고 이미지에 들어가는 버전을 올립니다. dck 자체의 인터페이스는 바뀌지 않습니다.

- **herdr-peers 2.1.0(프로토콜 2).** 사람의 명시적인 지시에 따른 리드 지정, 옵트인 방식의 페일 클로즈 autopilot 브레인, 플랜 큐는 2.0.0에서 도입되었으며, 질문, 알림, 응답은 1.x 피어와 호환됩니다. 2.1.0은 `fleet ui` 뷰를 추가하고, 데몬이 수락할 수 없는 권한 요청은 에이전트를 계속 기다리게 두지 않고 거부하며, 팩 8.0의 블로커 분류를 읽습니다. dck는 데몬을 시작하지 않습니다.
- **coding-agents-kit 1.5.0(인터페이스 1).** `AGENTKIT_PERMISSIONS=ask` 또는 `--ask`에서는 각 CLI 자체의 확인 모드가 강제되므로, 설정 기본값이 자율 모드인 계정도 더 이상 자율 모드로 시작하지 않습니다. `ak run --json`은 CLI가 토큰 수를 보고할 때만 토큰 수를 보고합니다. `agents` 레이어는 여전히 자율성 플래그를 쓰지 않습니다.
- **DeepWorkPlan Vim 1.1.0.** Neovim은 동일합니다(0.12.5). 편집기는 팩 8.0의 플랜 큐, 구조화된 블로커, 자율성 태세를 읽기 전용으로 표시하며, v7 플랜은 이전과 같이 표시됩니다.
- **이 리포지토리는 DeepWorkPlan 8.0.1을 직접 사용합니다.** 새 플랜은 `plan-contract/v8`을 기록하고, v7, v6, v5 플랜은 기존 세대를 유지합니다.

## devcontainer-kit 1.4.1부터(인터페이스 2)

릴리스 1.4.1은 패치입니다. 이미지는 herdr-peers 2.2.0을 포함하며, 옵트인 `autopilot --loop --revive`(리드와 모든 후계자가 사라진 계획에 새 에이전트 하나를 띄우며, 데몬을 시작하는 사람이 허가)가 추가됩니다. 리포지토리는 DeepWorkPlan 8.0.2를 사용합니다. 인터페이스 2, coding-agents-kit 1.5.0, DeepWorkPlan Vim 1.1.0과 dck 자체의 인터페이스는 변경되지 않으며, dck는 데몬을 절대 시작하지 않습니다.

## devcontainer-kit 1.4.2부터(인터페이스 2)

1.4.2는 패치 릴리스입니다. `node-24` 이미지가 Node 24.22.3 보안 릴리스로 바뀝니다(1.4.1은 24.21.0을 고정했기 때문에 `dck init`이 24.22.x를 쓰는 저장소를 다운그레이드할 수 있었습니다). 또한 herdr-peers의 상태(`~/.local/state/herdr-peers` 아래의 위임 로그, 리드 기록, 응답, autopilot 상태)가 이제 컨테이너의 상태 볼륨(모드 0700)에 유지되어 재빌드 후에도 남습니다. 인터페이스 2, herdr-peers 2.2.0, coding-agents-kit 1.5.0, DeepWorkPlan Vim 1.1.0은 바뀌지 않습니다.

## devcontainer-kit 1.4.3부터(인터페이스 2)

릴리스 1.4.3은 패치입니다. 이미지는 Herdr 0.9.5로 바뀌며, Herdr는 이제 `herdrdev/herdr`(프로젝트가 옮겨 간 곳)에서 내려받고 공급자의 릴리스 다이제스트로 검증합니다(0.9.4는 Herdr 서버를 시작한 셸이 닫혀도 서버를 계속 실행합니다). 또한 herdr-peers 2.2.1로 바뀌며, 그 `autopilot --loop --revive`는 coding-agents-kit 1.3.0 이상이 없으면 시작을 거부합니다. 인터페이스 2, coding-agents-kit 1.5.0, DeepWorkPlan Vim 1.1.0과 dck 자체 인터페이스는 바뀌지 않으며, dck는 데몬을 시작하지 않습니다.

## devcontainer-kit 1.4.4부터 (인터페이스 2)

릴리스 1.4.4는 패치입니다. `agents` 레이어는 coding-agents-kit 1.5.1로 바뀌며, 이 버전의 `ak install`과 `ak update`는 npm으로 설치한 CLI(먼저 Codex)의 플랫폼별 네이티브 바이너리를 유지하고 CLI가 실행되지 않는 설치를 실패로 처리합니다. `dailybot` 레이어는 Dailybot CLI 3.29.2로 바뀌며, 그 wheel은 PyPI의 SHA-256과 대조해 확인합니다. 인터페이스 2, Herdr 0.9.5, herdr-peers 2.2.1, DeepWorkPlan Vim 1.1.0과 dck 자체의 공개 표면은 바뀌지 않습니다.

## devcontainer-kit 1.5.0부터 (인터페이스 2)

릴리스 1.5.0은 인터페이스 2와 dck 자체의 공개 표면을 유지하고, 이미지에 포함되는 버전을 올립니다. 각 버전은 릴리스 다이제스트와 대조해 확인합니다. herdr-peers 2.4.1(프로토콜 2. 플릿 맵의 에이전트별 계정과 사용량, 대기 중인 계획, 옵트인 방식의 autopilot `--handoff`와 `--adopt`), `agents` 레이어의 coding-agents-kit 1.6.1(`ak ps`, `ak run --pick --failover`, `ak fanout`, 선언된 계정 풀과 모델 정책, 모두 추가 기능), DeepWorkPlan Vim 1.1.2, Dailybot CLI 3.29.6입니다. Herdr는 0.9.5에 그대로 머뭅니다. 이미지에 새 고정 버전이 반영되도록 `dck init`과 `dck rebuild`를 실행하세요.

## devcontainer-kit 1.5.1부터 (인터페이스 2)

릴리스 1.5.1은 패치입니다. `dailybot` 레이어는 Dailybot CLI 3.31.2로 바뀌며, 그 wheel은 PyPI의 SHA-256과 대조해 확인합니다. 이로써 짝을 이루는 Dailybot skill이 Messenger sub-skill(CLI 3.31.0 이상)과 사용자로 보내는 kudos(3.30.0 이상)에 필요로 하는 조건을 충족합니다. 이미지는 herdr-peers 2.4.2로 바뀝니다. 인터페이스 2, coding-agents-kit 1.6.1, DeepWorkPlan Vim 1.1.2, Herdr 0.9.5와 dck 자체의 공개 표면은 바뀌지 않습니다. 이미지에 새 고정 버전이 반영되도록 `dck init`과 `dck rebuild`를 실행하세요.

## devcontainer-kit 1.5.2부터 (인터페이스 2)

릴리스 1.5.2는 패치입니다. 이미지는 coding-agents-kit 1.6.2, DeepWorkPlan Vim 1.1.4, Dailybot CLI 3.31.4로 옮겨 가며, 각각 해당 릴리스의 다이제스트와 대조합니다. 저장소 자체는 pack 8.1.5와 AI Diff Reviewer 3.4.4를 사용합니다. 인터페이스 2, herdr-peers 2.4.2, Herdr 0.9.5, dck 자체 인터페이스는 바뀌지 않습니다. 이미지에 새 고정 버전이 반영되도록 `dck init`과 `dck rebuild`를 실행하세요.

## devcontainer-kit 1.5.3부터 (인터페이스 2)

릴리스 1.5.3은 패치입니다. 이미지는 coding-agents-kit 1.7.1과 herdr-peers 2.4.3으로 옮겨 가며, 각각 해당 릴리스의 다이제스트와 대조합니다. 저장소 자체는 pack 8.1.7과 AI Diff Reviewer 3.4.5를 사용합니다. `agents` 레이어는 이전처럼 coding-agents-kit를 설치하며, 새로 추가된 `qwen`이나 `*-local` 종류는 제공하지 않습니다. 인터페이스 2, Herdr 0.9.5, DeepWorkPlan Vim 1.1.4, Dailybot CLI 고정 버전, dck 자체 인터페이스는 바뀌지 않습니다. 이미지에 새 고정 버전이 반영되도록 `dck init`과 `dck rebuild`를 실행하세요.

## devcontainer-kit 1.6.0부터 (인터페이스 2)

릴리스 1.6.0은 이미지에 포함되는 버전을 옮기며, 각각 해당 릴리스의 다이제스트와 대조합니다. DeepWorkPlan Vim 2.0.1, `agents` 레이어의 coding-agents-kit 1.8.0, 그리고 herdr-peers 2.6.0입니다. 인터페이스 2, Herdr 0.9.5, `dck` 명령, `dck.toml`은 바뀌지 않습니다. 이미지에 새 고정 버전이 반영되도록 `dck init`과 `dck rebuild`를 실행하세요.

- **다시 빌드하면 에디터가 바뀝니다.** [DeepWorkPlan Vim](/kit/vim) 2는 키와 설정이 다른 새 에디터이며, 버전 1의 플러그인, 계획 뷰, Markdown 미리보기가 없습니다. 제외하려면 `[layers]` 아래에 `editor = false`를 설정하세요.
- **이미지와 오디오.** `agents` 레이어가 있으면 `ak image`와 `ak audio`가 ChatGPT로 로그인한 Codex 계정을 통해 파일을 생성합니다. 오디오에는 해당 프로필에 Sound 플러그인도 필요합니다. 이미지는 이 플러그인도, PNG와 WAV 이외의 형식에 필요한 `ffmpeg`도 설치하지 않습니다.

## 보안 기본값

- 공개되는 모든 포트는 `dck.toml`이 `bind`를 설정하지 않는 한 `127.0.0.1`에 바인딩됩니다.
- SSH를 통한 git은 호스트의 SSH 에이전트를 거칩니다 — 그 소켓을 사용하며, 키 파일이나 마운트된 `~/.ssh` 또는 `~/.gitconfig`는 결코 사용하지 않습니다. 단, 호스트 프로필에서 [`copy_keys`](#컨테이너-안의-호스트-ssh-키)를 켠 경우는 예외입니다. git 신원 정보는 `dck setup`이 채우는 `DCK_GIT_*` 값에서 가져옵니다.
- SSH 호스트 키는 실행 시점에 프로젝트별 볼륨에 생성되며, 결코 이미지에 구워 넣지 않습니다. 서버는 공개 키만 받아들이며, root 로그인과 비밀번호를 허용하지 않습니다.
- 템플릿은 `cap_add`, `privileged` 모드, Docker 소켓 중 어느 것도 추가하지 않습니다.
- 모든 다운로드는 버전으로 고정되고 체크섬으로 검증됩니다. 베이스 이미지는 다이제스트로 고정됩니다.
- 한 컨테이너의 에이전트가 다른 컨테이너에 접근할 수 있게 하는 Herdr 메시는 기본적으로 켜져 있으며, 이를 끄는 방법은 키트의 위협 모델에 문서화되어 있습니다. 호스트 리스너는 실행 중인 컨테이너 안의 코드가 사용자 본인으로서 호스트에서 셸을 열 수 있게 합니다. 이는 옵트인 방식이고, 루프백 전용이며, dck 키만 받아들이고, `dck host listener disable`로 제거할 수 있습니다.

## 참고

선택형이며 결코 필수가 아닙니다. 리포지토리는 선택적 애드온이 하나도 없어도 완전히 적합합니다. Linux와 macOS 호스트가 지원되며, 컨테이너 간 메시에는 Docker Desktop이 필요합니다.
