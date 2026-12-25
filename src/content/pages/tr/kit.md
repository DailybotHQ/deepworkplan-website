---
title: "Deep Work Plan kiti"
description: "Skill ve dokuz alt skill'i, komutlar, ajan adaptörleri, onboarding hazır ayarları, tercihe dayalı eklentiler ve örnekler — Deep Work Plan'i her yerde çalıştırılabilir kılan her şey."
lastUpdated: 2026-11-16
---

Deep Work Plan’in dört temel direği vardır: önce spesifikasyon, depo harness’tir, loop engineering ve ölçülmüş verimlilik. Eklentiler ve entegrasyonlar harness’i ve döngüyü genişletebilir; metodoloji tek başına da çalışır.

## Deep Work Plan kiti

Kit, metodolojiyi uygulamada çalıştırmak için ihtiyacınız olan her şeydir.
`DailybotHQ/deepworkplan-skill` üzerinden kurulur:

```bash
npx --yes skills add https://github.com/DailybotHQ/deepworkplan-skill/tree/v8.2.0 --skill deepworkplan -y
```

Güncel 8.x paketi yeni planları varsayılan olarak v8 sözleşmesiyle (`plan-contract/v8`) oluşturur. v7, v6 ve v5 planları kayıtlı nesillerini korur; geçiş yalnızca açık bir `refine` geçişiyle yapılır.

### Skill ve alt skill'leri

Deep Work Plan skill'i, bir yönlendirici ile dokuz alt skill'den oluşur:

- **create** — bir hedefi yapılandırılmış bir plana ayrıştırır (`/dwp-create`).
- **execute** — bir planı görev görev çalıştırır, her kapıyı doğrular (`/dwp-execute`).
- **refine** — tamamlanmış işi korurken görev ekler, çıkarır veya yeniden sıralar (`/dwp-refine`).
- **resume** — durumu yeniden oluşturur ve kesintiye uğramış bir planı sürdürür (`/dwp-resume`).
- **status** — değişiklik yapmadan ilerlemeyi raporlar (`/dwp-status`).
- **verify** — depo ve plan uyumluluğunu nesnel olarak denetler (`/dwp-verify`).
- **onboard** — bir depoyu AI-first hâle getirir (`/deepworkplan-onboard`).
- **author** — deponun kendi skill'lerini, ajanlarını ve komutlarını oluşturur veya geliştirir (`/skill-create`, `/agent-create`).
- **upgrade** — yüklü bir skill'i güvenli biçimde yeni bir sürüme taşır (`/dwp-upgrade`).

### Komutlar

İnce eğik çizgi komutları, alt skill'lere ve eklentilere yetki devreder:

- `dwp-create`, `dwp-execute`, `dwp-refine`, `dwp-resume`, `dwp-status`, `dwp-verify`, `dwp-upgrade` — plan-yürüt-doğrula döngüsü.
- `skill-create`, `agent-create` — author alt skill'ine yetki devreder.
- `lib-upgrade` — dependency-upgrade eklentisine yetki devreder (yalnızca o eklenti kabul edildiğinde kurulur).

### Adaptörler

Claude Code, Cursor, OpenAI Codex, GitHub Copilot, Google Gemini, OpenCode, Windsurf, Cline, Antigravity, OpenClaw, Hermes ve bulut/arka plan ajanları (Claude Code uzak görevleri, Codex cloud, Jules-class) için ince, ajan başına entegrasyonlar. OpenClaw ve Hermes, kalp atışı veya cron zamanlamasıyla yönlendirilen gözetimsiz yürütme profili altında planları çalıştıran otonom ajan platformlarıdır.

### Onboarding hazır ayarları

Onboarding akışının dokümanları, skill'leri ve doğrulama komutlarını uyarlamak için kullandığı, yığına özgü akıl yürütme kılavuzları — asla şablonlar değil. Altı hazır ayar: Django, Vue + Vite, Astro/Svelte, Node/TS servisi, Python paketi/CLI ve genel bir yedek.

### Eklentiler (tercihe dayalı)

Onboarding akışının bir depoya katmanladığı yetenekler. Yedisi isteğe bağlıdır ve asla AI-first temel hattının bir parçası değildir; AI Diff Reviewer yerel incelemesi 2.3.0 standardından itibaren gereklidir:

