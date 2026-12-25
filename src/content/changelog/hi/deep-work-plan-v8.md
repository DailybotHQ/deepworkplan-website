---
title: "DWP v8: spec-first और बंद लूप"
description: "Deep Work Plan v8 spec-first योजनाओं, harness के रूप में रिपॉज़िटरी, Loop engineering और मापी दक्षता को जोड़ता है; लूप स्वीकृत योजनाएँ पूरी करता है।"
date: 2026-11-16
version: "v8 · Loop engineering"
kind: release
lang: hi
order: 0
featured: true
sourceLabel: "Skill रिलीज़ v8.0.0"
sourceUrl: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
sourceLinks:
  - label: "Skill रिलीज़ v8.0.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
  - label: "Skill रिलीज़ v8.0.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.1"
  - label: "Skill रिलीज़ v8.0.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.6"
  - label: "Skill रिलीज़ v8.1.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.0"
  - label: "Skill रिलीज़ v8.1.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.1"
  - label: "Skill रिलीज़ v8.1.2"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.2"
  - label: "Skill रिलीज़ v8.1.3"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.3"
  - label: "Skill रिलीज़ v8.1.4"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.4"
  - label: "Skill रिलीज़ v8.1.5"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.5"
  - label: "Skill रिलीज़ v8.1.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.6"
  - label: "Skill रिलीज़ v8.1.7"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.7"
  - label: "Skill रिलीज़ v8.1.8"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.8"
  - label: "Skill रिलीज़ v8.2.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.2.0"
  - label: "LOOP_ENGINEERING.md (v8 का मानक दस्तावेज़)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/spec/LOOP_ENGINEERING.md"
  - label: "विशिष्टता रीडर में Loop engineering"
    url: "https://deepworkplan.com/spec/loop-engineering"
  - label: "plan-contract/v8 स्कीमा"
    url: "https://deepworkplan.com/schema/plan-contract/v8.json"
  - label: "journal-event/v8 स्कीमा"
    url: "https://deepworkplan.com/schema/journal-event/v8.json"
  - label: "plan-snapshot/v8 स्कीमा"
    url: "https://deepworkplan.com/schema/plan-snapshot/v8.json"
  - label: "योजना कतार लेखक (shared/queue.py)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/shared/queue.py"
  - label: "Skill रिलीज़ v7.11.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.11.0"
  - label: "Skill रिलीज़ v7.12.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.12.0"
  - label: "Skill रिलीज़ v7.12.2"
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

Deep Work Plan v8 चार विचारों को जोड़ता है: spec-first विकास, एजेंट harness के रूप में रिपॉज़िटरी, Loop engineering और मापी गई दक्षता। इसका कार्य-वाक्य है: “Spec-first, loop-closed: रिपॉज़िटरी harness है और योजना पूरी होने तक स्वयं चलती है।”

## चार स्तंभ

1. **Spec-first.** योजना और उसका विनिर्देश स्पष्ट स्वीकृति मानदंडों और सत्यापन द्वारों के साथ टिकाऊ सत्य-स्रोत हैं।
2. **रिपॉज़िटरी harness है।** संदर्भ, उपकरण, नियंत्रण नियम और फिर से शुरू किया जा सकने वाला state कोड के साथ रहते हैं, ताकि अलग-अलग एजेंट एक ही रिपॉज़िटरी से काम करें।
3. **Loop engineering.** स्वीकृत योजना अपने दर्ज जीवनचक्र से गुजरते हुए पूरी हो सकती है।
4. **मापी गई दक्षता।** दक्षता को प्रति flow instruction bytes में, प्रकाशित मापन पथ के साथ बताया जाता है; token प्रतिशत का अनुमान नहीं लगाया जाता।

## Loop engineering का अर्थ

योजना एक lead और क्रमबद्ध उत्तराधिकारियों को दर्ज करती है। कोई मानव वैकल्पिक Herdr daemon को `herdr-peers autopilot --loop` से शुरू करता है; इसके nudges lead से आगे बढ़ने को कहते हैं, पर नया अधिकार नहीं देते। Lead के उपलब्ध न होने पर loop सूचीबद्ध उत्तराधिकारी से कार्यभार लेने को कह सकता है। योजना घटनाएँ पैक के Dailybot notifier तक पहुँच सकती हैं और fleet दृश्य सक्षम मशीनों के एजेंट तथा योजनाएँ दिखाता है। Daemon शुरू करने की ज़िम्मेदारी मानव की है; Herdr addon वैकल्पिक है।

