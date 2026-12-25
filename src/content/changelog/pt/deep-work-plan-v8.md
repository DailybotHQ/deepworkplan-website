---
title: "DWP v8: spec-first, com o ciclo fechado"
description: "Deep Work Plan v8 reúne planos spec-first, o repositório como harness, Loop engineering e eficiência medida; o ciclo conclui planos aprovados."
date: 2026-11-16
version: "v8 · Loop engineering"
kind: release
lang: pt
order: 0
featured: true
sourceLabel: "Lançamento do skill v8.0.0"
sourceUrl: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
sourceLinks:
  - label: "Lançamento do skill v8.0.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
  - label: "Lançamento do skill v8.0.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.1"
  - label: "Lançamento do skill v8.0.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.6"
  - label: "Lançamento do skill v8.1.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.0"
  - label: "Lançamento do skill v8.1.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.1"
  - label: "Lançamento do skill v8.1.2"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.2"
  - label: "Lançamento do skill v8.1.3"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.3"
  - label: "Lançamento do skill v8.1.4"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.4"
  - label: "Lançamento do skill v8.1.5"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.5"
  - label: "Lançamento do skill v8.1.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.6"
  - label: "Lançamento do skill v8.1.7"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.7"
  - label: "Lançamento do skill v8.1.8"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.8"
  - label: "Lançamento do skill v8.2.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.2.0"
  - label: "LOOP_ENGINEERING.md (normativo, v8)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/spec/LOOP_ENGINEERING.md"
  - label: "Loop engineering no leitor da especificação"
    url: "https://deepworkplan.com/spec/loop-engineering"
  - label: "Esquema plan-contract/v8"
    url: "https://deepworkplan.com/schema/plan-contract/v8.json"
  - label: "Esquema journal-event/v8"
    url: "https://deepworkplan.com/schema/journal-event/v8.json"
  - label: "Esquema plan-snapshot/v8"
    url: "https://deepworkplan.com/schema/plan-snapshot/v8.json"
  - label: "Gravador da fila de planos (shared/queue.py)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/shared/queue.py"
  - label: "Lançamento do skill v7.11.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.11.0"
  - label: "Lançamento do skill v7.12.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.12.0"
  - label: "Lançamento do skill v7.12.2"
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

Deep Work Plan v8 reúne quatro ideias: desenvolvimento spec-first, o repositório como harness do agente, Loop engineering e eficiência medida. Sua frase de trabalho é: “Spec-first, loop-closed: o repositório é o harness e o plano segue por conta própria até ser concluído”.

## Os quatro pilares

1. **Spec-first.** O plano e sua especificação são a fonte duradoura da verdade, com critérios de aceitação e verificações de validação explícitos.
2. **O repositório é o harness.** Contexto, ferramentas, regras de controle e estado retomável ficam junto ao código, para que diferentes agentes trabalhem no mesmo repositório.
3. **Loop engineering.** Um plano aprovado pode avançar pelo ciclo de vida registrado até ser concluído.
4. **Eficiência medida.** A eficiência é expressa em bytes de instrução por fluxo, com um caminho de medição publicado; porcentagens de tokens não são inferidas.

## O que significa Loop engineering

O plano registra uma liderança e uma sucessão ordenada. Uma pessoa inicia o daemon opcional do Herdr com `herdr-peers autopilot --loop`; seus avisos pedem que a liderança continue sem conceder nova autoridade. Se a liderança não estiver disponível, o ciclo pode pedir que um sucessor listado assuma. Eventos do plano podem chegar ao notificador Dailybot do pacote, e a visão da frota mostra agentes e planos nas máquinas habilitadas. A pessoa continua responsável por iniciar o daemon, e o addon Herdr é opcional.

## Versões que carregam a infraestrutura

O fortalecimento do pacote v7.11.0 e as versões v7.12.x de registro de planos e notificações fornecem a infraestrutura do plano. herdr-peers v1.3.x adiciona o ciclo, relatórios e visão da frota; v2.0.0 adiciona o brain do protocolo 2 e o consumidor da fila. coding-agents-kit v1.3.0 fornece o contrato de lançamento pick-v2, e v1.4.0 adiciona o atualizador verificado. herdr-peers v2.1.0 lê os bloqueios estruturados do v8, e coding-agents-kit v1.5.0 adiciona a medição de tokens reportados; os descritores de addon do pacote 8.0.0 fixam herdr-peers v2.1.0, coding-agents-kit v1.5.0 e devcontainer-kit v1.3.0. As versões marcadas estão vinculadas acima. O pacote funciona sem esses addons opcionais.

