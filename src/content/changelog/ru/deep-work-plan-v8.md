---
title: "DWP v8: spec-first и замкнутый цикл"
description: "Deep Work Plan v8 объединяет планы spec-first, репозиторий как harness, Loop engineering и измеряемую эффективность; цикл завершает одобренные планы."
date: 2026-11-16
version: "v8 · Loop engineering"
kind: release
lang: ru
order: 0
featured: true
sourceLabel: "Релиз skill v8.0.0"
sourceUrl: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
sourceLinks:
  - label: "Релиз skill v8.0.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
  - label: "Релиз skill v8.0.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.1"
  - label: "Релиз skill v8.0.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.6"
  - label: "Релиз skill v8.1.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.0"
  - label: "Релиз skill v8.1.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.1"
  - label: "Релиз skill v8.1.2"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.2"
  - label: "Релиз skill v8.1.3"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.3"
  - label: "Релиз skill v8.1.4"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.4"
  - label: "Релиз skill v8.1.5"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.5"
  - label: "Релиз skill v8.1.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.6"
  - label: "Релиз skill v8.1.7"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.7"
  - label: "Релиз skill v8.1.8"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.8"
  - label: "Релиз skill v8.2.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.2.0"
  - label: "LOOP_ENGINEERING.md (нормативный документ v8)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/spec/LOOP_ENGINEERING.md"
  - label: "Loop engineering в обозревателе спецификации"
    url: "https://deepworkplan.com/spec/loop-engineering"
  - label: "Схема plan-contract/v8"
    url: "https://deepworkplan.com/schema/plan-contract/v8.json"
  - label: "Схема journal-event/v8"
    url: "https://deepworkplan.com/schema/journal-event/v8.json"
  - label: "Схема plan-snapshot/v8"
    url: "https://deepworkplan.com/schema/plan-snapshot/v8.json"
  - label: "Запись очереди планов (shared/queue.py)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/shared/queue.py"
  - label: "Релиз skill v7.11.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.11.0"
  - label: "Релиз skill v7.12.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.12.0"
  - label: "Релиз skill v7.12.2"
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

Deep Work Plan v8 объединяет четыре идеи: разработку spec-first, репозиторий как harness агента, Loop engineering и измеренную эффективность. Рабочая фраза: «Spec-first, loop-closed: репозиторий — это harness, а план самостоятельно движется до завершения».

## Четыре принципа

1. **Spec-first.** План и его спецификация — долговечный источник истины с явными критериями приемки и проверками.
2. **Репозиторий — это harness.** Контекст, инструменты, правила управления и возобновляемое состояние хранятся рядом с кодом, чтобы разные агенты работали в одном репозитории.
3. **Loop engineering.** Утвержденный план может проходить записанный жизненный цикл до завершения.
4. **Измеренная эффективность.** Эффективность выражается в байтах инструкций на поток с опубликованным способом измерения; проценты токенов не выводятся расчетом.

## Что означает Loop engineering

В плане регистрируются ведущий и упорядоченные преемники. Человек запускает необязательный daemon Herdr командой `herdr-peers autopilot --loop`; его напоминания просят ведущего продолжить, не предоставляя новых полномочий. Если ведущий недоступен, цикл может попросить указанного преемника принять роль. События плана могут поступать в уведомитель Dailybot пакета, а карта fleet показывает агентов и планы на включенных машинах. Запуск daemon остается ответственностью человека; addon Herdr необязателен.

## Релизы с этими механизмами

Укрепление пакета v7.11.0 и выпуски v7.12.x с регистрацией планов и уведомлениями предоставляют механизмы на стороне плана. herdr-peers v1.3.x добавляет цикл, отчеты и карту fleet; v2.0.0 добавляет brain протокола 2 и потребителя очереди. coding-agents-kit v1.3.0 предоставляет контракт запуска pick-v2, а v1.4.0 — проверенный обновлятор. herdr-peers v2.1.0 читает структурированные блокировки v8, а coding-agents-kit v1.5.0 измеряет только сообщенные значения токенов. Дескрипторы addon пакета 8.0.0 фиксируют herdr-peers v2.1.0, coding-agents-kit v1.5.0 и devcontainer-kit v1.3.0. Ссылки на версии с тегами приведены выше. Пакет работает и без этих необязательных addon.