## इन तंत्रों वाले रिलीज़

पैक v7.11.0 की मजबूती और v7.12.x की योजना पंजीकरण तथा सूचना रिलीज़ योजना-पक्ष के तंत्र देते हैं। herdr-peers v1.3.x loop, reports और fleet दृश्य जोड़ता है; v2.0.0 protocol 2 brain और queue consumer जोड़ता है। coding-agents-kit v1.3.0 pick-v2 launch contract देता है और v1.4.0 सत्यापित updater जोड़ता है। herdr-peers v2.1.0 v8 structured blockers पढ़ता है और coding-agents-kit v1.5.0 केवल रिपोर्ट किए गए tokens का मापन जोड़ता है। पैक 8.0.0 के addon descriptors herdr-peers v2.1.0, coding-agents-kit v1.5.0 और devcontainer-kit v1.3.0 pin करते हैं। टैग किए गए रिलीज़ ऊपर लिंक हैं। इन वैकल्पिक addons के बिना भी पैक काम करता है।

## v8 अनुबंध

रिलीज़ 8.0.0 DWP मानक 8.0.0 लागू करती है। नई योजनाएँ `plan-contract/v8` पर बनती हैं; v7, v6 और v5 योजनाएँ अपनी दर्ज पीढ़ी बनाए रखती हैं और केवल स्पष्ट `refine migrate` से बदलती हैं। v8 योजनाएँ `plan-manifest/v7` पंक्ति बनाए रखती हैं और मौजूदा योजनाओं के लिए `journal-event/v7` समर्थित रहता है। मानक स्रोत `LOOP_ENGINEERING.md` है, साथ में तीन प्रकाशित schemas हैं।

- **`autonomy` block.** `plan-contract/v8` का वैकल्पिक, बंद block जो योजना का loop अधिकार दर्ज करता है: `stall_budget` (1–10, default 3), `promptable` panes (default केवल lead), `notify` targets (default कोई नहीं), `brain` (default `false`) और `queue` (`prompt-lead`, `launch` या `none`, default `none`)। Block अनुपस्थित होने पर सभी defaults लागू होते हैं और समाधान मानव करता है।
- **संरचित blockers.** Blocker `journal-event/v8` का `blocker` event है, जिसे केवल ledger helper से बनाया और हल किया जाता है। इसमें task, कारण, एक पंक्ति `needs`, आवश्यक C1–C7 class और वैकल्पिक resolver शामिल हैं। C1, C2, C5 और C6 के लिए `resolver: lead` अस्वीकृत है; loop केवल उसी blocker पर lead से समाधान माँगता है जिसे योजना ने स्वयं `resolver: lead` चिह्नित किया हो। `state.json` सक्रिय blocker और व्युत्पन्न `blocked` स्थिति वाला `plan-snapshot/v8` बन जाता है; `PROGRESS.md` चार-पंक्ति header से शुरू होता है: लक्ष्य, वर्तमान task, अगली कार्रवाई और ज़रूरतें।
- **योजना कतार।** `.dwp/queue.json` (`dwp-queue-v1`) केवल पैक का `shared/queue.py` या मानव लिख सकता है; अनुमोदन पर `create` योजना जोड़ता है और Herdr daemon केवल पढ़ता है। कतार में अधिकतम 64 योजनाएँ होती हैं और हर रिपॉज़िटरी में एक समय में एक योजना चलती है, जब तक योजना `parallel: true` न सेट करे। खराब कतार जीवनचक्र को बाधित नहीं करती।

## रिलीज़ 8.1.0: host loops

