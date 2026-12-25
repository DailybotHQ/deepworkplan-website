---
title: "DWP v8: spec-first, kapalı döngü"
description: "Deep Work Plan v8 spec-first planları, harness olarak depoyu, Loop engineering'i ve ölçülen verimliliği birleştirir; döngü onaylı planları tamamlar."
date: 2026-11-16
version: "v8 · Loop engineering"
kind: release
lang: tr
order: 0
featured: true
sourceLabel: "Skill v8.0.0 sürümü"
sourceUrl: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
sourceLinks:
  - label: "Skill v8.0.0 sürümü"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
  - label: "Skill v8.0.1 sürümü"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.1"
  - label: "Skill v8.0.6 sürümü"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.6"
  - label: "Skill v8.1.0 sürümü"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.0"
  - label: "Skill v8.1.1 sürümü"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.1"
  - label: "Skill v8.1.2 sürümü"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.2"
  - label: "Skill v8.1.3 sürümü"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.3"
  - label: "Skill v8.1.4 sürümü"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.4"
  - label: "Skill v8.1.5 sürümü"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.5"
  - label: "Skill v8.1.6 sürümü"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.6"
  - label: "Skill v8.1.7 sürümü"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.7"
  - label: "Skill v8.1.8 sürümü"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.8"
  - label: "Skill v8.2.0 sürümü"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.2.0"
  - label: "LOOP_ENGINEERING.md (v8 normatif)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/spec/LOOP_ENGINEERING.md"
  - label: "Belirtim okuyucusunda Loop engineering"
    url: "https://deepworkplan.com/spec/loop-engineering"
  - label: "plan-contract/v8 şeması"
    url: "https://deepworkplan.com/schema/plan-contract/v8.json"
  - label: "journal-event/v8 şeması"
    url: "https://deepworkplan.com/schema/journal-event/v8.json"
  - label: "plan-snapshot/v8 şeması"
    url: "https://deepworkplan.com/schema/plan-snapshot/v8.json"
  - label: "Plan kuyruğu yazıcısı (shared/queue.py)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/shared/queue.py"
  - label: "Skill v7.11.0 sürümü"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.11.0"
  - label: "Skill v7.12.0 sürümü"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.12.0"
  - label: "Skill v7.12.2 sürümü"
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

Deep Work Plan v8 dört fikri bir araya getirir: spec-first geliştirme, ajan harness'i olarak depo, Loop engineering ve ölçülen verimlilik. Çalışma cümlesi şöyledir: “Spec-first, loop-closed: depo harness'tir ve plan tamamlanana kadar kendi başına ilerler.”

## Dört sütun

1. **Spec-first.** Plan ve belirtimi, açık kabul ölçütleri ve doğrulama kapılarıyla kalıcı doğruluk kaynağıdır.
2. **Depo harness'tir.** Bağlam, araçlar, denetim kuralları ve devam ettirilebilir durum kodla birlikte bulunur; farklı ajanlar aynı depoda çalışabilir.
3. **Loop engineering.** Onaylanmış plan, kaydedilmiş yaşam döngüsünü tamamlanana kadar izleyebilir.
4. **Ölçülen verimlilik.** Verimlilik, yayımlanmış ölçüm yolu ile akış başına talimat baytları cinsinden raporlanır; token yüzdeleri çıkarımla üretilmez.

## Loop engineering ne demektir

Plan bir lideri ve sıralı halefleri kaydeder. Bir insan isteğe bağlı Herdr daemon'ını `herdr-peers autopilot --loop` ile başlatır; uyarılar yeni yetki vermeden liderden devam etmesini ister. Lider yoksa döngü, listelenmiş bir halefin devralmasını isteyebilir. Plan olayları paketin Dailybot bildiricisine ulaşabilir; fleet görünümü etkin makinelerdeki ajanları ve planları gösterir. Daemon'ı başlatma sorumluluğu insandadır ve Herdr addon'ı isteğe bağlıdır.

## Mekanizmaları içeren sürümler

Paketin v7.11.0 sağlamlaştırması ve v7.12.x plan kaydı ve bildirim sürümleri plan tarafındaki mekanizmaları sağlar. herdr-peers v1.3.x döngü, raporlama ve fleet görünümü ekler; v2.0.0 protocol 2 brain'ini ve kuyruk tüketicisini ekler. coding-agents-kit v1.3.0 pick-v2 başlatma sözleşmesini, v1.4.0 doğrulanmış güncelleyiciyi sağlar. herdr-peers v2.1.0 v8 yapılandırılmış blocker'larını okur; coding-agents-kit v1.5.0 yalnızca bildirilen token'ları ölçer. Paket 8.0.0 addon tanımlayıcıları herdr-peers v2.1.0, coding-agents-kit v1.5.0 ve devcontainer-kit v1.3.0 sürümlerini sabitler. Etiketli sürümler yukarıda bağlantılıdır. Paket bu isteğe bağlı addon'lar olmadan da çalışır.

## v8 sözleşmesi

