---
title: "DWP v8: spec-first, con el ciclo cerrado"
description: "Deep Work Plan v8 reúne planes spec-first, el repositorio como harness, Loop engineering y eficiencia medida; el ciclo completa los planes aprobados."
date: 2026-11-16
version: "v8 · Loop engineering"
kind: release
lang: es
order: 0
featured: true
sourceLabel: "Lanzamiento del skill v8.0.0"
sourceUrl: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
sourceLinks:
  - label: "Lanzamiento del skill v8.0.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
  - label: "Lanzamiento del skill v8.0.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.1"
  - label: "Lanzamiento del skill v8.0.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.6"
  - label: "Lanzamiento del skill v8.1.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.0"
  - label: "Lanzamiento del skill v8.1.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.1"
  - label: "Lanzamiento del skill v8.1.2"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.2"
  - label: "Lanzamiento del skill v8.1.3"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.3"
  - label: "Lanzamiento del skill v8.1.4"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.4"
  - label: "Lanzamiento del skill v8.1.5"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.5"
  - label: "Lanzamiento del skill v8.1.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.6"
  - label: "Lanzamiento del skill v8.1.7"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.7"
  - label: "Lanzamiento del skill v8.1.8"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.8"
  - label: "Lanzamiento del skill v8.2.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.2.0"
  - label: "LOOP_ENGINEERING.md (normativo, v8)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/spec/LOOP_ENGINEERING.md"
  - label: "Loop engineering en el lector de especificaciones"
    url: "https://deepworkplan.com/spec/loop-engineering"
  - label: "Esquema plan-contract/v8"
    url: "https://deepworkplan.com/schema/plan-contract/v8.json"
  - label: "Esquema journal-event/v8"
    url: "https://deepworkplan.com/schema/journal-event/v8.json"
  - label: "Esquema plan-snapshot/v8"
    url: "https://deepworkplan.com/schema/plan-snapshot/v8.json"
  - label: "Escritor de la cola de planes (shared/queue.py)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/shared/queue.py"
  - label: "Lanzamiento del skill v7.11.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.11.0"
  - label: "Lanzamiento del skill v7.12.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.12.0"
  - label: "Lanzamiento del skill v7.12.2"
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

Deep Work Plan v8 reúne cuatro ideas: desarrollo spec-first, el repositorio como harness del agente, Loop engineering y eficiencia medida. Su frase de trabajo es: «Spec-first, loop-closed: el repositorio es el harness y el plan se ejecuta por sí solo hasta completarse».

## Los cuatro pilares

1. **Spec-first.** El plan y su especificación son la fuente duradera de verdad, con criterios de aceptación y controles de validación explícitos.
2. **El repositorio es el harness.** El contexto, las herramientas, las reglas de control y el estado reanudable viven junto al código para que distintos agentes trabajen desde el mismo repositorio.
3. **Loop engineering.** Un plan aprobado puede avanzar por su ciclo de vida registrado hasta completarse.
4. **Eficiencia medida.** La eficiencia se expresa en bytes de instrucciones por flujo, con una ruta de medición publicada; no se infieren porcentajes de tokens.

## Qué significa Loop engineering

El plan registra a un líder y una sucesión ordenada. Una persona inicia el daemon opcional de Herdr con `herdr-peers autopilot --loop`; sus avisos piden al líder que continúe sin conceder autoridad nueva. Si el líder ya no está, el ciclo puede pedir a un sucesor listado que asuma el puesto. Los eventos del plan pueden llegar al notificador Dailybot del paquete y la vista de flota muestra agentes y planes en las máquinas habilitadas. La persona sigue siendo responsable de iniciar el daemon, y el addon Herdr es opcional.

## Versiones que incluyen la maquinaria

El endurecimiento del paquete v7.11.0 y las versiones v7.12.x de registro de planes y notificaciones aportan la maquinaria del plan. herdr-peers v1.3.x añade el ciclo, los informes y la vista de flota; v2.0.0 añade el brain del protocolo 2 y el consumidor de la cola. coding-agents-kit v1.3.0 aporta el contrato de lanzamiento pick-v2 y v1.4.0 añade el actualizador verificado. herdr-peers v2.1.0 lee los bloqueos estructurados de v8, y coding-agents-kit v1.5.0 añade la medición de tokens reportados; los descriptores de addons del paquete 8.0.0 fijan herdr-peers v2.1.0, coding-agents-kit v1.5.0 y devcontainer-kit v1.3.0. Las versiones etiquetadas están enlazadas arriba. El paquete funciona sin estos addons opcionales.

