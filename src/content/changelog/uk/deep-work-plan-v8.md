---
title: "DWP v8: spec-first і замкнений цикл"
description: "Deep Work Plan v8 поєднує плани spec-first, репозиторій як harness, Loop engineering і виміряну ефективність; цикл завершує схвалені плани."
date: 2026-11-16
version: "v8 · Loop engineering"
kind: release
lang: uk
order: 0
featured: true
sourceLabel: "Реліз skill v8.0.0"
sourceUrl: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
sourceLinks:
  - label: "Реліз skill v8.0.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
  - label: "Реліз skill v8.0.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.1"
  - label: "Реліз skill v8.0.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.6"
  - label: "Реліз skill v8.1.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.0"
  - label: "Реліз skill v8.1.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.1"
  - label: "Реліз skill v8.1.2"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.2"
  - label: "Реліз skill v8.1.3"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.3"
  - label: "Реліз skill v8.1.4"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.4"
  - label: "Реліз skill v8.1.5"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.5"
  - label: "Реліз skill v8.1.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.6"
  - label: "Реліз skill v8.1.7"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.7"
  - label: "Реліз skill v8.1.8"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.8"
  - label: "Реліз skill v8.2.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.2.0"
  - label: "LOOP_ENGINEERING.md (нормативний документ v8)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/spec/LOOP_ENGINEERING.md"
  - label: "Loop engineering у переглядачі специфікації"
    url: "https://deepworkplan.com/spec/loop-engineering"
  - label: "Схема plan-contract/v8"
    url: "https://deepworkplan.com/schema/plan-contract/v8.json"
  - label: "Схема journal-event/v8"
    url: "https://deepworkplan.com/schema/journal-event/v8.json"
  - label: "Схема plan-snapshot/v8"
    url: "https://deepworkplan.com/schema/plan-snapshot/v8.json"
  - label: "Запис черги планів (shared/queue.py)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/shared/queue.py"
  - label: "Реліз skill v7.11.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.11.0"
  - label: "Реліз skill v7.12.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.12.0"
  - label: "Реліз skill v7.12.2"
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

Deep Work Plan v8 поєднує чотири ідеї: розробку spec-first, репозиторій як harness агента, Loop engineering і виміряну ефективність. Робоче речення: «Spec-first, loop-closed: репозиторій є harness, а план сам виконується до завершення».

## Чотири засади

1. **Spec-first.** План і його специфікація — довговічне джерело істини з чіткими критеріями приймання та перевірками.
2. **Репозиторій є harness.** Контекст, інструменти, правила керування та стан відновлення зберігаються поруч із кодом, щоб різні агенти працювали в одному репозиторії.
3. **Loop engineering.** Схвалений план може пройти записаний життєвий цикл до завершення.
4. **Виміряна ефективність.** Ефективність подається в байтах інструкцій на потік із опублікованим шляхом вимірювання; відсотки токенів не виводяться.

## Що означає Loop engineering

План реєструє керівника й упорядкованих наступників. Людина запускає необов’язковий daemon Herdr командою `herdr-peers autopilot --loop`; нагадування просять керівника продовжити, не надаючи нових повноважень. Якщо керівник недоступний, цикл може попросити зазначеного наступника перебрати роль. Події плану можуть надходити до сповіщувача Dailybot пакета, а мапа fleet показує агентів і плани на ввімкнених машинах. Daemon запускає людина; addon Herdr необов’язковий.

## Релізи з механізмами

Посилення пакета v7.11.0 і релізи v7.12.x з реєстрацією планів та сповіщеннями забезпечують механізми плану. herdr-peers v1.3.x додає цикл, звіти й мапу fleet; v2.0.0 додає brain протоколу 2 і споживач черги. coding-agents-kit v1.3.0 надає контракт запуску pick-v2, а v1.4.0 — перевірений оновлювач. herdr-peers v2.1.0 читає структуровані blocker v8, а coding-agents-kit v1.5.0 вимірює лише повідомлені токени. Дескриптори addon пакета 8.0.0 фіксують herdr-peers v2.1.0, coding-agents-kit v1.5.0 і devcontainer-kit v1.3.0. Посилання на релізи з тегами наведені вище. Пакет працює і без цих необов’язкових addon.

## Контракт v8