- **Devcontainer** — kalıcı AI-CLI kimlik doğrulaması içeren, yeniden üretilebilir, yalıtılmış bir geliştirme konteyneri.
- **Dailybot** — Dailybot kullanan ekipler için plan yaşam döngüsü raporlaması (başlangıç, önemli görev, engellenme, tamamlanma) ve tam Dailybot agent skill'ine erişim (3.25.7: sohbet, check-in'ler, formlar, ask AI, Plan, depo başına API anahtarları ve daha fazlası).
- **Dependency upgrade** — paket yöneticisinden bağımsız, gruplanmış, doğrulanmış, geri alınabilir yükseltmeler.
- **Design system** — deponun gerçek tasarım kaynağından akıl yürütülen, arayüz kapsamlı bir `DESIGN.md` (`docs/DESIGN.md` konumunda, `AGENTS.md`'den başvurulan); görsel UI, stilize CLI çıktısı ve konuşma tabanlı mesajlaşma için profillerle; böylece ajanlar markaya uygun arayüz çıktısı üretir; bir tasarım sistemi saptandığında teklif zorunludur ama kurulum kabul ile sınırlıdır — görsel profil saptandığında güçlü biçimde önerilir, CLI ve konuşma profilleri saptandığında önerilir ve her zaman sorulur.
- **AI Diff Reviewer** — gerekli yerel inceleme: onboarding, [AI Diff Reviewer](https://github.com/DailybotHQ/ai-diff-reviewer) v3 + `.review/extension.md` kurar ve her Final Review'in güvenlik incelemesi onu çalıştırır; isteğe bağlı Flow B, aynı uzantıyı paylaşan bir CI PR birleştirme kapısı ekler — açıkça sunulur, istenmeden asla kurulmaz.
- **[Herdr](/tr/kit/herdr)** — etkileşimli devretme: bir plan, sınırlı bir görevi başka bir Herdr panelindeki bir kodlama ajanına devreder ve onun tek yetkili yanıtını kaydeder.
- **[DeepWorkPlan Vim](/tr/kit/vim)** — Kodlama ajanlarının neyi değiştirdiğini incelemek için terminal düzenleyicisi: dosya gezgini, dosya bulucu ve yan yana git farkı.
- **[Agentkit](/tr/kit/agentkit)** — her terminal kodlama ajanı için tek bir `ak` komutu ve sınırlı plan görevlerinin arayüzsüz (headless) devredilmesi.

### Ekosistem

**Metodoloji tek başına çalışır. Eklentiler onu güçlendirir.** Her eklenti, Deep Work Plan skill'i içinde ince bir entegrasyon katmanıdır; kendi deposu, sürümü ve arayüz sürümü olan bir ürüne etiketle sabitlenir. Her ürün Deep Work Plan olmadan çalışır ve hiçbir eklenti zorunlu değildir.

- **Deep Work Plan skill'i** — Planları oluşturur, yürütür, doğrular, sürdürür ve iyileştirir. Hiçbir eklenti gerektirmez.
- **[herdr](/tr/kit/herdr)** — Herhangi bir makinede Herdr panellerindeki eşler: tek bir yetkili yanıtla etkileşimli devretme. Sabitlenen sürüm `herdr-peers@v2.6.0`.
- **[agentkit](/tr/kit/agentkit)** — Her terminal kodlama ajanı için tek bir ak komutu: devre dışı bırakılabilen varsayılan özerklik ve bir worktree içinde başsız devretme. Sabitlenen sürüm `coding-agents-kit@v1.8.0`.
- **[devcontainer](/tr/kit/devcontainer)** — Tek bir şablondan her deponun kendi geliştirme konteyneri: ajanlar ak üzerinden, iki yönlü Herdr, SSH anahtarları yalnızca açıkça etkinleştirilirse. Sabitlenen sürüm `devcontainer-kit@v1.6.0`.
- **[vim](/tr/kit/vim)** — Ajanların neyi değiştirdiğini incelemek için terminal düzenleyicisi: gezgin, bulucu ve yan yana fark. Sabitlenen sürüm `deepworkplan-vim@v2.0.1`.

Eklenti kayıt defteri ve tanımlayıcılar Deep Work Plan v8 ile sunulur: `v8.2.0`

### Örnekler

İşlenmiş, önce-sonra anlatımları.

- [Kite göz atın](/kit)
- [Hızlı başlangıç](/quickstart)
- [Örnekleri görün](/examples)