## El contrato v8

La versión 8.0.0 implementa el estándar DWP 8.0.0. Los planes nuevos se crean con `plan-contract/v8`; los planes v7, v6 y v5 conservan la generación registrada y solo cambian mediante una migración explícita `refine migrate`. Los planes v8 mantienen la línea `plan-manifest/v7`, y `journal-event/v7` sigue siendo compatible con los planes existentes. La fuente normativa es `LOOP_ENGINEERING.md`, junto con tres esquemas publicados.

- **El bloque `autonomy`.** Bloque opcional y cerrado de `plan-contract/v8` que registra la autoridad del ciclo: `stall_budget` (1–10, predeterminado 3), paneles `promptable` (predeterminado: solo el líder), destinos `notify` (predeterminado: ninguno), `brain` (predeterminado: `false`) y `queue` (`prompt-lead`, `launch` o `none`, predeterminado `none`). Si el bloque no está, se aplican todos los valores predeterminados y la persona sigue resolviendo.
- **Bloqueos estructurados.** Un bloqueo es un evento `blocker` de `journal-event/v8`, creado y resuelto solo mediante la función auxiliar del ledger, con una tarea, un motivo, una línea de `needs`, una clase obligatoria C1–C7 y un resolver opcional. Se rechaza `resolver: lead` para C1, C2, C5 y C6; el ciclo solo pide al líder resolver un bloqueo que el propio plan marcó con `resolver: lead`. `state.json` pasa a ser `plan-snapshot/v8`, con el bloqueo activo y un estado `blocked` derivado; `PROGRESS.md` comienza con un encabezado de cuatro líneas: objetivo, tarea actual, siguiente acción y necesidades.
- **La cola de planes.** `.dwp/queue.json` (`dwp-queue-v1`) solo la escriben `shared/queue.py` del paquete o una persona; `create` añade un plan al aprobarse y el daemon de Herdr solo la lee. La cola admite como máximo 64 planes, ejecuta un plan a la vez por repositorio salvo que este indique `parallel: true`, y una cola dañada nunca interrumpe el ciclo de vida.

## Versión 8.1.0: ciclos del host

La versión 8.1.0 es aditiva. Ahora un plan se ejecuta hasta terminar dentro del ciclo de un único agente: `/loop` de Claude Code, `/goal` de Codex o cualquier CLI sin interfaz a través de `shared/loop.sh` (`claude -p`, `codex exec`, `gemini -p`, `cursor-agent -p`, `ak run`). Cada turno ejecuta el paso de siguiente acción (`dwp-next-action/v1`), que nombra exactamente una acción y termina con `loop: continue` o `loop: stop`; la regla de estancamiento registra un bloqueo en lugar de girar en vano. Un daemon lee los planes a través de `dwp-plan-status/v1`, y `plan-contract/v8` gana los campos opcionales `tasks[].routing`, `autonomy.appointment` y `autonomy.successor_kinds`. Medido: un plan de dos tareas llegó hasta el final a través de `loop.sh` con `claude -p` en 34 s y con `codex exec` en 2 min 25 s; las sesiones interactivas de `/loop` y `/goal` no se midieron. Los descriptores de addons fijan herdr-peers v2.4.0, coding-agents-kit v1.6.0, devcontainer-kit v1.4.4, deepworkplan-vim v1.1.1, AI Diff Reviewer v3.4.0 y Dailybot v3.25.1.

## Versión 8.1.1: correcciones del ciclo desatendido