## O contrato v8

A versão 8.0.0 implementa o padrão DWP 8.0.0. Novos planos são criados em `plan-contract/v8`; planos v7, v6 e v5 mantêm a geração registrada e só mudam por meio de uma migração explícita `refine migrate`. Planos v8 mantêm a linha `plan-manifest/v7`, e `journal-event/v7` continua compatível com planos existentes. A fonte normativa é `LOOP_ENGINEERING.md`, junto a três esquemas publicados.

- **O bloco `autonomy`.** Bloco opcional e fechado de `plan-contract/v8` que registra a autoridade do ciclo: `stall_budget` (1–10, padrão 3), painéis `promptable` (padrão: somente a liderança), destinos `notify` (padrão: nenhum), `brain` (padrão: `false`) e `queue` (`prompt-lead`, `launch` ou `none`, padrão `none`). Sem o bloco, todos os padrões se aplicam e a pessoa continua sendo quem resolve.
- **Bloqueios estruturados.** Um bloqueio é um evento `blocker` de `journal-event/v8`, criado e resolvido apenas pelo auxiliar do ledger, com uma tarefa, um motivo, uma linha de `needs`, uma classe obrigatória de C1 a C7 e um resolver opcional. `resolver: lead` é recusado para C1, C2, C5 e C6; o ciclo só pede à liderança que resolva um bloqueio que o próprio plano marcou com `resolver: lead`. `state.json` passa a ser `plan-snapshot/v8`, com o bloqueio ativo e o estado `blocked` derivado; `PROGRESS.md` começa com um cabeçalho de quatro linhas: objetivo, tarefa atual, próxima ação e necessidades.
- **A fila de planos.** `.dwp/queue.json` (`dwp-queue-v1`) é escrita somente por `shared/queue.py` do pacote ou por uma pessoa; `create` acrescenta um plano após a aprovação, e o daemon do Herdr apenas lê. A fila comporta no máximo 64 planos, executa um plano por vez em cada repositório salvo se ele definir `parallel: true`, e uma fila danificada nunca interrompe o ciclo de vida.

## Versão 8.1.0: ciclos do host

A versão 8.1.0 é aditiva. Um plano agora roda até a conclusão dentro do próprio ciclo de um único agente: o `/loop` do Claude Code, o `/goal` do Codex ou qualquer CLI headless por meio de `shared/loop.sh` (`claude -p`, `codex exec`, `gemini -p`, `cursor-agent -p`, `ak run`). Cada turno executa a etapa de próxima ação (`dwp-next-action/v1`), que nomeia exatamente uma ação e termina com `loop: continue` ou `loop: stop`; a regra de estagnação registra um bloqueio em vez de ficar rodando em falso. Um daemon lê os planos por meio de `dwp-plan-status/v1`, e `plan-contract/v8` ganha os campos opcionais `tasks[].routing`, `autonomy.appointment` e `autonomy.successor_kinds`. Medido: um plano de duas tarefas rodou até a conclusão por meio de `loop.sh` com `claude -p` em 34 s e com `codex exec` em 2 min 25 s; sessões interativas de `/loop` e `/goal` não foram medidas. Os descritores de addon fixam herdr-peers v2.4.0, coding-agents-kit v1.6.0, devcontainer-kit v1.4.4, deepworkplan-vim v1.1.1, AI Diff Reviewer v3.4.0 e Dailybot v3.25.1.

## Versão 8.1.1: correções do ciclo sem supervisão