8.0.0 sürümü DWP standardı 8.0.0'ı uygular. Yeni planlar `plan-contract/v8` ile oluşturulur; v7, v6 ve v5 planları kaydedilmiş nesillerini korur ve yalnızca açık `refine migrate` ile taşınır. v8 planları `plan-manifest/v7` çizgisini korur; mevcut planlar için `journal-event/v7` desteklenmeye devam eder. Normatif kaynak `LOOP_ENGINEERING.md` ve yayımlanmış üç şemadır.

- **`autonomy` bloğu.** `plan-contract/v8` içindeki isteğe bağlı, kapalı blok planın döngü yetkisini kaydeder: `stall_budget` (1–10, varsayılan 3), `promptable` panoları (varsayılan yalnızca lider), `notify` hedefleri (varsayılan yok), `brain` (varsayılan `false`) ve `queue` (`prompt-lead`, `launch` veya `none`, varsayılan `none`). Blok yoksa tüm varsayılanlar geçerlidir ve çözüm sorumlusu insandır.
- **Yapılandırılmış blocker'lar.** Bir blocker, `journal-event/v8` içindeki `blocker` olayıdır; yalnızca ledger helper üzerinden oluşturulur ve çözülür. Görev, neden, tek satır `needs`, zorunlu C1–C7 sınıfı ve isteğe bağlı resolver içerir. C1, C2, C5 ve C6 için `resolver: lead` reddedilir; döngü yalnızca planın kendisinin `resolver: lead` olarak işaretlediği blocker için liderden çözüm ister. `state.json`, etkin blocker ve türetilmiş `blocked` durumuyla `plan-snapshot/v8` olur; `PROGRESS.md` hedef, geçerli görev, sonraki eylem ve ihtiyaçlardan oluşan dört satırlı başlıkla başlar.
- **Plan kuyruğu.** `.dwp/queue.json` (`dwp-queue-v1`) yalnızca paketin `shared/queue.py` dosyası veya bir insan tarafından yazılır; onayda `create` plan ekler ve Herdr daemon'ı kuyruğu yalnızca okur. Kuyruk en fazla 64 plan tutar ve plan `parallel: true` ayarlamadıkça depo başına aynı anda tek plan çalıştırır. Bozuk kuyruk yaşam döngüsünü kesintiye uğratmaz.

## 8.1.0 sürümü: host döngüleri

8.1.0 sürümü eklemelidir. Bir plan artık tek bir ajanın kendi döngüsü içinde tamamlanana kadar çalışır: Claude Code `/loop`, Codex `/goal` veya `shared/loop.sh` üzerinden herhangi bir headless CLI (`claude -p`, `codex exec`, `gemini -p`, `cursor-agent -p`, `ak run`). Her tur, tam olarak bir eylemi adlandıran ve `loop: continue` ya da `loop: stop` ile biten sonraki eylem adımını (`dwp-next-action/v1`) çalıştırır; takılma kuralı boşa dönmek yerine bir blocker kaydeder. Bir daemon planları `dwp-plan-status/v1` üzerinden okur ve `plan-contract/v8` isteğe bağlı `tasks[].routing`, `autonomy.appointment` ve `autonomy.successor_kinds` alanlarını kazanır. Ölçülen: iki görevli bir plan `loop.sh` üzerinden `claude -p` ile 34 saniyede, `codex exec` ile 2 dakika 25 saniyede tamamlandı; etkileşimli `/loop` ve `/goal` oturumları ölçülmedi. Addon tanımlayıcıları herdr-peers v2.4.0, coding-agents-kit v1.6.0, devcontainer-kit v1.4.4, deepworkplan-vim v1.1.1, AI Diff Reviewer v3.4.0 ve Dailybot v3.25.1 sürümlerini sabitler.

## 8.1.1 sürümü: gözetimsiz döngü düzeltmeleri

8.1.1 sürümü, döngü yüzeylerinin bağımsız bir denetiminden çıkan bir yamadır. Bir v8 planı, korumalı kapanışı hâlâ bekliyorken artık tamamlanmış görünmez; `plan_status` ve `next_action` tek bir tamamlanma denetimini paylaşır. Takılma artık bir ilerleme parmak iziyle ölçülür ve `dwp-next-action/v1` içindeki eklemeli `progress` alanıyla sunulur; böylece retler ve başarısız kapı çalıştırmaları artık ilerleme gibi görünmez. Herdr dışında her `loop.sh` çalıştırması bir oturum kimliği alır; böylece sonraki çalıştırma bir devri kabul edebilir ve döngünün boşta kalma bütçesi varsayılan olarak planın `autonomy.stall_budget` değerini kullanır. Tamamlanana kadar headless çalıştırmalar `claude -p`, `codex exec`, `cursor-agent -p`, `ak run claude --pick` ve Antigravity'nin `agy -p` aracıyla doğrulandı; test hesabı oturum açamadığı için Gemini CLI çalıştırması iddia edilmez. Ajan yazımı artık soyut katmanı bir ajanın `model:` alanına yazmaz ve verify bunu yapan bir ajan için uyarır. AI Diff Reviewer tanımlayıcısı v3.4.1'e geçer. 8.1.2 sürümü yalnızca Dailybot tanımlayıcısını değiştirir; tanımlayıcı aynı arayüz ve 18 yetenekle v3.25.2'ye geçer. 8.1.3 sürümü, sonraki eylem adımının bir tamamlanmanın ihtiyaçlarında hiç değerlendirilmemiş ya da görev başlamadan önce değerlendirilmiş bir değişmezi adlandırmasını sağlar ve zamanlayıcının hazır denetiminin görevleri yalnızca sıraladığını, durma noktalarının ise authorize ve complete olduğunu belirtir; arayüz değişikliği yoktur. 8.1.4 sürümü, her açık devretmeyi bekleyen kapanışın ayrı bir kalemi olarak sayar ve tüm addon tanımlayıcılarını dalganın son sürümlerine geçirir: herdr-peers v2.4.2, coding-agents-kit v1.6.1, devcontainer-kit v1.5.0 ve deepworkplan-vim v1.1.2. 8.1.5 sürümü, addon tanımlayıcılarını sonraki yamalara geçirir: coding-agents-kit v1.6.2, devcontainer-kit v1.5.1, deepworkplan-vim v1.1.4, Dailybot v3.25.6 ve AI Diff Reviewer v3.4.4.