La versión 8.1.1 es un parche que nace de una auditoría independiente de las superficies del ciclo. Un plan v8 ya no se lee como completado mientras siga pendiente su cierre protegido; `plan_status` y `next_action` comparten una misma comprobación de finalización. Un estancamiento ahora se mide con una huella de progreso, expuesta como el campo aditivo `progress` de `dwp-next-action/v1`, de modo que los rechazos y las ejecuciones de puerta fallidas ya no parecen progreso. Fuera de Herdr, cada ejecución de `loop.sh` recibe una identidad de sesión, para que la siguiente pueda aceptar un relevo, y el presupuesto de inactividad del ciclo toma por defecto el `autonomy.stall_budget` del plan. Las ejecuciones sin interfaz hasta el final se verificaron con `claude -p`, `codex exec`, `cursor-agent -p`, `ak run claude --pick` y `agy -p` de Antigravity; no se afirma una ejecución de la CLI de Gemini, porque la cuenta de prueba no pudo iniciar sesión. La autoría de agentes ya no escribe el nivel abstracto como `model:` de un agente, y verify avisa de un agente que sí lo hace. El descriptor de AI Diff Reviewer pasa a v3.4.1. La versión 8.1.2 cambia solo el descriptor de Dailybot, que pasa a v3.25.2 con la misma interfaz y 18 capacidades. La versión 8.1.3 hace que el paso de siguiente acción nombre, en las necesidades de una finalización, un invariante que nunca se evaluó o que se evaluó antes de que empezara la tarea, y establece que la comprobación de disponibilidad del planificador solo ordena las tareas, mientras que authorize y complete son los puntos de parada; no hay cambios de interfaz. La versión 8.1.4 cuenta cada delegación abierta como un elemento propio del cierre pendiente y pasa todos los descriptores de addons a las versiones finales de la oleada: herdr-peers v2.4.2, coding-agents-kit v1.6.1, devcontainer-kit v1.5.0 y deepworkplan-vim v1.1.2. 8.1.5 pasa los descriptores de addons a los parches posteriores: coding-agents-kit v1.6.2, devcontainer-kit v1.5.1, deepworkplan-vim v1.1.4, Dailybot v3.25.6 y AI Diff Reviewer v3.4.4.

## Versión 8.1.6: cierre de huecos de verificación

La versión 8.1.6 cierra huecos de verificación. `ledger.py gate` registra evidencia observada solo para la comprobación que el `gate_intent` de la tarea declara para el criterio, comparada como palabras de shell; cualquier otro comando se rechaza y no se registra nada, y la conformidad falla ante un diario que ya contenga una ejecución así. Un plan v8 nunca se informa como terminado mientras su Final Review siga pendiente: el `done` del paso de siguiente acción lleva el campo aditivo `final_review` (`owed` o `recorded`), y mientras la revisión siga pendiente `loop.sh` ejecuta el agente una vez con un prompt de Final Review y sale con 7 en lugar de informar el plan como completo. Un consumidor que valide esta salida con una copia anterior del esquema `dwp-next-action/v1` debe actualizar esa copia. `materialize` de un contrato v8 exige `analysis_results/HUMAN_NOTE.md`, la petición literal, y la revisión guiada queda definida antes de la materialización. Las afirmaciones de portabilidad indican su nivel de evidencia por agente, y la automatización de lanzamientos instala con la CLI de skills 1.11.0, que rechaza `--force`. La versión 8.1.7 pasa los descriptores de addons a coding-agents-kit v1.7.0, devcontainer-kit v1.5.2 y Dailybot v3.25.7. La versión 8.1.8 solo cambia los pines de los descriptores: herdr-peers v2.4.3, AI Diff Reviewer v3.4.5, coding-agents-kit v1.7.1 y devcontainer-kit v1.5.3.

## Versión 8.2.0: imágenes y audio, y un editor nuevo

La versión 8.2.0 da soporte a las nuevas versiones de cuatro productos de los addons; no cambia ningún contrato ni esquema. Los descriptores fijan coding-agents-kit v1.8.0, herdr-peers v2.6.0, deepworkplan-vim v2.0.1 y devcontainer-kit v1.6.0.

- **Imágenes y audio en un plan.** Una tarea que nombra los archivos que debe producir puede hacer que una cuenta de Codex los genere con `ak image` o `ak audio`, o pedírselos a un agente par a través de Herdr. Necesita la concesión `agent_delegation` del plan y una cuenta de Codex con la sesión iniciada con ChatGPT; el audio también necesita el plugin Sound. El kit comprueba que un archivo está completo, no que se vea o suene bien.
- **Turnos de seguimiento.** Mientras la tarea siga abierta, un líder puede enviar una corrección a un delegado sin interfaz con `ak run --resume`, en el mismo worktree.
- **DeepWorkPlan Vim 2** es un editor nuevo para revisar lo que cambiaron los agentes, con licencia MIT y sin plugins. No tiene navegador de planes, vista de carriles ni vista previa de Markdown, así que un agente actualiza una instalación de la versión 1 solo tras un sí explícito.
- **Windows.** El helper de herdr-peers y su autopilot funcionan allí de forma nativa.
- **Un aviso más claro.** Un producto `vim` o `devcontainer` instalado cuya interfaz no es compatible con el pack ahora muestra su aviso; antes no decía nada.

La última versión de v7 fue la **7.12.2**.

Versión del skill instalada: **8.2.0**.