A versão 8.1.1 é um patch de uma auditoria independente das superfícies do ciclo. Um plano v8 não é mais lido como concluído enquanto o seu encerramento protegido ainda é devido; `plan_status` e `next_action` compartilham uma mesma verificação de conclusão. Uma estagnação agora é medida por uma impressão digital de progresso, exposta como o campo aditivo `progress` de `dwp-next-action/v1`, de modo que recusas e execuções de verificação de validação que falham deixam de parecer progresso. Fora do Herdr, cada execução de `loop.sh` recebe uma identidade de sessão, para que a execução seguinte possa aceitar uma passagem, e o orçamento de inatividade do ciclo passa a ter como padrão o `autonomy.stall_budget` do plano. Execuções headless até a conclusão foram verificadas com `claude -p`, `codex exec`, `cursor-agent -p`, `ak run claude --pick` e o `agy -p` do Antigravity; nenhuma execução com a CLI Gemini é reivindicada, porque a conta de teste não conseguiu fazer login. A criação de agentes não escreve mais o nível abstrato como `model:` de um agente, e o verify avisa sobre um agente que o faz. O descritor do AI Diff Reviewer passa para a v3.4.1. A versão 8.1.2 altera apenas o descritor do Dailybot, que passa para a v3.25.2 com a mesma interface e 18 capacidades. A versão 8.1.3 faz a etapa de próxima ação nomear, nas necessidades de uma conclusão, um invariante que nunca foi avaliado ou que foi avaliado antes de a tarefa começar, e declara que a verificação de prontidão do agendador apenas ordena as tarefas, enquanto authorize e complete são os pontos de parada; sem mudanças de interface. A versão 8.1.4 conta cada delegação aberta como um item próprio do encerramento devido e passa todos os descritores de addon para as versões finais da onda: herdr-peers v2.4.2, coding-agents-kit v1.6.1, devcontainer-kit v1.5.0 e deepworkplan-vim v1.1.2. 8.1.5 passa os descritores de addon para os patches seguintes: coding-agents-kit v1.6.2, devcontainer-kit v1.5.1, deepworkplan-vim v1.1.4, Dailybot v3.25.6 e AI Diff Reviewer v3.4.4.

## Versão 8.1.6: lacunas de verificação fechadas

A versão 8.1.6 fecha lacunas de verificação. `ledger.py gate` registra evidência observada apenas para a verificação que o `gate_intent` da tarefa declara para o critério, comparada como palavras de shell; qualquer outro comando é recusado e nada é registrado, e a conformidade falha para um diário que já contenha uma execução assim. Um plano v8 nunca é relatado como concluído enquanto sua Final Review estiver pendente: o `done` da etapa de próxima ação traz o campo aditivo `final_review` (`owed` ou `recorded`), e enquanto a revisão continuar pendente `loop.sh` executa o agente uma vez com um prompt de Final Review e sai com 7 em vez de relatar o plano como completo. Um consumidor que valide essa saída com uma cópia anterior do schema `dwp-next-action/v1` deve atualizar essa cópia. `materialize` de um contrato v8 exige `analysis_results/HUMAN_NOTE.md`, o pedido literal, e a revisão guiada fica definida antes da materialização. As afirmações de portabilidade informam seu nível de evidência por agente, e a automação de lançamentos instala com a CLI de skills 1.11.0, que rejeita `--force`. A versão 8.1.7 move os descritores de addons para coding-agents-kit v1.7.0, devcontainer-kit v1.5.2 e Dailybot v3.25.7. A versão 8.1.8 só altera os pins dos descritores: herdr-peers v2.4.3, AI Diff Reviewer v3.4.5, coding-agents-kit v1.7.1 e devcontainer-kit v1.5.3.

## Versão 8.2.0: imagens e áudio, e um novo editor

A versão 8.2.0 dá suporte às novas versões de quatro produtos dos addons; nenhum contrato ou esquema muda. Os descritores fixam coding-agents-kit v1.8.0, herdr-peers v2.6.0, deepworkplan-vim v2.0.1 e devcontainer-kit v1.6.0.

- **Imagens e áudio em um plano.** Uma tarefa que nomeia os arquivos a produzir pode fazer com que uma conta do Codex os gere com `ak image` ou `ak audio`, ou pedi-los a um agente par por meio do Herdr. Ela precisa da concessão `agent_delegation` do plano e de uma conta do Codex com login feito pelo ChatGPT; o áudio também precisa do plugin Sound. O kit confere se um arquivo está íntegro, não se a aparência ou o som estão bons.
- **Turnos de continuação.** Enquanto a tarefa ainda estiver aberta, um líder pode enviar uma correção a um delegado headless com `ak run --resume`, no mesmo worktree.
- **DeepWorkPlan Vim 2** é um editor novo para revisar o que os agentes alteraram, sob a licença MIT e sem plugins. Ele não tem navegador de planos, visualização de frentes nem pré-visualização de Markdown, então um agente só atualiza uma instalação da versão 1 depois de um sim explícito.
- **Windows.** O helper do herdr-peers e o seu autopilot rodam nativamente nele.
- **Um aviso mais claro.** Um produto `vim` ou `devcontainer` instalado cuja interface o pack não suporta agora mostra o seu aviso; antes, ficava em silêncio.

A última versão de v7 foi a **7.12.2**.

Versão do skill instalada: **8.2.0**.