## Контракт v8

Релиз 8.0.0 реализует стандарт DWP 8.0.0. Новые планы создаются по `plan-contract/v8`; планы v7, v6 и v5 сохраняют записанное поколение и мигрируют только через явную команду `refine migrate`. Планы v8 сохраняют линию `plan-manifest/v7`, а `journal-event/v7` продолжает поддерживаться для существующих планов. Нормативный источник — `LOOP_ENGINEERING.md` и три опубликованные схемы.

- **Блок `autonomy`.** Необязательный закрытый блок `plan-contract/v8`, записывающий полномочия цикла плана: `stall_budget` (1–10, по умолчанию 3), панели `promptable` (по умолчанию только ведущий), цели `notify` (по умолчанию отсутствуют), `brain` (по умолчанию `false`) и `queue` (`prompt-lead`, `launch` или `none`, по умолчанию `none`). Если блока нет, действуют все значения по умолчанию, а разрешение остается за человеком.
- **Структурированные блокировки.** Блокировка — это событие `blocker` из `journal-event/v8`, которое создается и разрешается только через ledger helper. Оно содержит задачу, причину, строку `needs`, обязательный класс C1–C7 и необязательный resolver. Для C1, C2, C5 и C6 значение `resolver: lead` отклоняется; цикл просит ведущего разрешить только блокировку, которую сам план пометил `resolver: lead`. `state.json` становится `plan-snapshot/v8` с активной блокировкой и производным статусом `blocked`; `PROGRESS.md` начинается с четырех строк: цель, текущая задача, следующее действие и потребности.
- **Очередь планов.** `.dwp/queue.json` (`dwp-queue-v1`) записывается только `shared/queue.py` пакета или человеком; при утверждении `create` добавляет план, а daemon Herdr только читает очередь. Она содержит не более 64 планов и выполняет по одному плану на репозиторий, если план не задает `parallel: true`. Поврежденная очередь не прерывает жизненный цикл.

## Релиз 8.1.0: циклы хоста

Релиз 8.1.0 только дополняет. Теперь план выполняется до завершения внутри собственного цикла одного агента: Claude Code `/loop`, Codex `/goal` или любой headless CLI через `shared/loop.sh` (`claude -p`, `codex exec`, `gemini -p`, `cursor-agent -p`, `ak run`). Каждый ход выполняет шаг следующего действия (`dwp-next-action/v1`), который называет ровно одно действие и заканчивается `loop: continue` или `loop: stop`; правило застревания записывает блокировку вместо того чтобы крутиться на месте. Daemon читает планы через `dwp-plan-status/v1`, а `plan-contract/v8` получает необязательные `tasks[].routing`, `autonomy.appointment` и `autonomy.successor_kinds`. Измерено: план из двух задач дошел до завершения через `loop.sh` с `claude -p` за 34 s и с `codex exec` за 2 min 25 s; интерактивные сессии `/loop` и `/goal` не измерялись. Дескрипторы addon фиксируют herdr-peers v2.4.0, coding-agents-kit v1.6.0, devcontainer-kit v1.4.4, deepworkplan-vim v1.1.1, AI Diff Reviewer v3.4.0 и Dailybot v3.25.1.

## Релиз 8.1.1: исправления цикла без участия человека

