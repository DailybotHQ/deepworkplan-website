---
title: "DWP v8: spec-first와 닫힌 루프"
description: "Deep Work Plan v8은 spec-first 계획, 저장소 harness, Loop engineering, 측정 효율을 결합해 계획의 완료를 돕습니다."
date: 2026-11-16
version: "v8 · Loop engineering"
kind: release
lang: ko
order: 0
featured: true
sourceLabel: "Skill 릴리스 v8.0.0"
sourceUrl: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
sourceLinks:
  - label: "Skill 릴리스 v8.0.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
  - label: "Skill 릴리스 v8.0.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.1"
  - label: "Skill 릴리스 v8.0.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.6"
  - label: "Skill 릴리스 v8.1.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.0"
  - label: "Skill 릴리스 v8.1.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.1"
  - label: "Skill 릴리스 v8.1.2"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.2"
  - label: "Skill 릴리스 v8.1.3"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.3"
  - label: "Skill 릴리스 v8.1.4"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.4"
  - label: "Skill 릴리스 v8.1.5"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.5"
  - label: "Skill 릴리스 v8.1.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.6"
  - label: "Skill 릴리스 v8.1.7"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.7"
  - label: "Skill 릴리스 v8.1.8"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.8"
  - label: "Skill 릴리스 v8.2.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.2.0"
  - label: "LOOP_ENGINEERING.md (v8 규범)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/spec/LOOP_ENGINEERING.md"
  - label: "사양 리더의 Loop engineering"
    url: "https://deepworkplan.com/spec/loop-engineering"
  - label: "plan-contract/v8 스키마"
    url: "https://deepworkplan.com/schema/plan-contract/v8.json"
  - label: "journal-event/v8 스키마"
    url: "https://deepworkplan.com/schema/journal-event/v8.json"
  - label: "plan-snapshot/v8 스키마"
    url: "https://deepworkplan.com/schema/plan-snapshot/v8.json"
  - label: "계획 대기열 작성기 (shared/queue.py)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/shared/queue.py"
  - label: "Skill 릴리스 v7.11.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.11.0"
  - label: "Skill 릴리스 v7.12.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.12.0"
  - label: "Skill 릴리스 v7.12.2"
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

Deep Work Plan v8은 spec-first 개발, 에이전트 harness로서의 저장소, Loop engineering, 측정된 효율이라는 네 가지 아이디어를 결합합니다. 작업 문장은 “Spec-first, loop-closed: 저장소가 harness이며 계획은 완료될 때까지 스스로 진행됩니다.”입니다.

## 네 가지 기둥

1. **Spec-first.** 계획과 명세는 명시적인 승인 기준과 검증 관문을 갖춘 지속 가능한 기준 정보입니다.
2. **저장소가 harness입니다.** 컨텍스트, 도구, 제어 규칙, 재개 가능한 상태를 코드와 함께 두어 서로 다른 에이전트가 같은 저장소에서 작업할 수 있습니다.
3. **Loop engineering.** 승인된 계획은 기록된 수명 주기를 따라 완료될 때까지 진행할 수 있습니다.
4. **측정된 효율.** 효율은 플로우당 지시 바이트로 표시하고 공개된 측정 경로를 제공합니다. 토큰 비율을 추정하지 않습니다.

## Loop engineering의 의미

계획은 리드와 순서가 정해진 승계자를 등록합니다. 사람이 선택 사항인 Herdr daemon을 `herdr-peers autopilot --loop`로 시작합니다. 알림은 새 권한을 부여하지 않고 리드에게 계속 진행하라고 요청합니다. 리드가 떠나면 루프는 등록된 승계자에게 인계를 요청할 수 있습니다. 계획 이벤트는 패키지의 Dailybot 알림기로 전달될 수 있으며 fleet 화면은 활성화된 머신의 에이전트와 계획을 보여 줍니다. daemon 시작은 사람이 담당하며 Herdr addon은 선택 사항입니다.

## 메커니즘을 제공하는 릴리스

패키지 v7.11.0의 강화와 v7.12.x의 계획 등록 및 알림 릴리스가 계획 측 메커니즘을 제공합니다. herdr-peers v1.3.x는 루프, 보고, fleet 화면을 추가하고 v2.0.0은 protocol 2 brain과 큐 소비자를 추가합니다. coding-agents-kit v1.3.0은 pick-v2 실행 계약을 제공하고 v1.4.0은 검증된 업데이트 도구를 추가합니다. herdr-peers v2.1.0은 v8 구조화 blocker를 읽고 coding-agents-kit v1.5.0은 보고된 토큰만 계측합니다. 패키지 8.0.0 addon 설명자는 herdr-peers v2.1.0, coding-agents-kit v1.5.0, devcontainer-kit v1.3.0을 고정합니다. 태그가 붙은 릴리스는 위에 링크되어 있습니다. 이 선택 addon 없이도 패키지를 사용할 수 있습니다.

## v8 계약