Реліз 8.0.0 реалізує стандарт DWP 8.0.0. Нові плани створюються за `plan-contract/v8`; плани v7, v6 і v5 зберігають записане покоління та переходять лише через явну міграцію `refine migrate`. Плани v8 зберігають лінію `plan-manifest/v7`, а `journal-event/v7` і далі підтримується для наявних планів. Нормативне джерело — `LOOP_ENGINEERING.md` і три опубліковані схеми.

- **Блок `autonomy`.** Необов’язковий закритий блок `plan-contract/v8`, що реєструє повноваження циклу плану: `stall_budget` (1–10, типово 3), панелі `promptable` (типово лише керівник), цілі `notify` (типово немає), `brain` (типово `false`) і `queue` (`prompt-lead`, `launch` або `none`, типово `none`). За відсутності блоку застосовуються всі типові значення, а вирішення залишається за людиною.
- **Структуровані blocker.** Blocker — це подія `blocker` з `journal-event/v8`, яку створюють і вирішують лише через helper ledger. Вона містить завдання, причину, один рядок `needs`, обов’язковий клас C1–C7 і необов’язковий resolver. `resolver: lead` відхиляється для C1, C2, C5 і C6; цикл просить керівника вирішити лише blocker, який сам план позначив як `resolver: lead`. `state.json` стає `plan-snapshot/v8` з активним blocker і похідним станом `blocked`; `PROGRESS.md` починається із заголовка на чотири рядки: мета, поточне завдання, наступна дія та потреби.
- **Черга планів.** `.dwp/queue.json` (`dwp-queue-v1`) може записувати лише `shared/queue.py` пакета або людина; після схвалення `create` додає план, а daemon Herdr тільки читає чергу. Черга вміщує до 64 планів і запускає по одному плану на репозиторій, якщо план не задає `parallel: true`. Пошкоджена черга не перериває життєвий цикл.

## Реліз 8.1.0: цикли хоста

Реліз 8.1.0 лише доповнює. Тепер план виконується до завершення всередині власного циклу одного агента: Claude Code `/loop`, Codex `/goal` або будь-який headless CLI через `shared/loop.sh` (`claude -p`, `codex exec`, `gemini -p`, `cursor-agent -p`, `ak run`). Кожен хід виконує крок наступної дії (`dwp-next-action/v1`), який називає рівно одну дію й завершується `loop: continue` або `loop: stop`; правило застрягання записує blocker замість того щоб крутитися на місці. Daemon читає плани через `dwp-plan-status/v1`, а `plan-contract/v8` отримує необов’язкові `tasks[].routing`, `autonomy.appointment` і `autonomy.successor_kinds`. Виміряно: план із двох завдань дійшов до завершення через `loop.sh` із `claude -p` за 34 s і з `codex exec` за 2 min 25 s; інтерактивні сесії `/loop` і `/goal` не вимірювалися. Дескриптори addon фіксують herdr-peers v2.4.0, coding-agents-kit v1.6.0, devcontainer-kit v1.4.4, deepworkplan-vim v1.1.1, AI Diff Reviewer v3.4.0 і Dailybot v3.25.1.

## Реліз 8.1.1: виправлення циклу без участі людини

Реліз 8.1.1 — це патч за результатами незалежного аудиту поверхонь циклу. План v8 більше не читається як завершений, доки його захищене закриття ще не виконано; `plan_status` і `next_action` використовують одну спільну перевірку завершення. Застрягання тепер вимірюється за відбитком поступу, який виводиться в аддитивному полі `progress` звіту `dwp-next-action/v1`, тому відмови та невдалі запуски gate більше не виглядають як поступ. Поза Herdr кожен запуск `loop.sh` отримує ідентичність сесії, щоб наступний запуск міг прийняти передавання роботи, а бюджет бездіяльності циклу за замовчуванням береться з `autonomy.stall_budget` плану. Запуски headless до завершення перевірені з `claude -p`, `codex exec`, `cursor-agent -p`, `ak run claude --pick` і `agy -p` від Antigravity; запуск Gemini CLI не заявляється, тому що тестовий обліковий запис не зміг увійти. Авторинг агентів більше не записує абстрактний рівень як `model:` агента, а verify попереджає про агента, в якого це зроблено. Дескриптор AI Diff Reviewer переходить на v3.4.1. Реліз 8.1.2 змінює лише дескриптор Dailybot, який переходить на v3.25.2 з тим самим інтерфейсом і 18 можливостями. Реліз 8.1.3 змушує крок наступної дії називати в needs завершення інваріант, який жодного разу не перевірявся або перевірявся до початку завдання, і уточнює, що перевірка готовності в планувальнику лише ранжує завдання, а точками зупинки є authorize і complete; інтерфейси не змінюються. Реліз 8.1.4 рахує кожне відкрите делегування окремим пунктом ще не виконаного закриття й переводить усі дескриптори addon на фінальні релізи хвилі: herdr-peers v2.4.2, coding-agents-kit v1.6.1, devcontainer-kit v1.5.0 і deepworkplan-vim v1.1.2. 8.1.5 переводить дескриптори addon на подальші патчі: coding-agents-kit v1.6.2, devcontainer-kit v1.5.1, deepworkplan-vim v1.1.4, Dailybot v3.25.6 і AI Diff Reviewer v3.4.4.