रिलीज़ 8.1.0 केवल जोड़ती है। अब कोई योजना एक ही एजेंट के अपने loop के भीतर पूरी होने तक चलती है: Claude Code `/loop`, Codex `/goal`, या `shared/loop.sh` के माध्यम से कोई भी headless CLI (`claude -p`, `codex exec`, `gemini -p`, `cursor-agent -p`, `ak run`)। हर turn अगली-कार्रवाई चरण (`dwp-next-action/v1`) चलाता है, जो ठीक एक कार्रवाई बताता है और `loop: continue` या `loop: stop` पर समाप्त होता है; ठहराव नियम चक्कर लगाते रहने के बजाय एक blocker दर्ज करता है। Daemon योजनाओं को `dwp-plan-status/v1` से पढ़ता है, और `plan-contract/v8` में वैकल्पिक `tasks[].routing`, `autonomy.appointment` और `autonomy.successor_kinds` जुड़ते हैं। मापा गया: दो tasks वाली एक योजना `loop.sh` के माध्यम से `claude -p` के साथ 34 s में और `codex exec` के साथ 2 min 25 s में पूरी हुई; इंटरैक्टिव `/loop` और `/goal` सत्र मापे नहीं गए। Addon descriptors herdr-peers v2.4.0, coding-agents-kit v1.6.0, devcontainer-kit v1.4.4, deepworkplan-vim v1.1.1, AI Diff Reviewer v3.4.0 और Dailybot v3.25.1 pin करते हैं।

## रिलीज़ 8.1.1: बिना निगरानी वाले loop के सुधार

रिलीज़ 8.1.1 loop सतहों के एक स्वतंत्र ऑडिट से निकला patch है। अब कोई v8 योजना तब पूर्ण नहीं दिखती जब उसका guarded closure अभी बाकी हो; `plan_status` और `next_action` एक ही पूर्णता जाँच साझा करते हैं। ठहराव अब एक progress fingerprint से मापा जाता है, जो `dwp-next-action/v1` के अतिरिक्त `progress` field के रूप में उपलब्ध है, इसलिए अस्वीकृतियाँ और विफल gate runs अब प्रगति जैसे नहीं दिखते। Herdr के बाहर हर `loop.sh` run को एक session पहचान मिलती है, ताकि अगला run handoff स्वीकार कर सके, और loop का निष्क्रिय बजट default रूप से योजना के `autonomy.stall_budget` पर रहता है। पूरी होने तक चले headless runs `claude -p`, `codex exec`, `cursor-agent -p`, `ak run claude --pick` और Antigravity के `agy -p` के साथ सत्यापित किए गए; Gemini CLI run का दावा नहीं किया जाता, क्योंकि परीक्षण खाता sign in नहीं कर सका। Agent authoring अब abstract tier को एजेंट के `model:` के रूप में नहीं लिखता, और verify ऐसा करने वाले एजेंट पर चेतावनी देता है। AI Diff Reviewer descriptor v3.4.1 पर जाता है। रिलीज़ 8.1.2 केवल Dailybot descriptor बदलती है, जो उसी interface और 18 क्षमताओं के साथ v3.25.2 पर जाता है। रिलीज़ 8.1.3 अगली-कार्रवाई चरण से, किसी पूर्णता की ज़रूरतों में, ऐसा invariant बताने को कहती है जिसका कभी मूल्यांकन नहीं हुआ या task शुरू होने से पहले हुआ था, और स्पष्ट करती है कि scheduler की ready जाँच केवल tasks को क्रम देती है, जबकि authorize और complete ही रुकने के बिंदु हैं; कोई interface परिवर्तन नहीं। रिलीज़ 8.1.4 हर खुले delegation को बाकी closure की एक अलग मद के रूप में गिनती है और हर addon descriptor को इस रिलीज़ लहर की अंतिम रिलीज़ पर ले जाती है: herdr-peers v2.4.2, coding-agents-kit v1.6.1, devcontainer-kit v1.5.0 और deepworkplan-vim v1.1.2। 8.1.5 addon descriptors को बाद के पैच पर ले जाती है: coding-agents-kit v1.6.2, devcontainer-kit v1.5.1, deepworkplan-vim v1.1.4, Dailybot v3.25.6 और AI Diff Reviewer v3.4.4।

## रिलीज़ 8.1.6: सत्यापन की कमियाँ दूर