## 8.1.6 sürümü: doğrulama boşlukları kapatıldı

8.1.6 sürümü doğrulama boşluklarını kapatır. `ledger.py gate`, gözlenen kanıtı yalnızca görevin `gate_intent` alanının ölçüt için bildirdiği kontrol için kaydeder ve karşılaştırmayı shell sözcükleri olarak yapar; başka herhangi bir komut reddedilir ve hiçbir şey kaydedilmez, böyle bir çalıştırmayı zaten içeren bir journal ise uygunluk denetiminden geçemez. Bir v8 planı, Final Review’u borçlu kaldığı sürece asla bitmiş olarak bildirilmez: sonraki eylem adımının `done` çıktısı eklemeli `final_review` alanını (`owed` veya `recorded`) taşır ve inceleme hâlâ borçluyken `loop.sh`, planı tamamlanmış olarak bildirmek yerine agent’ı bir kez Final Review istemiyle çalıştırır ve 7 koduyla çıkar. Bu çıktıyı `dwp-next-action/v1` şemasının daha eski bir kopyasına göre doğrulayan bir tüketici o kopyayı yenilemelidir. Bir v8 sözleşmesinin `materialize` adımı, birebir isteği içeren `analysis_results/HUMAN_NOTE.md` dosyasını gerektirir ve rehberli inceleme materyalizasyondan önce tanımlanır. Taşınabilirlik iddiaları her agent için kanıt düzeyini belirtir ve sürüm otomasyonu kurulumu `--force` seçeneğini reddeden skills CLI 1.11.0 ile yapar. 8.1.7 sürümü addon tanımlayıcılarını coding-agents-kit v1.7.0, devcontainer-kit v1.5.2 ve Dailybot v3.25.7 sürümlerine taşır. 8.1.8 sürümü yalnızca tanımlayıcıların sabitlediği sürümleri değiştirir: herdr-peers v2.4.3, AI Diff Reviewer v3.4.5, coding-agents-kit v1.7.1 ve devcontainer-kit v1.5.3.

## 8.2.0 sürümü: görseller ve ses, ve yeni bir düzenleyici

8.2.0 sürümü, dört addon ürününün yeni sürümlerini destekler; hiçbir sözleşme veya şema değişmez. Tanımlayıcılar coding-agents-kit v1.8.0, herdr-peers v2.6.0, deepworkplan-vim v2.0.1 ve devcontainer-kit v1.6.0 sürümlerini sabitler.

- **Bir planda görseller ve ses.** Üretilecek dosyaları adlandıran bir görev, bunları `ak image` veya `ak audio` ile bir Codex hesabına ürettirebilir ya da Herdr üzerinden bir eş agent'tan isteyebilir. Bunun için planın `agent_delegation` yetkisi ve ChatGPT ile oturum açılmış bir Codex hesabı gerekir; ses için ayrıca Sound eklentisi gerekir. Kit, bir dosyanın eksiksiz olduğunu denetler; doğru göründüğünü ya da duyulduğunu değil.
- **Devam turları.** Görev hâlâ açıkken bir lider, başsız bir delegeye aynı worktree içinde `ak run --resume` ile düzeltme gönderebilir.
- **DeepWorkPlan Vim 2**, agent'ların neyi değiştirdiğini incelemek için MIT lisanslı ve eklentisiz yeni bir düzenleyicidir. Plan tarayıcısı, şeritler görünümü ya da Markdown önizlemesi yoktur; bu yüzden bir agent, 1. sürüm kurulumunu ancak açık bir evet aldıktan sonra yükseltir.
- **Windows.** herdr-peers yardımcı aracı ve autopilot'u orada yerel olarak çalışır.
- **Daha açık bir uyarı.** Arayüzü pack tarafından desteklenmeyen kurulu bir `vim` veya `devcontainer` ürünü artık uyarısını verir; önceden sessiz kalıyordu.

Son v7 sürümü **7.12.2** idi.

Yüklü skill sürümü: **8.2.0**.