## Реліз 8.1.6: закрито прогалини перевірки

Реліз 8.1.6 закриває прогалини перевірки. `ledger.py gate` записує спостережені докази лише для перевірки, яку `gate_intent` завдання оголошує для критерію, у порівнянні за словами оболонки; будь-яка інша команда відхиляється, і нічого не записується, а перевірка відповідності не проходить для журналу, що вже містить такий запуск. План v8 ніколи не вважається завершеним, поки його Final Review не виконано: `done` кроку наступної дії містить адитивне поле `final_review` (`owed` або `recorded`), і поки рев’ю не виконано, `loop.sh` один раз запускає агента з промптом Final Review і завершується з кодом 7 замість того, щоб повідомити про завершення плану. Споживач, який перевіряє цей вивід за ранішою копією схеми `dwp-next-action/v1`, має оновити цю копію. `materialize` для контракту v8 вимагає `analysis_results/HUMAN_NOTE.md` — дослівного запиту, а кероване рев’ю визначено до матеріалізації. Твердження про переносимість зазначають рівень доказовості для кожного агента, а автоматизація релізів встановлює пакет через skills CLI 1.11.0, яка відхиляє `--force`. Реліз 8.1.7 переводить дескриптори аддонів на coding-agents-kit v1.7.0, devcontainer-kit v1.5.2 і Dailybot v3.25.7. Реліз 8.1.8 змінює лише закріплені версії в дескрипторах: herdr-peers v2.4.3, AI Diff Reviewer v3.4.5, coding-agents-kit v1.7.1 і devcontainer-kit v1.5.3.

## Реліз 8.2.0: зображення та аудіо і новий редактор

Реліз 8.2.0 підтримує нові релізи чотирьох продуктів-аддонів; ні контракти, ні схеми не змінюються. Дескриптори закріплюють coding-agents-kit v1.8.0, herdr-peers v2.6.0, deepworkplan-vim v2.0.1 і devcontainer-kit v1.6.0.

- **Зображення та аудіо в плані.** Завдання, у якому названо потрібні файли, може доручити їх генерацію обліковому запису Codex через `ak image` або `ak audio` чи попросити про це peer-агента через Herdr. Для цього потрібні дозвіл `agent_delegation` у плані й обліковий запис Codex із входом через ChatGPT; для аудіо потрібен ще плагін Sound. Kit перевіряє, що файл цілий, а не те, що він добре виглядає чи звучить.
- **Подальші ходи.** Поки завдання ще відкрите, провідний агент може надіслати headless-делегату виправлення через `ak run --resume` у тому самому worktree.
- **DeepWorkPlan Vim 2** — новий редактор для перегляду того, що змінили агенти, під ліцензією MIT і без плагінів. У ньому немає оглядача планів, подання ліній і попереднього перегляду Markdown, тому агент оновлює встановлену версію 1 лише після явного «так».
- **Windows.** Helper herdr-peers і його autopilot працюють там нативно.
- **Зрозуміліше попередження.** Встановлений продукт `vim` або `devcontainer`, інтерфейс якого pack не підтримує, тепер видає своє попередження; раніше він мовчав.

Останнім релізом v7 був **7.12.2**.

Встановлений реліз skill: **8.2.0**.
