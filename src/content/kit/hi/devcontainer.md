---
title: Devcontainer
description: "हर रिपॉज़िटरी के लिए एक ही टेम्पलेट से दोहराने योग्य डेव कंटेनर: ak से आपके होस्ट खातों पर एजेंट, दोनों दिशाओं में जुड़ा Herdr, और SSH कुंजियाँ केवल opt-in पर।"
kind: addon
lang: hi
order: 1
---

# Devcontainer addon

रिपॉज़िटरी को एक पुनरुत्पाद्य, पृथक development container दें — ऐसा, जिसका उपयोग लोग, एडिटर और कोडिंग एजेंट सभी कर सकें। **DWP v8** (पैक `v8.2.0`) में यह ऐडऑन **[devcontainer-kit](https://github.com/DailybotHQ/devcontainer-kit)** को एकीकृत करता है — एक MIT उत्पाद जो Deep Work Plan के बिना भी काम करता है। यह वैकल्पिक है: इसके बिना भी एक रिपॉज़िटरी पूरी तरह अनुरूप होती है।

Deep Work Plan के चार स्तंभ हैं: स्पेक-फ़र्स्ट योजनाएँ, रिपॉज़िटरी ही हार्नेस है, Loop engineering और मापी गई दक्षता। ऐडऑन और एकीकरण हार्नेस तथा लूप का विस्तार कर सकते हैं; कार्यविधि अपने आप भी काम करती है।

## devcontainer-kit क्या प्रदान करता है

- **एक टेम्पलेट**, जो [Dev Containers](https://containers.dev) विनिर्देश पर आधारित है और जिसे `dck init` रिपॉज़िटरी में एक निश्चित लेआउट में रेंडर करता है: `.devcontainer/devcontainer.json`, `docker/local/<service>/Dockerfile`, `docker/local/docker-compose.yaml` और `dev.sh`। बाद में दोबारा चलाने पर यह समाधान (reconcile) करता है और आपके संपादनों को कभी अधिलेखित नहीं करता; किसी मौजूदा फ़ाइल में हर बदलाव पहले दिखाया जाता है और उसके लिए सहमति आवश्यक है।
- **रिपॉज़िटरी का अपना container।** Dockerfile runtime की आधिकारिक image से शुरू होता है, जो digest पर पिन की गई है — `node-24`, `python-3.13` या `debian` — और kit के build चरणों को `docker/local/<service>/dck/` में कॉपी करता है। कोई साझा base image शामिल नहीं है।
- **`dev.sh` और `dck`।** `bash dev.sh up` एक सामान्य टर्मिनल से container को build करता है, शुरू करता है और उससे जुड़ता है; `shell`, `rebuild`, `doctor` और बाकी कमांड VS Code या Cursor के साथ या उनके बिना काम करती हैं।
- **दोनों दिशाओं में Herdr।** होस्ट का [Herdr](https://herdr.dev) हर container को केवल loopback पर सुनने वाले SSH सर्वर के माध्यम से एक मशीन के रूप में जोड़ता है, और container मानक साइडबार के साथ खुलता है: App, Editor, Development और Agents। हर workspace और pane, बाद में खोले गए भी, ऐप पाथ (डिफ़ॉल्ट रूप से `/app`) में शुरू होते हैं। भीतर, [herdr-peers](/kit/herdr) एजेंटों को होस्ट पर और दूसरे containers में मौजूद एजेंटों से पूछने देता है।
- **`dck-dockerfile` skill।** एक एजेंट अनुरोध पर किसी रिपॉज़िटरी का container बनाता या दोबारा उत्पन्न करता है और उसे एक वास्तविक build से सिद्ध करता है।

## इंस्टॉल

```bash
git clone --branch v1.6.0 https://github.com/DailybotHQ/devcontainer-kit && ./devcontainer-kit/install.sh
cd your-repo && dck init && bash dev.sh up
```

आवश्यकताएँ: Linux या macOS होस्ट पर `bash` 3.2 या नया और `python3` 3.11 या नया, तथा container कमांड के लिए Compose v2 के साथ Docker। किसी रिलीज़ को उसके `SHA256SUMS` asset से सत्यापित करें। `v1.6.0` पिन करें: `v0.2.0` समर्थित नहीं है।

| मद | मान |
|---|---|
| उत्पाद | `DailybotHQ/devcontainer-kit`, tag `v1.6.0`, इंटरफ़ेस 2 |
| रजिस्ट्री कुंजी | `.dwp/config.json` में `devcontainer` |
| प्रति-रिपॉज़िटरी config | `.devcontainer/dck.toml` |
| पहचान | `dck doctor --json` |

**`v1.0.0` से स्थिर।** सार्वजनिक इंटरफ़ेस semantic versioning का पालन करता है और असंगत रूप से केवल नए मेजर संस्करण में बदलता है (और फ़ाइलों के लिए, नई इंटरफ़ेस संख्या के साथ): `dck` क्रियाएँ और उनके प्रलेखित फ़्लैग तथा एग्ज़िट कोड (`0` ठीक, `1` विफल, `2` उपयोग, `3` कॉन्फ़िगरेशन, `4` परिवेश, `5` अस्वीकृत), `dck.toml`, होस्ट-प्रोफ़ाइल और `dck doctor --json` स्कीमा (इंटरफ़ेस 2), और रेंडर अनुबंध — वे फ़ाइलें जिन्हें `dck init` लिखता है और जिनका स्वामी है, वे `dck:managed` मार्कर और उपयोगकर्ता ब्लॉक जिन्हें यह सुरक्षित रखता है, तथा वह परिवेश जिसे entrypoint पढ़ता है। `v0.3.7` से आगे बढ़ने पर कुछ नहीं टूटता: `dck init` और `dck rebuild` चलाएँ ताकि image में मौजूदा पिन आ जाएँ। `v1.6.0` image में Herdr 0.9.5, herdr-peers 2.6.0, coding-agents-kit 1.8.0 और DeepWorkPlan Vim 2.0.1 शामिल हैं।

## परतें

हर container में development टूल होते हैं — git, gh, ripgrep, एक SSH सर्वर, Herdr और herdr-peers — और कोई secret नहीं, जब तक आप [होस्ट खातों](#कंटेनर-के-अंदर-होस्ट-खाते) को opt-in न करें। बाकी सब एक परत है जिसे आप `dck.toml` में चुनते हैं:

| परत | डिफ़ॉल्ट | यह क्या जोड़ती है |
|---|---|---|
| `agents` | बंद | सत्यापित रिलीज़ से [coding-agents-kit](/kit/agentkit) और आपके द्वारा सूचीबद्ध CLI, हर एक अपने स्थायी volume के साथ, साथ ही `classic` (`claudex`, `codexx`, …) और `providers` (`claude-glm`, `codex-azure`, …) presets। एजेंट डिफ़ॉल्ट रूप से स्वायत्तता में चलते हैं — container ही sandbox है। opt-out: service की `.env` में `AGENTKIT_PERMISSIONS=ask`। |
| `editor` | चालू | tag पर पिन किए गए [DeepWorkPlan Vim](/kit/vim) के साथ Neovim; बंद करने पर एक सामान्य एडिटर मिलता है। |
| `dailybot` | बंद | dailybot ऐडऑन के लिए Dailybot CLI। |

लॉगिन, `gh`, Herdr कॉन्फ़िगरेशन और git पहचान `bash dev.sh rebuild` के बाद भी बने रहते हैं। `agents` परत के साथ image में coding-agents-kit की तीन skills (`agentkit`, `agentkit-setup`, `agentkit-orchestrate`) भी होती हैं, जो हर start पर हर एजेंट की skills डायरेक्टरी में लिंक की जाती हैं, इसलिए दोबारा बनाया गया container भी उन्हें बनाए रखता है।

State volume (SSH होस्ट कुंजी, `~/.ssh`, `gh` लॉगिन, Herdr क्लाइंट स्थिति, इतिहास) का नाम `state` है। जब कई services एक ही compose प्रोजेक्ट साझा करती हैं, तो `dck.toml` में `[compose] state_volume` से (या `dck init --state-volume NAME` से) हर एक को उसका अपना नाम दें; अन्यथा वे सभी एक ही volume mount करती हैं, और `dck doctor` यह बताता है।

## मशीनों के पार एजेंट

`v0.2.3` से, Docker Desktop पर `dck up` बिना किसी मैनुअल चरण के एक दो-तरफ़ा mesh जोड़ देता है:

- **Container और होस्ट।** भीतर के एजेंट होस्ट पर, हर दूसरे dck container में और उन अन्य loopback containers में मौजूद Herdr एजेंटों तक पहुँचते हैं जिन्हें आपके होस्ट का Herdr पहले से प्रबंधित करता है — और वे भी वापस पहुँचते हैं। हर पीयर एक पिन की हुई होस्ट कुंजी रखता है; पहले उपयोग पर किसी पर भरोसा नहीं किया जाता।
- **एक वैकल्पिक होस्ट listener।** `dck setup` एक बार, `127.0.0.1` पर एक उपयोगकर्ता-स्तरीय SSH सर्वर प्रस्तावित करता है जो केवल dck कुंजी स्वीकार करता है और जिसे launchd (macOS) चालू रखता है। यदि आप पहले से कोई loopback listener चलाते हैं, तो होस्ट प्रोफ़ाइल को उसी की ओर इंगित करें। `dck host listener disable` उसे हटा देता है।
- **Rebuild के बाद भी बना रहता है।** Container का Herdr मशीन कैटलॉग एक volume पर रहता है, इसलिए `bash dev.sh rebuild` भीतर पंजीकृत हर मशीन को बनाए रखता है। `v0.3.2` से `rebuild`, `start` और `restart` वही चरण चलाते हैं जो `up` चलाता है: container फिर से होस्ट के Herdr में पंजीकृत होता है, उसकी होस्ट कुंजी फिर से पिन होती है और mesh भेजा जाता है, इसलिए शुरू से बना container तुरंत होस्ट और अपने peers तक पहुँचता है।
- **Container के अंदर Codex पैन।** दूसरी मशीनों के peers से पूछने के लिए Codex एजेंट को `HERDR_PEERS_SELF` चाहिए, यानी container की वह मशीन id जो होस्ट पर सहेजी गई है। `v0.3.3` से kit हर पंजीकरण पर वह id दर्ज करता है और container के login shells उसे export करते हैं, इसलिए किसी एजेंट को उसे हाथ से सेट नहीं करना पड़ता; `dck doctor` किसी बेमेल को चिह्नित करता है। `v0.3.4` से container के अपने Codex configs, Codex की startup अपडेट जाँच और उसके background daemon को छोड़ देते हैं (kit हर CLI का संस्करण पिन करता है), और आपके होस्ट की Codex home या किसी साझा प्रोफ़ाइल को कभी नहीं छूते।
- **होस्ट से भी जवाब।** `dck setup` होस्ट पर एक सत्यापित [herdr-peers](/kit/herdr) इंस्टॉल करता है, इसलिए `dck agents` और `dck ask` वहाँ भी काम करते हैं, और होस्ट के एजेंट `herdr-peers reply` से उत्तर देते हैं।
- **वे containers जिन्हें kit ने नहीं बनाया।** वे जिन सार्वजनिक कुंजियों से लॉगिन करते हैं, उन्हें अपनी होस्ट प्रोफ़ाइल में `[ssh] authorized_extra` के अंतर्गत सूचीबद्ध करें, और वे भी dck containers तक पहुँच सकेंगे।

होस्ट और container दोनों में इसे [coding-agents-kit](/kit/agentkit) के साथ जोड़ें, और वही `ak` दोनों ओर एजेंट लॉन्च करता है।

## कंटेनर के अंदर होस्ट खाते

एक कंटेनर उन खातों का उपयोग कर सकता है जो होस्ट पर आपके पास पहले से हैं, उसी तरह जैसे git पहले से होस्ट के SSH agent के माध्यम से काम करता है, अंदर किसी लॉगिन के बिना। यह opt-in है और आपकी **होस्ट प्रोफ़ाइल** में रहता है, कभी किसी रिपॉज़िटरी की `dck.toml` में नहीं:

```toml
[agents]
host_profiles = true          # default false
host_env_keys = ["ZAI_CODING_API_KEY"]   # allow-list of env names to share
```

`host_profiles` चालू होने पर, `dck up` केवल उन CLI की प्रोफ़ाइलें साझा करता है जिन्हें रिपॉज़िटरी इंस्टॉल करती है:

- **Claude Code** हर प्रोफ़ाइल के लिए एक दीर्घकालिक टोकन से: `@default` के लिए `CLAUDE_CODE_OAUTH_TOKEN` और `@name` के लिए `CLAUDE_CODE_OAUTH_TOKEN_<SUFFIX>` (suffix बड़े अक्षरों में, और `A-Z`, `0-9` तथा `_` के बाहर का हर अक्षर `_` में बदला हुआ)।
- **Codex** अपनी auth फ़ाइल से, `@default` के लिए और हर प्रोफ़ाइल के लिए।
- **kit की env फ़ाइल**, केवल-पढ़ने योग्य और `host_env_keys` के नामों तक सीमित।

पूरी agentkit home कभी mount नहीं की जाती, और जिन प्रोफ़ाइलों में होस्ट के absolute पथ हैं उन्हें छोड़ दिया जाता है। read-write साझा किया गया Codex लॉगिन एक साथ दो लेखकों द्वारा रीफ़्रेश किया जा सकता है: हर Codex खाते पर एक ही सक्रिय एजेंट रखें। होस्ट प्रोफ़ाइल में `[agents] default_profile` (उदाहरण के लिए `{ claude = "@work3" }`) अंदर बिना तर्क वाले `ak claude` से उस साझा खाते का उपयोग करवाता है (coding-agents-kit ≥ `v0.5.2`); macOS पर `@default` Claude लॉगिन Keychain में रहता है और साझा नहीं किया जा सकता। `v0.3.4` से container के shells बिना तर्क वाले `claude` या `codex` को भी उसी खाते की ओर इंगित करते हैं, इसलिए Herdr जिन पैन को बहाल करता है वे लॉगिन स्क्रीन के बजाय उसी खाते पर खुलते हैं। कंटेनर के अंदर, वही `ak <kind> @<profile>` होस्ट वाले खाते पर ही चलता है, और यही एक लीड को कंटेनर लेन को वे खाते सौंपने देता है जिन्हें `ak pick` ने चुना — देखें [कई एजेंट चलाना](/methodology/06-orchestration)।

## कई रिपॉज़िटरी, एक compose stack

`v0.3.3` से, जिस रिपॉज़िटरी की service किसी बड़े compose प्रोजेक्ट का एक हिस्सा है (एक API, एक वेब ऐप, workers और एक डेटाबेस, जो एक ही प्रोजेक्ट साझा करते हैं), वह dck द्वारा render की गई चीज़ों को हाथ से संपादित किए बिना उसमें शामिल हो सकती है। सब कुछ additive है: जो रिपॉज़िटरी इनमें से कोई भी कुंजी सेट नहीं करती, वह ठीक पहले की तरह render होती है।

- **एक प्रोजेक्ट, हर service के लिए एक state volume।** `[compose] project` हर रिपॉज़िटरी में साझा प्रोजेक्ट का नाम देता है; `state_volume`, `[compose] networks` और `[compose] volumes` हर service की स्थिति और stack के डेटा volumes तथा networks को अलग रखते हैं।
- **एक user ब्लॉक।** dck service के अंदर `# >>> user:<service> >>>` और `# <<< user:<service> <<<` के बीच की पंक्तियाँ ज्यों की त्यों रखी जाती हैं: जिन चीज़ों को dck render नहीं करता उनके लिए सामान्य कुंजियाँ (`depends_on`, `healthcheck`), और जिन कुंजियों को वह render करता है उनके लिए `x-dck-merge:`। जिस फ़ाइल में dck के केवल कुछ markers हों, उसे दोबारा लिखने के बजाय सुधार के तरीके के साथ अस्वीकार कर दिया जाता है।
- **पोर्ट स्ट्रिंग्स।** `ssh_port` और `ports` `"${API_PORT:-8000}:8000"` जैसे compose expressions स्वीकार करते हैं; जब तक स्ट्रिंग किसी होस्ट IP का नाम न ले, वे `127.0.0.1` पर ही रहते हैं।
- **साझा builds और आपका अपना launcher।** `[build] context` और `[build] dockerfile` कई services द्वारा साझा किए गए Dockerfile को संभालते हैं; `dev_sh = false` रिपॉज़िटरी की अपनी `dev.sh` को बनाए रखता है।
- **Workspace satellites।** `v0.3.5` से, अपने ही compose प्रोजेक्ट में service का दूसरा instance dck के ज़रिए शुरू और बंद होता है (`dck --project P --compose-file F --service S up` या `down`), इसलिए उसे मुख्य instance जैसी ही होस्ट कुंजी, खाते, git पहचान और Herdr मशीन मिलती है; `up --seed-state-from VOLUME` केवल लॉगिन को उसके खाली state volume में कॉपी करता है। किसी overlay फ़ाइल में, `extends` को उस फ़ाइल का नाम देना होगा जिसे वह extend करता है।
- **एजेंटों के लिए Node।** एजेंटों का अपना Node `/opt/dck/node` के नीचे रहता है और image के Node की जगह कभी नहीं लेता; जब रिपॉज़िटरी के tooling को इसकी ज़रूरत हो, तो `[agents] node_first = true` इसे PATH में सबसे पहले रखता है।

## कंटेनर के अंदर होस्ट की SSH कुंजियाँ

कुछ टूल केवल कुंजी फ़ाइलें पढ़ते हैं और forwarded agent को अनदेखा करते हैं: उदाहरण के लिए, `gh auth login` एक नई कुंजी बनाने की पेशकश करता है। `v0.3.2` से आप इसे opt-in कर सकते हैं, केवल अपनी **होस्ट प्रोफ़ाइल** में (किसी रिपॉज़िटरी की `dck.toml` इसे सेट नहीं कर सकती; `dck setup` एक बार पूछता है, डिफ़ॉल्ट नहीं):

```toml
[ssh]
copy_keys = true              # default false
```

जब तक यह चालू है, `dck up` होस्ट के `~/.ssh` को `~/.ssh_host` पर read-only बाइंड करता है, और हर start उसकी `id_*` कुंजियों को container के `~/.ssh` में कॉपी करता है (निजी कुंजियाँ `0600`), होस्ट के साथ तालमेल में। Agent forwarding अपरिवर्तित रहता है, और इसे बंद करने पर अगले start पर प्रतियाँ हटा दी जाती हैं। इसकी कीमत: पूरा होस्ट `~/.ssh` container के अंदर पढ़ा जा सकता है, और निजी कुंजियाँ state volume में रहती हैं।

## devcontainer-kit 1.3.0 से (इंटरफ़ेस 2)

रिलीज़ 1.3.0 इंटरफ़ेस 2 को बनाए रखती है और एक opt-in कुंजी जोड़ती है; जो रिपॉज़िटरी इसे सेट नहीं करती, वह ठीक पहले की तरह render होती है।

- **`[compose] container_only`.** यहाँ सूचीबद्ध workspace उप-पथ मुख्य service पर प्रोजेक्ट-स्कोप वाले named volumes (`co-<path-slug>`, उदाहरण के लिए `/app/node_modules` पर `co-app-node_modules`) के रूप में read-write mount किए जाते हैं। container वहाँ जो कुछ build करता है, वह कभी होस्ट के checkout तक नहीं पहुँचता। यह जिस स्थिति के लिए है: workspace एक bind mount है, और macOS या Windows होस्ट पर container के अंदर `npm` या `pnpm` install `node_modules` को अपने ही प्लेटफ़ॉर्म के build से बदल देता है, जिससे होस्ट का install टूट जाता है।
- **हर start पर स्वामित्व।** entrypoint हर container start पर हर mount point कॉन्फ़िगर किए गए उपयोगकर्ता को सौंपता है; एक बार उपयोगकर्ता उसका स्वामी हो जाए, तो यह कुछ नहीं करता।
- **हर पथ के लिए एक mount।** जिस पथ को user ब्लॉक भी mount करता है, उसे अस्वीकार कर दिया जाता है, और उसी तरह उस व्युत्पन्न volume नाम को भी जिसका उपयोग `compose.state_volume` या `[compose] volumes` पहले से कर रहे हैं। `dck.toml` स्कीमा (`dck-config-v2.json`) में यह कुंजी जुड़ जाती है।

1.3.0 image में वही संस्करण शामिल थे जो 1.2.0 में थे: herdr-peers 1.3.1, coding-agents-kit 1.4.0 और DeepWorkPlan Vim 1.0.1, साथ में vendored पैक 7.12.1।

## devcontainer-kit 1.4.0 से (इंटरफ़ेस 2)

रिलीज़ 1.4.0 इंटरफ़ेस 2 को बनाए रखती है और image में शामिल संस्करणों को आगे बढ़ाती है; dck की अपनी सतह अपरिवर्तित रहती है।

- **herdr-peers 2.1.0 (प्रोटोकॉल 2)।** मनुष्य के स्पष्ट निर्देश पर lead की नियुक्ति, opt-in fail-closed autopilot brain और plan queue 2.0.0 के साथ आते हैं; प्रश्न, सूचनाएँ और उत्तर 1.x peers के साथ संगत रहते हैं। 2.1.0 `fleet ui` views जोड़ता है, जिस अनुमति को daemon स्वीकार नहीं कर सकता उसे एजेंट को प्रतीक्षा में छोड़ने के बजाय अस्वीकार करता है, और पैक 8.0 की blocker classes पढ़ता है। dck कभी daemon शुरू नहीं करता।
- **coding-agents-kit 1.5.0 (इंटरफ़ेस 1)।** `AGENTKIT_PERMISSIONS=ask` या `--ask` के तहत हर CLI का अपना ask mode लागू होता है, इसलिए जिस खाते की सेटिंग्स डिफ़ॉल्ट रूप से किसी स्वायत्त mode पर हैं, वह अब स्वायत्त रूप से शुरू नहीं होता; `ak run --json` token गणना तभी रिपोर्ट करता है जब CLI करता है। `agents` परत अब भी कोई autonomy flag नहीं लिखती।
- **DeepWorkPlan Vim 1.1.0।** वही Neovim (0.12.5); editor पैक 8.0 की plan queue, संरचित blockers और autonomy posture को read-only रूप में दिखाता है, और एक v7 plan पहले की तरह ही दिखता है।
- **यह रिपॉज़िटरी DeepWorkPlan 8.0.1 का स्वयं उपयोग करती है (dogfooding)।** नए plans `plan-contract/v8` लिखते हैं; v7, v6 और v5 plans अपनी पीढ़ी बनाए रखते हैं।

## devcontainer-kit 1.4.1 से (इंटरफ़ेस 2)

रिलीज़ 1.4.1 एक पैच है: image में herdr-peers 2.2.0 शामिल है, जो वैकल्पिक `autopilot --loop --revive` जोड़ता है (ऐसी योजना के लिए एक नया एजेंट जिसका लीड और सभी उत्तराधिकारी चले गए हों, daemon शुरू करने वाले व्यक्ति की अनुमति से), और रिपॉज़िटरी DeepWorkPlan 8.0.2 का उपयोग करती है। इंटरफ़ेस 2, coding-agents-kit 1.5.0, DeepWorkPlan Vim 1.1.0 और dck की अपनी सतह अपरिवर्तित हैं; dck कभी daemon शुरू नहीं करता।

## devcontainer-kit 1.4.2 से (इंटरफ़ेस 2)

रिलीज़ 1.4.2 एक पैच है: `node-24` इमेज Node 24.22.3 सुरक्षा रिलीज़ पर जाती है (1.4.1 ने 24.21.0 पिन किया था, इसलिए `dck init` 24.22.x वाले रिपॉज़िटरी का संस्करण घटा सकता था), और herdr-peers की स्थिति — `~/.local/state/herdr-peers` में प्रतिनिधिमंडल लॉग, लीड रिकॉर्ड, उत्तर और autopilot की स्थिति — अब कंटेनर के स्टेट वॉल्यूम (मोड 0700) पर रहती है और दोबारा बनाने के बाद भी बनी रहती है। इंटरफ़ेस 2, herdr-peers 2.2.0, coding-agents-kit 1.5.0 और DeepWorkPlan Vim 1.1.0 नहीं बदलते।

## devcontainer-kit 1.4.3 से (इंटरफ़ेस 2)

रिलीज़ 1.4.3 एक पैच है: image Herdr 0.9.5 पर जाती है, जो अब `herdrdev/herdr` से डाउनलोड होता है (जहाँ प्रोजेक्ट स्थानांतरित हुआ) और vendor के रिलीज़ digest से जाँचा जाता है — 0.9.4 Herdr सर्वर को तब भी चालू रखता है जब उसे शुरू करने वाला shell बंद हो जाता है — और herdr-peers 2.2.1 पर, जिसका `autopilot --loop --revive` coding-agents-kit 1.3.0 या नए के बिना शुरू होने से मना कर देता है। इंटरफ़ेस 2, coding-agents-kit 1.5.0, DeepWorkPlan Vim 1.1.0 और dck की अपनी सतह अपरिवर्तित हैं; dck कभी daemon शुरू नहीं करता।

## devcontainer-kit 1.4.4 से (इंटरफ़ेस 2)

रिलीज़ 1.4.4 एक पैच है: `agents` परत coding-agents-kit 1.5.1 पर जाती है, जिसके `ak install` और `ak update` npm से इंस्टॉल की गई CLI (पहले Codex) की नेटिव प्लेटफ़ॉर्म बाइनरी बनाए रखते हैं और जिस इंस्टॉल की CLI शुरू न हो उसे विफल मानते हैं; `dailybot` परत Dailybot CLI 3.29.2 पर जाती है, जिसकी wheel को PyPI के SHA-256 से जाँचा जाता है। इंटरफ़ेस 2, Herdr 0.9.5, herdr-peers 2.2.1, DeepWorkPlan Vim 1.1.0 और dck की अपनी सतह नहीं बदलतीं।

## devcontainer-kit 1.5.0 से (इंटरफ़ेस 2)

रिलीज़ 1.5.0 इंटरफ़ेस 2 और dck की अपनी सतह को बनाए रखती है, और image में शामिल संस्करणों को आगे बढ़ाती है, हर एक को उसके रिलीज़ digest से जाँचा जाता है: herdr-peers 2.4.1 (प्रोटोकॉल 2; fleet map पर हर एजेंट का खाता और उपयोग, pending योजनाएँ, और opt-in autopilot `--handoff` तथा `--adopt`), `agents` परत में coding-agents-kit 1.6.1 (`ak ps`, `ak run --pick --failover`, `ak fanout`, एक घोषित खाता पूल और एक मॉडल नीति, सभी केवल जोड़), DeepWorkPlan Vim 1.1.2, और Dailybot CLI 3.29.6। Herdr 0.9.5 पर ही रहता है। `dck init` और `dck rebuild` चलाएँ ताकि image नए pins रखे।

## devcontainer-kit 1.5.1 से (इंटरफ़ेस 2)

रिलीज़ 1.5.1 एक पैच है: `dailybot` परत Dailybot CLI 3.31.2 पर जाती है, जिसकी wheel को PyPI के SHA-256 से जाँचा जाता है, जो साथ वाली Dailybot skill को उसकी Messenger sub-skill (CLI 3.31.0 या नया) और उपयोगकर्ता के रूप में भेजे गए kudos (3.30.0 या नया) के लिए चाहिए, उसे पूरा करती है; और image herdr-peers 2.4.2 पर जाती है। इंटरफ़ेस 2, coding-agents-kit 1.6.1, DeepWorkPlan Vim 1.1.2, Herdr 0.9.5 और dck की अपनी सतह नहीं बदलतीं। `dck init` और `dck rebuild` चलाएँ ताकि image नए pins रखे।

## devcontainer-kit 1.5.2 से (इंटरफ़ेस 2)

रिलीज़ 1.5.2 एक पैच है: इमेज coding-agents-kit 1.6.2, DeepWorkPlan Vim 1.1.4 और Dailybot CLI 3.31.4 पर जाती है, हर एक को उसकी रिलीज़ के digest से जाँचा जाता है, और रिपॉज़िटरी स्वयं pack 8.1.5 और AI Diff Reviewer 3.4.4 का उपयोग करती है। इंटरफ़ेस 2, herdr-peers 2.4.2, Herdr 0.9.5 और dck का अपना इंटरफ़ेस नहीं बदलते। `dck init` और `dck rebuild` चलाएँ ताकि image नए pins रखे।

## devcontainer-kit 1.5.3 से (इंटरफ़ेस 2)

रिलीज़ 1.5.3 एक पैच है: इमेज coding-agents-kit 1.7.1 और herdr-peers 2.4.3 पर जाती है, हर एक को उसकी रिलीज़ के digest से जाँचा जाता है, और रिपॉज़िटरी स्वयं pack 8.1.7 और AI Diff Reviewer 3.4.5 का उपयोग करती है। `agents` लेयर पहले की तरह coding-agents-kit इंस्टॉल करती है और उसके नए `qwen` या `*-local` kinds उपलब्ध नहीं कराती। इंटरफ़ेस 2, Herdr 0.9.5, DeepWorkPlan Vim 1.1.4, Dailybot CLI का pin और dck का अपना इंटरफ़ेस नहीं बदलते। `dck init` और `dck rebuild` चलाएँ ताकि image नए pins रखे।

## devcontainer-kit 1.6.0 से (इंटरफ़ेस 2)

रिलीज़ 1.6.0 इमेज में पहले से शामिल संस्करणों को आगे बढ़ाती है, हर एक को उसकी रिलीज़ के digest से जाँचा जाता है: DeepWorkPlan Vim 2.0.1, `agents` लेयर में coding-agents-kit 1.8.0, और herdr-peers 2.6.0। इंटरफ़ेस 2, Herdr 0.9.5, `dck` कमांड और `dck.toml` नहीं बदलते। `dck init` और `dck rebuild` चलाएँ ताकि image नए pins रखे।

- **एडिटर rebuild के साथ बदलता है।** [DeepWorkPlan Vim](/kit/vim) 2 अलग कुंजियों और सेटिंग्स वाला एक नया एडिटर है, जिसमें संस्करण 1 के प्लगइन, योजना के व्यू या Markdown प्रीव्यू नहीं हैं। इसे बाहर रखने के लिए `[layers]` के अंतर्गत `editor = false` सेट करें।
- **चित्र और ऑडियो।** `agents` लेयर के साथ, `ak image` और `ak audio` ChatGPT से साइन इन किए हुए Codex खाते के ज़रिए फ़ाइलें बनाते हैं; ऑडियो के लिए उस प्रोफ़ाइल में Sound प्लगइन भी चाहिए। इमेज न तो यह प्लगइन इंस्टॉल करती है और न ही `ffmpeg`, जिसकी ज़रूरत PNG और WAV के अलावा दूसरे फ़ॉर्मैट को होती है।

## सुरक्षा डिफ़ॉल्ट

- हर प्रकाशित port `127.0.0.1` से बाइंड होता है, जब तक `dck.toml` में `bind` सेट न हो।
- SSH पर git होस्ट के SSH agent से होकर जाता है — उसका socket, कभी कोई कुंजी फ़ाइल नहीं और कभी mount किया गया `~/.ssh` या `~/.gitconfig` नहीं, जब तक आपने अपनी होस्ट प्रोफ़ाइल में [`copy_keys`](#कंटेनर-के-अंदर-होस्ट-की-ssh-कुंजियाँ) चालू न किया हो। git पहचान `DCK_GIT_*` मानों से आती है, जिन्हें `dck setup` भरता है।
- SSH होस्ट कुंजियाँ runtime पर प्रति-प्रोजेक्ट volume में उत्पन्न की जाती हैं, कभी image में पहले से शामिल नहीं की जातीं; सर्वर केवल सार्वजनिक कुंजियाँ स्वीकार करता है, कोई root लॉगिन नहीं और कोई पासवर्ड नहीं।
- टेम्पलेट कोई `cap_add`, कोई `privileged` मोड और कोई Docker socket नहीं जोड़ता।
- हर डाउनलोड संस्करण पर पिन किया जाता है और checksum से सत्यापित होता है; base image digest पर पिन की जाती है।
- Herdr mesh, जो एक container के एजेंटों को दूसरों तक पहुँचने देता है, डिफ़ॉल्ट रूप से चालू है और kit के threat model में उसे बंद करने के तरीकों के साथ प्रलेखित है। होस्ट listener किसी चल रहे container के कोड को आपके रूप में होस्ट पर shell खोलने देता है: यह opt-in है, केवल loopback पर है, केवल dck कुंजी स्वीकार करता है और `dck host listener disable` से हट जाता है।

## टिप्पणियाँ

वैकल्पिक और कभी आवश्यक नहीं। एक रिपॉज़िटरी शून्य वैकल्पिक ऐडऑन के साथ पूरी तरह अनुरूप होती है। Linux और macOS होस्ट समर्थित हैं; containers के बीच mesh के लिए Docker Desktop आवश्यक है।