릴리스 8.0.0은 DWP 표준 8.0.0을 구현합니다. 새 계획은 `plan-contract/v8`로 생성합니다. v7, v6, v5 계획은 기록된 세대를 유지하며 명시적인 `refine migrate`로만 이전합니다. v8 계획은 `plan-manifest/v7` 계열을 유지하고 기존 계획을 위해 `journal-event/v7`을 계속 지원합니다. 규범 문서는 `LOOP_ENGINEERING.md`이며 공개된 스키마 세 개가 함께 제공됩니다.

- **`autonomy` 블록.** 계획의 루프 권한을 기록하는 `plan-contract/v8`의 선택적이고 닫힌 블록입니다. `stall_budget`(1–10, 기본값 3), `promptable` pane(기본값: 리드만), `notify` 대상(기본값: 없음), `brain`(기본값: `false`), `queue`(`prompt-lead`, `launch`, `none`; 기본값 `none`)를 기록합니다. 블록이 없으면 모든 기본값이 적용되고 사람은 계속 해결 담당자입니다.
- **구조화 blocker.** blocker는 `journal-event/v8`의 `blocker` 이벤트이며 ledger helper를 통해서만 생성 및 해결됩니다. 작업, 이유, 한 줄의 `needs`, 필수 C1–C7 분류, 선택 resolver를 포함합니다. C1, C2, C5, C6에는 `resolver: lead`를 허용하지 않습니다. 루프는 계획이 직접 `resolver: lead`로 표시한 blocker만 리드에게 해결을 요청합니다. `state.json`은 활성 blocker와 파생된 `blocked` 상태를 담는 `plan-snapshot/v8`이 됩니다. `PROGRESS.md`는 목표, 현재 작업, 다음 행동, 필요 사항의 네 줄 헤더로 시작합니다.
- **계획 큐.** `.dwp/queue.json`(`dwp-queue-v1`)은 패키지의 `shared/queue.py` 또는 사람만 씁니다. 승인 시 `create`가 계획을 추가하고 Herdr daemon은 큐를 읽기만 합니다. 큐에는 최대 64개 계획을 담고, 계획이 `parallel: true`를 설정하지 않으면 저장소마다 한 번에 하나씩 실행합니다. 손상된 큐도 수명 주기를 중단시키지 않습니다.

## 릴리스 8.1.0: 호스트 루프

릴리스 8.1.0은 추가 변경입니다. 이제 계획은 agent 하나의 자체 루프 안에서 완료까지 실행됩니다: Claude Code `/loop`, Codex `/goal`, 또는 `shared/loop.sh`를 통한 어떤 헤드리스 CLI든(`claude -p`, `codex exec`, `gemini -p`, `cursor-agent -p`, `ak run`). 매 턴 다음 행동 단계(`dwp-next-action/v1`)를 실행하며, 이 단계는 정확히 하나의 행동을 지정하고 `loop: continue` 또는 `loop: stop`으로 끝납니다. 정체 규칙은 제자리에서 맴도는 대신 blocker를 기록합니다. daemon은 `dwp-plan-status/v1`을 통해 계획을 읽고, `plan-contract/v8`에는 선택적 `tasks[].routing`, `autonomy.appointment`, `autonomy.successor_kinds`가 추가됩니다. 측정된 것: 작업 두 개짜리 계획이 `loop.sh`를 통해 `claude -p`로는 34 s에, `codex exec`으로는 2 min 25 s에 완료까지 실행되었습니다. 대화형 `/loop`와 `/goal` 세션은 측정되지 않았습니다. addon 설명자는 herdr-peers v2.4.0, coding-agents-kit v1.6.0, devcontainer-kit v1.4.4, deepworkplan-vim v1.1.1, AI Diff Reviewer v3.4.0, Dailybot v3.25.1을 고정합니다.

## 릴리스 8.1.1: 무인 루프 수정

릴리스 8.1.1은 루프 표면에 대한 독립 감사에서 나온 패치입니다. v8 계획은 보호된 마무리가 남아 있는 동안 더 이상 완료로 읽히지 않습니다. `plan_status`와 `next_action`은 완료 검사 하나를 공유합니다. 정체는 이제 진전 지문으로 측정되며, 이 지문은 `dwp-next-action/v1`의 추가 필드인 `progress`로 노출되므로, 거부와 실패한 gate 실행이 더 이상 진전처럼 보이지 않습니다. Herdr 밖에서는 `loop.sh` 실행마다 세션 식별자를 부여받아 다음 실행이 인계를 수락할 수 있고, 루프의 유휴 예산은 계획의 `autonomy.stall_budget`을 기본값으로 합니다. 완료까지 도달한 헤드리스 실행은 `claude -p`, `codex exec`, `cursor-agent -p`, `ak run claude --pick`, Antigravity의 `agy -p`로 검증되었습니다. Gemini CLI 실행은 테스트 계정이 로그인할 수 없었기 때문에 주장되지 않습니다. agent 작성은 더 이상 추상 티어를 agent의 `model:`로 기록하지 않으며, verify는 그렇게 하는 agent에 대해 경고합니다. AI Diff Reviewer 설명자는 v3.4.1로 옮겨갑니다. 릴리스 8.1.2는 Dailybot 설명자만 바꾸며, 이 설명자는 같은 인터페이스와 18개 기능을 유지한 채 v3.25.2로 옮겨갑니다. 릴리스 8.1.3은 다음 행동 단계가 완료의 needs에서 한 번도 평가되지 않았거나 작업이 시작되기 전에 평가된 불변 조건을 지목하게 하고, 스케줄러의 준비 검사는 작업의 순위만 매기며 멈추는 지점은 authorize와 complete라고 명시합니다. 인터페이스 변경은 없습니다. 릴리스 8.1.4는 열려 있는 위임 각각을 남아 있는 마무리의 별도 항목으로 세고, 모든 addon 설명자를 이번 릴리스 웨이브의 최종 릴리스로 옮깁니다. 대상은 herdr-peers v2.4.2, coding-agents-kit v1.6.1, devcontainer-kit v1.5.0, deepworkplan-vim v1.1.2입니다. 8.1.5는 addon 설명자를 후속 패치로 옮깁니다. 대상은 coding-agents-kit v1.6.2, devcontainer-kit v1.5.1, deepworkplan-vim v1.1.4, Dailybot v3.25.6, AI Diff Reviewer v3.4.4입니다.

