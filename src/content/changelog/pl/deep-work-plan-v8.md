---
title: "DWP v8: spec-first i zamknięta pętla"
description: "Deep Work Plan v8 łączy plany spec-first, repozytorium jako harness, Loop engineering i mierzoną wydajność; pętla kończy zatwierdzone plany."
date: 2026-11-16
version: "v8 · Loop engineering"
kind: release
lang: pl
order: 0
featured: true
sourceLabel: "Wydanie skilla v8.0.0"
sourceUrl: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
sourceLinks:
  - label: "Wydanie skilla v8.0.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
  - label: "Wydanie skilla v8.0.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.1"
  - label: "Wydanie skilla v8.0.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.6"
  - label: "Wydanie skilla v8.1.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.0"
  - label: "Wydanie skilla v8.1.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.1"
  - label: "Wydanie skilla v8.1.2"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.2"
  - label: "Wydanie skilla v8.1.3"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.3"
  - label: "Wydanie skilla v8.1.4"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.4"
  - label: "Wydanie skilla v8.1.5"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.5"
  - label: "Wydanie skilla v8.1.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.6"
  - label: "Wydanie skilla v8.1.7"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.7"
  - label: "Wydanie skilla v8.1.8"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.8"
  - label: "Wydanie skilla v8.2.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.2.0"
  - label: "LOOP_ENGINEERING.md (normatywny, v8)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/spec/LOOP_ENGINEERING.md"
  - label: "Loop engineering w czytniku specyfikacji"
    url: "https://deepworkplan.com/spec/loop-engineering"
  - label: "Schemat plan-contract/v8"
    url: "https://deepworkplan.com/schema/plan-contract/v8.json"
  - label: "Schemat journal-event/v8"
    url: "https://deepworkplan.com/schema/journal-event/v8.json"
  - label: "Schemat plan-snapshot/v8"
    url: "https://deepworkplan.com/schema/plan-snapshot/v8.json"
  - label: "Zapis kolejki planów (shared/queue.py)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/shared/queue.py"
  - label: "Wydanie skilla v7.11.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.11.0"
  - label: "Wydanie skilla v7.12.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.12.0"
  - label: "Wydanie skilla v7.12.2"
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

Deep Work Plan v8 łączy cztery idee: rozwój spec-first, repozytorium jako harness agenta, Loop engineering i mierzoną wydajność. Zdanie robocze brzmi: „Spec-first, loop-closed: repozytorium jest harness, a plan sam działa aż do zakończenia”.

## Cztery filary

1. **Spec-first.** Plan i jego specyfikacja są trwałym źródłem prawdy z jawnymi kryteriami akceptacji i bramkami walidacji.
2. **Repozytorium jest harness.** Kontekst, narzędzia, reguły kontroli i stan wznowienia znajdują się przy kodzie, aby różni agenci pracowali na tym samym repozytorium.
3. **Loop engineering.** Zatwierdzony plan może przejść zapisany cykl życia aż do ukończenia.
4. **Mierzona wydajność.** Wydajność podaje się w bajtach instrukcji na przepływ wraz z opublikowaną ścieżką pomiaru; nie wylicza się procentów tokenów.

## Znaczenie Loop engineering

Plan rejestruje lidera i uporządkowanych następców. Człowiek uruchamia opcjonalny daemon Herdr poleceniem `herdr-peers autopilot --loop`; ponaglenia proszą lidera o kontynuację bez nadawania nowych uprawnień. Gdy lider jest nieobecny, pętla może poprosić wymienionego następcę o przejęcie roli. Zdarzenia planu mogą trafiać do powiadamiacza Dailybot pakietu, a widok fleet pokazuje agentów i plany na włączonych maszynach. Za uruchomienie daemona odpowiada człowiek, a addon Herdr jest opcjonalny.

## Wydania zawierające mechanizmy

Utwardzenie pakietu v7.11.0 oraz rejestracja planów i powiadomienia z wydań v7.12.x zapewniają mechanizmy po stronie planu. herdr-peers v1.3.x dodaje pętlę, raporty i widok fleet; v2.0.0 dodaje brain protokołu 2 i konsumenta kolejki. coding-agents-kit v1.3.0 dostarcza kontrakt uruchamiania pick-v2, a v1.4.0 zweryfikowany aktualizator. herdr-peers v2.1.0 odczytuje ustrukturyzowane blokery v8, a coding-agents-kit v1.5.0 mierzy wyłącznie zgłoszone tokeny. Deskryptory addonów pakietu 8.0.0 przypinają herdr-peers v2.1.0, coding-agents-kit v1.5.0 i devcontainer-kit v1.3.0. Wydania z tagami są podlinkowane powyżej. Pakiet działa bez tych opcjonalnych addonów.

## Kontrakt v8