रिलीज़ 8.1.6 सत्यापन की कमियाँ दूर करती है। `ledger.py gate` अब देखे गए प्रमाण केवल उस जाँच के लिए दर्ज करता है जिसे task का `gate_intent` उस मानदंड के लिए घोषित करता है, और तुलना shell शब्दों के रूप में होती है; कोई भी दूसरा कमांड अस्वीकार होता है और कुछ भी दर्ज नहीं होता, और जिस journal में पहले से ऐसा run है उस पर conformance विफल होता है। कोई v8 योजना तब तक कभी पूरी नहीं बताई जाती जब तक उसका Final Review बाकी है: next-action चरण के `done` में अतिरिक्त `final_review` फ़ील्ड (`owed` या `recorded`) होता है, और जब तक review बाकी है, `loop.sh` योजना को पूरा बताने के बजाय agent को एक बार Final Review prompt के साथ चलाता है और कोड 7 के साथ बाहर निकलता है। जो consumer इस आउटपुट को `dwp-next-action/v1` schema की किसी पुरानी प्रति से validate करता है, उसे वह प्रति ताज़ा करनी होगी। किसी v8 contract का `materialize` अब `analysis_results/HUMAN_NOTE.md` यानी शब्दशः अनुरोध माँगता है, और guided review materialization से पहले परिभाषित है। portability के दावे हर agent के लिए अपना प्रमाण-स्तर बताते हैं, और release automation skills CLI 1.11.0 से install करता है, जो `--force` अस्वीकार करता है। रिलीज़ 8.1.7 addon descriptors को coding-agents-kit v1.7.0, devcontainer-kit v1.5.2 और Dailybot v3.25.7 पर ले जाती है। रिलीज़ 8.1.8 केवल descriptors के पिन बदलती है: herdr-peers v2.4.3, AI Diff Reviewer v3.4.5, coding-agents-kit v1.7.1 और devcontainer-kit v1.5.3।

## रिलीज़ 8.2.0: चित्र और ऑडियो, और एक नया एडिटर

रिलीज़ 8.2.0 चार addon उत्पादों की नई रिलीज़ का समर्थन करती है; कोई contract या schema नहीं बदलता। Descriptors coding-agents-kit v1.8.0, herdr-peers v2.6.0, deepworkplan-vim v2.0.1 और devcontainer-kit v1.6.0 को पिन करते हैं।

- **योजना में चित्र और ऑडियो।** जो task बनाई जाने वाली फ़ाइलों के नाम देता है, वह उन्हें `ak image` या `ak audio` से किसी Codex खाते से बनवा सकता है, या Herdr के ज़रिए किसी पीयर एजेंट से माँग सकता है। इसके लिए योजना की `agent_delegation` अनुमति और ChatGPT से साइन इन किया हुआ Codex खाता चाहिए; ऑडियो के लिए Sound प्लगइन भी चाहिए। kit यह जाँचता है कि फ़ाइल पूरी है, यह नहीं कि वह सही दिखती या सुनाई देती है।
- **आगे के टर्न।** जब तक टास्क खुला है, लीड उसी worktree में headless प्रतिनिधि को `ak run --resume` से सुधार भेज सकता है।
- **DeepWorkPlan Vim 2** एजेंटों ने क्या बदला, इसकी समीक्षा के लिए एक नया एडिटर है, MIT लाइसेंस के अंतर्गत और बिना किसी प्लगइन के। इसमें योजना ब्राउज़र, लेन व्यू या Markdown प्रीव्यू नहीं है, इसलिए एजेंट संस्करण 1 के इंस्टॉल को स्पष्ट हाँ मिलने के बाद ही अपग्रेड करता है।
- **Windows।** herdr-peers का सहायक टूल और उसका autopilot वहाँ नेटिव रूप से चलते हैं।
- **अधिक स्पष्ट चेतावनी।** इंस्टॉल किया हुआ `vim` या `devcontainer` उत्पाद, जिसके इंटरफ़ेस का pack समर्थन नहीं करता, अब अपनी चेतावनी देता है; पहले वह चुप रहता था।

v7 की अंतिम रिलीज़ **7.12.2** थी।

इंस्टॉल किए गए skill की रिलीज़: **8.2.0**.