## 릴리스 8.1.6: 검증 공백 해소

릴리스 8.1.6은 검증 공백을 해소합니다. `ledger.py gate`는 작업의 `gate_intent`가 해당 기준에 선언한 검사에 대해서만 관찰된 증거를 기록하며, 비교는 셸 단어 단위로 합니다. 그 밖의 명령은 거부되고 아무것도 기록되지 않으며, 그런 실행을 이미 담고 있는 저널은 적합성 검사에서 실패합니다. v8 계획은 Final Review가 남아 있는 동안 결코 완료로 보고되지 않습니다. next-action 단계의 `done`에는 추가 필드 `final_review`(`owed` 또는 `recorded`)가 들어가며, 리뷰가 남아 있는 동안 `loop.sh`는 계획을 완료로 보고하는 대신 Final Review 프롬프트로 에이전트를 한 번 실행하고 종료 코드 7로 끝납니다. 이 출력을 `dwp-next-action/v1` 스키마의 이전 사본으로 검증하는 소비자는 그 사본을 갱신해야 합니다. v8 계약의 `materialize`에는 요청 원문인 `analysis_results/HUMAN_NOTE.md`가 필요하며, 안내형 리뷰는 materialize 전에 정의됩니다. 이식성 주장은 에이전트별 증거 수준을 밝히고, 릴리스 자동화는 `--force`를 거부하는 skills CLI 1.11.0으로 설치합니다. 릴리스 8.1.7은 애드온 디스크립터를 coding-agents-kit v1.7.0, devcontainer-kit v1.5.2, Dailybot v3.25.7로 옮깁니다. 릴리스 8.1.8은 디스크립터의 고정 버전만 바꿉니다: herdr-peers v2.4.3, AI Diff Reviewer v3.4.5, coding-agents-kit v1.7.1, devcontainer-kit v1.5.3.

## 릴리스 8.2.0: 이미지와 오디오, 그리고 새 에디터

릴리스 8.2.0은 네 가지 애드온 제품의 새 릴리스를 지원하며, 계약이나 스키마 변경은 없습니다. 디스크립터는 coding-agents-kit v1.8.0, herdr-peers v2.6.0, deepworkplan-vim v2.0.1, devcontainer-kit v1.6.0을 고정합니다.

- **계획 안의 이미지와 오디오.** 만들 파일을 지정한 작업은 `ak image`나 `ak audio`로 Codex 계정이 파일을 생성하게 하거나, Herdr를 통해 피어 에이전트에게 요청할 수 있습니다. 계획의 `agent_delegation` 부여와 ChatGPT로 로그인한 Codex 계정이 필요하며, 오디오에는 Sound 플러그인도 필요합니다. 키트는 파일이 온전한지를 검사할 뿐, 보기에 또는 듣기에 알맞은지는 검사하지 않습니다.
- **후속 턴.** 작업이 아직 열려 있는 동안 리드는 `ak run --resume`으로 같은 worktree에서 헤드리스 위임 대상에게 수정 사항을 보낼 수 있습니다.
- **DeepWorkPlan Vim 2**는 에이전트가 바꾼 내용을 검토하는 새 에디터로, MIT 라이선스이며 플러그인이 없습니다. 계획 브라우저, 레인 뷰, Markdown 미리보기가 없으므로 에이전트는 명시적인 동의를 받은 뒤에만 설치된 버전 1을 업그레이드합니다.
- **Windows.** herdr-peers 헬퍼와 autopilot이 Windows에서 네이티브로 실행됩니다.
- **더 분명한 경고.** 설치된 `vim` 또는 `devcontainer` 제품의 인터페이스를 pack이 지원하지 않으면 이제 해당 경고를 표시합니다. 이전에는 아무런 알림이 없었습니다.

v7의 마지막 릴리스는 **7.12.2**였습니다.

설치된 skill 릴리스: **8.2.0**.