Wydanie 8.0.0 wdraża standard DWP 8.0.0. Nowe plany powstają na `plan-contract/v8`; plany v7, v6 i v5 zachowują zapisaną generację i są migrowane wyłącznie przez jawne `refine migrate`. Plany v8 zachowują linię `plan-manifest/v7`, a `journal-event/v7` nadal jest obsługiwany dla istniejących planów. Źródłem normatywnym jest `LOOP_ENGINEERING.md` oraz trzy opublikowane schematy.

- **Blok `autonomy`.** Opcjonalny, zamknięty blok w `plan-contract/v8`, który zapisuje uprawnienia pętli planu: `stall_budget` (1–10, domyślnie 3), panele `promptable` (domyślnie tylko lider), cele `notify` (domyślnie brak), `brain` (domyślnie `false`) oraz `queue` (`prompt-lead`, `launch` lub `none`, domyślnie `none`). Bez bloku obowiązują wszystkie wartości domyślne, a rozwiązywanie pozostaje po stronie człowieka.
- **Ustrukturyzowane blokery.** Bloker to zdarzenie `blocker` z `journal-event/v8`, tworzone i rozwiązywane wyłącznie przez helper ledger. Zawiera zadanie, przyczynę, jedną linię `needs`, wymaganą klasę C1–C7 i opcjonalny resolver. `resolver: lead` jest odrzucany dla C1, C2, C5 i C6; pętla prosi lidera o rozwiązanie tylko blokera oznaczonego przez sam plan jako `resolver: lead`. `state.json` staje się `plan-snapshot/v8` z aktywnym blokerem i wyprowadzonym stanem `blocked`; `PROGRESS.md` zaczyna się czterowierszowym nagłówkiem: cel, bieżące zadanie, następne działanie i potrzeby.
- **Kolejka planów.** `.dwp/queue.json` (`dwp-queue-v1`) może zapisywać wyłącznie `shared/queue.py` pakietu lub człowiek; po zatwierdzeniu `create` dodaje plan, a daemon Herdr tylko odczytuje kolejkę. Mieści maksymalnie 64 plany i uruchamia po jednym na repozytorium, chyba że plan ustawi `parallel: true`. Uszkodzona kolejka nie przerywa cyklu życia.

## Wydanie 8.1.0: pętle hosta

Wydanie 8.1.0 jest addytywne. Plan wykonuje się teraz do końca wewnątrz własnej pętli jednego agenta: w Claude Code `/loop`, w Codex `/goal` lub w dowolnym headless CLI przez `shared/loop.sh` (`claude -p`, `codex exec`, `gemini -p`, `cursor-agent -p`, `ak run`). Każda tura wykonuje krok następnej akcji (`dwp-next-action/v1`), który wskazuje dokładnie jedną akcję i kończy się `loop: continue` lub `loop: stop`; reguła utknięcia zapisuje bloker zamiast kręcić się w koło. Demon czyta plany przez `dwp-plan-status/v1`, a `plan-contract/v8` zyskuje opcjonalne `tasks[].routing`, `autonomy.appointment` i `autonomy.successor_kinds`. Zmierzono: plan z dwoma zadaniami doszedł do końca przez `loop.sh` z `claude -p` w 34 s i z `codex exec` w 2 min 25 s; sesji interaktywnych `/loop` i `/goal` nie mierzono. Deskryptory addonów przypinają herdr-peers v2.4.0, coding-agents-kit v1.6.0, devcontainer-kit v1.4.4, deepworkplan-vim v1.1.1, AI Diff Reviewer v3.4.0 i Dailybot v3.25.1.

## Wydanie 8.1.1: poprawki pętli bez nadzoru

Wydanie 8.1.1 to poprawka wynikająca z niezależnego audytu powierzchni pętli. Plan v8 nie odczytuje się już jako ukończony, dopóki jego strzeżone zamknięcie jeszcze nie nastąpiło; `plan_status` i `next_action` korzystają z jednego wspólnego sprawdzenia ukończenia. Utknięcie jest teraz mierzone odciskiem postępu, udostępnianym jako addytywne pole `progress` w `dwp-next-action/v1`, więc odmowy i nieudane przebiegi bramek nie wyglądają już jak postęp. Poza Herdr każdy przebieg `loop.sh` otrzymuje tożsamość sesji, dzięki czemu następny przebieg może przyjąć przekazanie, a budżet bezczynności pętli przyjmuje domyślnie wartość `autonomy.stall_budget` planu. Przebiegi headless do końca zweryfikowano z `claude -p`, `codex exec`, `cursor-agent -p`, `ak run claude --pick` i `agy -p` w Antigravity; przebiegu z CLI Geminia nie deklaruje się, ponieważ konto testowe nie mogło się zalogować. Tworzenie agentów nie zapisuje już warstwy abstrakcyjnej jako `model:` agenta, a verify ostrzega w przypadku agenta, który ją ma. Deskryptor AI Diff Reviewer przechodzi do v3.4.1. Wydanie 8.1.2 zmienia jedynie deskryptor Dailybot, który przechodzi do v3.25.2 z niezmienionym interfejsem i 18 możliwościami. Wydanie 8.1.3 sprawia, że krok następnej akcji wskazuje w potrzebach ukończenia niezmiennik, którego nigdy nie oceniono lub oceniono przed rozpoczęciem zadania, oraz określa, że sprawdzenie gotowości w harmonogramie jedynie porządkuje zadania, a punktami zatrzymania są authorize i complete; bez zmian interfejsu. Wydanie 8.1.4 liczy każde otwarte delegowanie jako osobną pozycję zaległego zamknięcia i przenosi wszystkie deskryptory addonów do końcowych wydań fali: herdr-peers v2.4.2, coding-agents-kit v1.6.1, devcontainer-kit v1.5.0 i deepworkplan-vim v1.1.2. 8.1.5 przenosi deskryptory addonów do kolejnych poprawek: coding-agents-kit v1.6.2, devcontainer-kit v1.5.1, deepworkplan-vim v1.1.4, Dailybot v3.25.6 i AI Diff Reviewer v3.4.4.