Релиз 8.1.1 — это патч по результатам независимого аудита поверхностей цикла. План v8 больше не читается как завершенный, пока его защищенное закрытие еще не выполнено; `plan_status` и `next_action` используют одну общую проверку завершения. Застревание теперь измеряется по отпечатку прогресса, который выводится в аддитивном поле `progress` отчета `dwp-next-action/v1`, поэтому отказы и неудачные запуски gate больше не выглядят как прогресс. Вне Herdr каждый запуск `loop.sh` получает идентичность сессии, чтобы следующий запуск мог принять передачу работы, а бюджет простоя цикла по умолчанию берется из `autonomy.stall_budget` плана. Запуски headless до завершения проверены с `claude -p`, `codex exec`, `cursor-agent -p`, `ak run claude --pick` и `agy -p` от Antigravity; запуск Gemini CLI не заявляется, потому что тестовая учётная запись не смогла войти. Авторинг агентов больше не записывает абстрактный уровень как `model:` агента, а verify предупреждает об агенте, у которого это сделано. Дескриптор AI Diff Reviewer переходит на v3.4.1. Релиз 8.1.2 меняет только дескриптор Dailybot, который переходит на v3.25.2 с тем же интерфейсом и 18 возможностями. Релиз 8.1.3 заставляет шаг следующего действия называть в needs завершения инвариант, который ни разу не проверялся или проверялся до начала задачи, и уточняет, что проверка готовности в планировщике лишь ранжирует задачи, а точками остановки служат authorize и complete; интерфейсы не меняются. Релиз 8.1.4 считает каждое открытое делегирование отдельным пунктом невыполненного закрытия и переводит все дескрипторы addon на финальные релизы волны: herdr-peers v2.4.2, coding-agents-kit v1.6.1, devcontainer-kit v1.5.0 и deepworkplan-vim v1.1.2. 8.1.5 переводит дескрипторы addon на последующие патчи: coding-agents-kit v1.6.2, devcontainer-kit v1.5.1, deepworkplan-vim v1.1.4, Dailybot v3.25.6 и AI Diff Reviewer v3.4.4.

## Релиз 8.1.6: закрыты пробелы в проверке

Релиз 8.1.6 закрывает пробелы в проверке. `ledger.py gate` записывает наблюдаемые доказательства только для проверки, которую `gate_intent` задачи объявляет для критерия, при сравнении по словам оболочки; любая другая команда отклоняется, и ничего не записывается, а проверка соответствия не проходит для журнала, в котором уже есть такой запуск. План v8 никогда не считается завершённым, пока его Final Review не выполнен: `done` шага следующего действия содержит аддитивное поле `final_review` (`owed` или `recorded`), и пока ревью не выполнено, `loop.sh` один раз запускает агента с промптом Final Review и завершается с кодом 7 вместо того, чтобы сообщить о завершении плана. Потребитель, который проверяет этот вывод по более ранней копии схемы `dwp-next-action/v1`, должен обновить эту копию. `materialize` для контракта v8 требует `analysis_results/HUMAN_NOTE.md` — дословного запроса, а управляемое ревью определено до материализации. Заявления о переносимости указывают уровень доказательности для каждого агента, а автоматизация релизов устанавливает пакет через skills CLI 1.11.0, которая отклоняет `--force`. Релиз 8.1.7 переводит дескрипторы аддонов на coding-agents-kit v1.7.0, devcontainer-kit v1.5.2 и Dailybot v3.25.7. Релиз 8.1.8 меняет только закреплённые версии в дескрипторах: herdr-peers v2.4.3, AI Diff Reviewer v3.4.5, coding-agents-kit v1.7.1 и devcontainer-kit v1.5.3.

## Релиз 8.2.0: изображения и аудио и новый редактор

Релиз 8.2.0 поддерживает новые релизы четырёх продуктов-аддонов; ни контракты, ни схемы не меняются. Дескрипторы закрепляют coding-agents-kit v1.8.0, herdr-peers v2.6.0, deepworkplan-vim v2.0.1 и devcontainer-kit v1.6.0.

- **Изображения и аудио в плане.** Задача, в которой названы нужные файлы, может поручить их генерацию учётной записи Codex через `ak image` или `ak audio` либо попросить об этом peer-агента через Herdr. Для этого нужны разрешение `agent_delegation` в плане и учётная запись Codex со входом через ChatGPT; для аудио нужен ещё плагин Sound. Kit проверяет, что файл цел, а не то, что он хорошо выглядит или звучит.
- **Последующие ходы.** Пока задача ещё открыта, ведущий агент может отправить headless-делегату исправление через `ak run --resume` в том же worktree.
- **DeepWorkPlan Vim 2** — новый редактор для просмотра того, что изменили агенты, под лицензией MIT и без плагинов. В нём нет браузера планов, представления линий и предпросмотра Markdown, поэтому агент обновляет установленную версию 1 только после явного «да».
- **Windows.** Helper herdr-peers и его autopilot работают там нативно.
- **Более понятное предупреждение.** Установленный продукт `vim` или `devcontainer`, интерфейс которого pack не поддерживает, теперь выдаёт своё предупреждение; раньше он молчал.

Последним релизом v7 был **7.12.2**.

Установленный релиз skill: **8.2.0**.