## Wydanie 8.1.6: zamknięte luki weryfikacji

Wydanie 8.1.6 zamyka luki weryfikacji. `ledger.py gate` zapisuje zaobserwowane dowody tylko dla sprawdzenia, które `gate_intent` zadania deklaruje dla kryterium, porównywanego jako słowa powłoki; każde inne polecenie jest odrzucane i nic nie zostaje zapisane, a kontrola zgodności nie przechodzi dla dziennika, który zawiera już takie uruchomienie. Plan v8 nigdy nie jest zgłaszany jako ukończony, dopóki jego Final Review pozostaje zaległy: `done` kroku następnej akcji zawiera addytywne pole `final_review` (`owed` lub `recorded`), a dopóki przegląd jest zaległy, `loop.sh` raz uruchamia agenta z promptem Final Review i kończy się kodem 7 zamiast zgłosić ukończenie planu. Konsument, który waliduje to wyjście względem wcześniejszej kopii schematu `dwp-next-action/v1`, musi odświeżyć tę kopię. `materialize` kontraktu v8 wymaga `analysis_results/HUMAN_NOTE.md`, czyli dosłownej prośby, a przegląd prowadzony jest zdefiniowany przed materializacją. Deklaracje przenośności podają poziom dowodów dla każdego agenta, a automatyzacja wydań instaluje pakiet za pomocą skills CLI 1.11.0, które odrzuca `--force`. Wydanie 8.1.7 przenosi deskryptory addonów na coding-agents-kit v1.7.0, devcontainer-kit v1.5.2 i Dailybot v3.25.7. Wydanie 8.1.8 zmienia wyłącznie przypięte wersje w deskryptorach: herdr-peers v2.4.3, AI Diff Reviewer v3.4.5, coding-agents-kit v1.7.1 i devcontainer-kit v1.5.3.

## Wydanie 8.2.0: obrazy i dźwięk oraz nowy edytor

Wydanie 8.2.0 obsługuje nowe wydania czterech produktów addonów; żaden kontrakt ani schemat się nie zmienia. Deskryptory przypinają coding-agents-kit v1.8.0, herdr-peers v2.6.0, deepworkplan-vim v2.0.1 i devcontainer-kit v1.6.0.

- **Obrazy i dźwięk w planie.** Zadanie, które wymienia pliki do wytworzenia, może zlecić ich wygenerowanie kontu Codex przez `ak image` lub `ak audio` albo poprosić o nie równorzędnego agenta przez Herdr. Wymaga to uprawnienia `agent_delegation` w planie i konta Codex zalogowanego przez ChatGPT; dźwięk wymaga dodatkowo wtyczki Sound. Kit sprawdza, czy plik jest kompletny, a nie czy dobrze wygląda lub brzmi.
- **Kolejne tury.** Dopóki zadanie jest jeszcze otwarte, prowadzący może wysłać poprawkę do delegata headless przez `ak run --resume`, w tym samym worktree.
- **DeepWorkPlan Vim 2** to nowy edytor do przeglądu tego, co zmienili agenci, na licencji MIT i bez wtyczek. Nie ma przeglądarki planów, widoku torów ani podglądu Markdown, więc agent aktualizuje instalację wersji 1 dopiero po wyraźnym „tak”.
- **Windows.** Helper herdr-peers i jego autopilot działają tam natywnie.
- **Czytelniejsze ostrzeżenie.** Zainstalowany produkt `vim` lub `devcontainer`, którego interfejsu pack nie obsługuje, wyświetla teraz swoje ostrzeżenie; wcześniej milczał.

Ostatnim wydaniem v7 było **7.12.2**.

Zainstalowane wydanie skilla: **8.2.0**.
