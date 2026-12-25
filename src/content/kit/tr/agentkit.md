---
title: Agentkit
description: "Her terminal kodlama ajanı için tek komut: profil başına bir hesap, en çok kapasiteli hesap için ak pick, kapatılabilen özerklik ve başsız çalıştırmalar."
kind: addon
lang: tr
order: 8
---

# Agentkit eklentisi

Her terminal kodlama agent'ının bir oturumu sürdürmek için kendi bayrakları, ikinci bir hesabı ayrı tutmak için kendi yolu, kendi başsız (headless) modu ve izin istemlerini atlamak için kendi anahtarı vardır. **[coding-agents-kit](https://github.com/DailybotHQ/coding-agents-kit)**, hepsinin üzerine tek bir komut yüzeyi koyar: `ak <kind> [@profile]`.

Bu eklenti, kiti **DWP v8**'ye (paket `v8.2.0`) **başsız** devretme taşıması olarak entegre eder. İsteğe bağlıdır: o olmadan her görev, tıpkı önceden olduğu gibi mevcut oturumda çalışır. Kitin kendisi, Deep Work Plan olmadan da çalışan bir MIT ürünüdür.

Deep Work Plan’in dört temel direği vardır: önce spesifikasyon, depo harness’tir, loop engineering ve ölçülmüş verimlilik. Eklentiler ve entegrasyonlar harness’i ve döngüyü genişletebilir; metodoloji tek başına da çalışır.

## Kitin size sundukları

- **Her CLI için tek bir söz dizimi.** `ak claude`, `ak codex`, `ak cursor`, `ak opencode`, `ak pi`, `ak cline`, `ak grok` ve `ak antigravity`, ayrıca sağlayıcı rotaları (Z.AI GLM, Azure OpenAI, xAI ve Gemini API), aynı oturum bayraklarıyla: `-c` sürdürür, `-r <id>` devam ettirir.
- **Profiller.** `ak claude @work`, ikinci bir hesabı birincisinden ayrı tutulan kendi ana dizininde çalıştırır.
- **Başsız çalıştırmalar.** `ak run <kind> -- "<prompt>"` tek bir istemi etkileşimsiz olarak çalıştırır ve belgelenmiş bir çıkış kodu döndürür; isteğe bağlı olarak tek bir JSON nesnesi biçiminde.
- **Görseller ve ses.** `ak image`, `ak audio` ve `ak media`, herhangi bir agent'ın ya da betiğin bir Codex hesabından medya dosyaları almasını sağlar ([nasıl çalışır](#görseller-ve-ses)).
- **Bir doktor.** `ak doctor --json`, hangi CLI'ların kurulu olduğunu, profilleri ve ayarlanmış anahtarların adlarını raporlar — değerlerini asla.
- **Doğrulanmış kurulumlar.** `ak install <cli>`, eksik bir CLI'ı sağlayıcısının resmî kanalından sabitlenmiş bir sürümde kurar ve sabitlenmiş bir sha256 değerine ya da npm kayıt defterinin bütünlük bilgisine karşı doğrular.
- **Tanıdık adlar.** Siz açana kadar kapalı kalan iki takma ad ön ayarı: `classic` (`claudex`, `codexx`, `cursorx`, `opencodex`, `pix`, `clinex`, `grokx`) ve `providers` (`claude-glm`, `codex-azure`, `codex-xai`, `pi-glm`, …); her biri bir `ak <kind>` komutudur.

## Hesaplar, kota ve hesap seçimi

`v1.0.1` sürümünden itibaren her profil — `@default` dahil — profiller kökü altındaki kendi dizininde bağımsız bir hesaptır; bu da durum sızıntısını ve kimlik bilgisi çakışmalarını önler. `ak profiles` bunları oturum durumları ve anahtarlarının adlarıyla listeler; `ak profiles --json` aynı listeyi araçlara verir (şema `profiles-v1`). `v0.5.1` sürümünden itibaren Claude Code token'ının gerçekte nerede olduğunu — `file`, `keychain` (macOS), `none` ya da `unknown` — yalnızca varlığına bakarak, gizli bilgiyi asla okumadan bildirir; ayrıca Linux'ta, bir konteynerde ya da bir Linux ana makinesinde bir Cursor oturumunu tanır. `v0.5.2` sürümünden itibaren `AGENTKIT_DEFAULT_PROFILE_<CLI>`, yalın bir `ak <cli>` komutunun kullandığı hesabı belirler (konumsal bir `@profile` yine önceliklidir); bir dev container, paylaştığı ana makine hesabını bu şekilde seçer. `v0.5.3` sürümünden itibaren, başka bir makineyle paylaşılan bir Codex home dizini bu makinede olmayan bir arka plan daemon'u kaydettiğinde `ak codex`, `--no-daemon` ekler.

`ak usage` (ayrıca `ak status`), kitin tanıdığı her CLI'nin her hesabını, kendi CLI'sinin altında hesap ve profil başına bir satırla listeler: Claude Code abonelikleri (5 saatlik, haftalık ve model başına pencereler), ChatGPT ile Codex oturumları, Z.AI kodlama planı anahtarları ve `v0.7.0` sürümünden beri Linux'ta ve konteynerlerde Antigravity Google oturumları (agy'nin kendi `/usage` panelindeki beş saatlik ve haftalık pencereler) için canlı kota gösterir. Kotası okunamayan bir hesabın da satırı vardır: nasıl bağlandığı ve nedeniyle birlikte `n/d` — Cursor, Grok, xAI, Azure OpenAI, bir Gemini API anahtarı ya da macOS Anahtar Zinciri'nde tutulan bir Antigravity oturumu — veya oturumunu açan komutla birlikte `no login`; böylece tablo her CLI'nin hangi hesaplarının bağlı olduğunu da gösterir. Salt okunurdur: hiçbir oturumu yenilemez, hiçbir token yazdırmaz ve bir profilin altına hiçbir şey yazmaz. `--json` aynı listeyi araçlara verir (şema `usage-v1`). Kullanım uç noktaları sağlayıcılara özgü ve resmî olmayan uç noktalardır.

`ak pick <kind>` aynı satırları okur ve en çok boş kapasiteye sahip hesabı belirtir. `--count N` en iyisinden başlayarak en fazla N hesap döndürür; `--exclude @<profile>` meşgul bir hesabı dışarıda tutar; `--model` tek bir modelin haftalık penceresini sayar; `--need 5h:40` o kadar kapasite olmadan seçim yapmayı reddeder. `--json`, `pick-v1` şemasını verir.

```bash
ak usage                   # her hesabın ve profilin kotası
ak pick claude --count 3   # en çok kapasiteye sahip üç Claude hesabı
ak claude @work --trust-cwd  # ikinci bir hesap, klasöre önceden güvenilmiş
ak profiles --json         # araçlar için profiles-v1
ak setup verify            # her biri kendi onarım komutuyla sıralı kontroller
```

`--trust-cwd` (veya `AGENTKIT_TRUST_CWD=1`), agent'ın başladığı klasöre önceden güvenir; böylece Claude Code ve Codex klasör güveni ekranı olmadan açılır. `ak setup probe | verify | docker`, `agentkit-setup` skill'i tarafından yönlendirilen salt okunur bir yardımcıdır: makineyi inceler, kurulumu doğrular ve etikete sabitlenmiş, doğrulanmış bir konteyner tarifi üretir.

## Birkaç agent, birkaç hesap

`agentkit-orchestrate` skill'i (`ak --skill orchestrate`), bir agent'a işi birkaç agent'a, hesaba ve sağlayıcıya dağıtmayı öğretir. Kit 1.6.0'dan beri elle kurulan bir döngü yerine iki komut kullanır: `ak run <kind> --pick --failover N`, `ak pick`'in adlandırdığı hesapta tek bir başsız delege çalıştırır ve yalnızca deneme hiç başlamadığında ya da yeni bir kullanım okuması hesabın tükendiğini gösterdiğinde başka bir hesaba (veya `--fallback` ile başka bir türe) geçer; `ak fanout run --tasks FILE`, N görevi N şerit olarak, her birini yeni bir dalda kendi git worktree'sinde çalıştırır ve tek bir `fanout-v1` sonucu yazdırır. Her sonucu yine deponun kendi kapısı denetler. `ak fanout` asla birleştirmez, push etmez veya rebase yapmaz; `ak fanout clean` ise aksi söylenmedikçe commit edilmemiş işi ve birleştirilmemiş commit'leri korur. Kit gözlemler, hesaplar ve çalıştırır; asla zamanlama yapmaz. Kararı lider verir — siz ya da görevlendirdiğiniz bir agent — yalnızca kendi hesaplarınızı kullanarak ve her sağlayıcının koşulları içinde kalarak.

Uzun, etkileşimli şeritlerde her şerit, kendi hesabıyla bir [Herdr](/kit/herdr) bölmesinde çalışır. [Birçok ajanı çalıştırmak](/methodology/06-orchestration) metodoloji bölümü tüm modeli açıklar: bir lider ve şeritleri, boş kapasiteye göre seçilen hesaplar, herdr-peers koordinasyonu ve depo başına tek dal ve tek sürüm; [Sürü özerkliği](/tr/methodology/07-swarm-autonomy) buna kapasite kontrollerini, devri ve liderin halefiyetini ekler.

## Kapasite ve kiralamalar

`v0.6.0` sürümünden itibaren bir agent, kendi hesabında ne kadar yer kaldığını her görev sınırında ucuza sorabilir — bir sürünün, bir hesap tükenmeden önce işi devretmesini sağlayan sinyal budur ([Sürü özerkliği](/tr/methodology/07-swarm-autonomy)).

- **`ak capacity --self --json`** (şema `capacity-v1`), çalışan hesabın `headroom_pct` değerini, `binding_window`, `resets_at` alanlarını ve bir `verdict` verir: `ok`, `low` (%25 veya daha az), `critical` (%10 veya daha az ya da hız sınırına takılmış) veya `unknown` (kota kaynağı yok: Cursor, Grok veya macOS'ta Antigravity). `ak pick` ile aynı hesabı kullanır, bu yüzden ikisi asla çelişmez; 300 saniye tutulan bir kullanım önbelleğini okur (`--max-age`), böylece her görev sınırındaki kontrol ucuz kalır. `--self`, `ak` komutunun başlattığı hesabı çözer; bir `ak` başlatması dışında 3 koduyla çıkar ve asla tahmin yürütmez. `ak usage` yine canlı okur ve önbelleği yeniler.
- **Eşikler ve tatbikatlar.** `AGENTKIT_CAPACITY_LOW` ve `AGENTKIT_CAPACITY_CRITICAL` (ya da `--low` ve `--critical`) eşikleri değiştirir. `AGENTKIT_CAPACITY_CAP=@<profile>=<pct>` bir okumayı yalnızca düşürebilir — bir tatbikat bir hesabı bu yolla yoksul gösterir — ve bir hesabı asla olduğundan zengin gösteremez.
- **`ak lease <kind> @<profile> --owner <addr>`** bir hesabı tek bir şerit için tutar; `ak lease release …`, bir halef devri kabul ettikten sonra onu serbest bırakır ve `ak lease ls` kiralamaları listeler (şema `leases-v1`). Bir Codex profili tek bir kiralama alır — kimlik doğrulama dosyası başına tek yazıcı — ve bir kiralamayı yalnızca sahibi serbest bırakır. Kiralamaların süresi dolar; bunlar sayılardan, profil adlarından ve bölme adreslerinden oluşan tavsiye niteliğinde kayıtlardır, asla bir kimlik bilgisi değildir.
- **`ak pick <kind> --owner <lead>`**, sahibin kendi kiralamaları da dahil olmak üzere her etkin kiralamayı sayar: adayları `headroom / (1 + leases)` ile sıralar ve kiralanmış bir Codex hesabını, sahibine bile, asla önermez. `--reuse @<profile>`, sahibin kendi kiralamalarından birini, örneğin bir şeridin halefine devreder. `--owner` olmadan sıralama değişmez.

```bash
ak capacity --self --json                        # bu agent'ın kendi yeri ve kararı
ak lease claude @work --owner local:w2:p1        # bir hesabı bir şerit için tut
ak pick codex --owner local:w1:p1 --count 2      # başkalarına kiralanmış hesapları atla
```

İş yalnızca plan için bildirdiğiniz hesaplar arasında, her sağlayıcının koşulları içinde hareket eder: hiçbir agent hesap oluşturmaz, oturum yenilemez ya da bir Codex sıfırlamasını harcamaz. Deep Work Plan paketi kararı kendi yardımcısıyla okur ve onu devam et, hazırlan ya da devret kararına dönüştürür; kit olmadan ya da daha eski bir kitle kapasite asla ok olarak değil, bilinmiyor olarak raporlanır.

## Görseller ve ses

Kit 1.8.0'dan itibaren herhangi bir agent ya da betik, bir Codex hesabından görsel ve ses isteyebilir. Codex bunları kendi oturumuyla üretir; `ak` dosyaları denetler, istediğiniz yere koyar ve yollarını yazdırır. Bugün üretim yapan tek agent Codex'tir.

```bash
ak image -o hero.png --aspect 16:9 -- "A lighthouse at dusk, flat illustration, no text"
ak audio -o ding.mp3 --type sfx --seconds 2 -- "One soft bell, close and dry"
ak media -o cover.png -o theme.mp3 -- "A cover and a short theme for a podcast about the sea"
ak media check --json   # hangi hesaplar üretebilir ve ne eksik
```

**Gerekenler**

- Görseller için: ChatGPT ile oturum açılmış bir Codex hesabı.
- Ses için: ayrıca her profile bir kez kurulan Sound eklentisi (`audiogen`). `ak codex @work` ile açın, ardından `/plugins` yazın ve Sound'u seçin. `ak` asla sizin yerinize eklenti kurmaz ya da oturum açmaz.
- PNG ve WAV dışındaki tüm biçimler için `ffmpeg`.

**Ne beklemelisiniz**

- `ak`, bir dosyanın eksiksiz olduğunu ve adının belirttiği biçimde olduğunu kanıtlar. Nasıl göründüğünü ya da duyulduğunu değerlendirmez: sonucu kendiniz kontrol edin.
- Var olan bir dosya, `--overwrite` olmadan asla değiştirilmez. `--skip-existing` geçerli dosyaları korur ve yalnızca eksik olanları üretir.
- Her üretim hesabın kendi limitlerinden düşer; bu yüzden hiçbir şey kendiliğinden yeniden denenmez.
- Üretimi yapan agent, izin duruşu ne olursa olsun yalnızca özel bir iş klasörüne yazabilir.
- Tek bir istek en fazla 8 görsel, 8 referans dosyası (`--ref`) ve 180 saniye ses kabul eder. `ak media batch FILE`, aynı anda en fazla 4 tane olmak üzere 32'ye kadar iş çalıştırır.
- `--new-voice`, agent'ın hesapta bir konuşma sesi oluşturup kaydetmesine izin verir. Bu bayrak olmadan, yeni bir konuşma sesi gerektiren istek `blocked` olarak durur.

Başka bir bölmede zaten açık olan bir Codex agent'ından istemek için `ak media brief` isteği yazar, `ak media verify` ise döndürdüğü dosyaları denetler. Tüm seçenekler kitin [medya kılavuzunda](https://github.com/DailybotHQ/coding-agents-kit/blob/v1.8.0/docs/media.md) yer alır.

## Kurulum

```bash
git clone --branch v1.8.0 https://github.com/DailybotHQ/coding-agents-kit && ./coding-agents-kit/install.sh
ak doctor
```

Gereksinimler: macOS veya Linux üzerinde `bash` ve `python3` 3.9 veya daha yenisi; başka hiçbir şey. Windows `install.ps1` kullanır. `v1.8.0` sürümüne sabitleyin: `v0.2.0` ve `v0.2.1` desteklenmez. Bir sürümü `SHA256SUMS` varlığıyla doğrulayın.

| Öğe | Değer |
|---|---|
| Ürün | `DailybotHQ/coding-agents-kit`, `v1.8.0` etiketi, arayüz 1 |
| Kayıt defteri anahtarı | `.dwp/config.json` içinde `agentkit` |
| Taşıma | başsız: her delege için ayrılmış bir git worktree'de bir `ak run` |
| Sağladıkları | `subagents`, `cancel_children`, `model_routing` |
| Gerektirdiği | plan sözleşmesinin `agent_delegation` yetkisi |

**`v1.0.0` sürümünden beri kararlı.** Kitin genel arayüzü anlamsal sürümlemeyi izler ve yalnızca yeni bir ana sürümde uyumsuz biçimde değişir: komut yüzeyi (`providers.toml` içindeki her tür için `ak <kind> [@profile]` ve belgelenmiş bayraklarıyla her fiil), izin duruşu, arayüz 1 (`ak doctor --json`, `ak env`, `ak run` söz dizimi ve zarfı), JSON şemaları (`doctor-v1`, `usage-v1`, `pick-v1`, `capacity-v1`, `leases-v1`, `profiles-v1`, `setup-probe-v1`, `setup-verify-v1`) ile kurulu düzen ve env dosyası değişken adları. `v1.0.0`, `v0.7.1` sürümüne göre hiçbir komutu, bayrağı, anahtarı ya da şemayı değiştirmez.

1.2.0 sürümü **`ak last`** ekler: her etkileşimli başlatma, çalışma dizinine göre kendi kind ve profilini kaydeder; `ak last` onu herhangi bir terminalde `-c` ile yeniden başlatır (orada en yeni oturumu sürdürür), `ak last -r` o hesapta CLI seçicisini açar, `ak last ls` kaydı listeler. Bir Herdr bölmesi içinde yapılan başlatma, Herdr'in veya makinenin yeniden başlamasını da atlatır: bölme aynı hesapla `ak --resume` üzerinden geri gelir, anahtarı env dosyasından gelir ve izin durumu korunur (`AGENTKIT_HERDR_RESUME=0` kapatır).

Kit v1.3.0 (arayüz 1 değişmedi) **pick-v2** ekler: `ak pick --kinds codex,claude` kind'ler arasında sıralar, `--model-for KIND=NAME` kind başına modeli geçersiz kılar, `--json` başlatma sözleşmesini döndürür — `launch.permissions` (`auto` veya `ask`) ile `launch.argv` ve bir `qualifies: false` biçimi. `--model`, her CLI'nin kendi bayrağına eşlenen bir baş bayrak olur (codex `-m`) — `--model`'i olduğu gibi ileten betikler için bir davranış değişikliğidir.

Kit v1.4.0 (arayüz 1 değişmedi) **`ak update`** ekler — yalnızca insan tarafından çağrılır: bir CLI'ı `ak install` doğrulamasıyla satıcının en yeni sürümüne taşır — keşfeder, doğrular, kurar ve bu kitin `providers.toml` dosyasını atomik olarak yeniden sabitler (bir `.bak` tutulur). `--take-over`, satıcı tarafından yönetilen bir sembolik bağlantıyı değiştirmek için zorunludur; sürüm düşürmeler adıyla belirtilmedikçe reddedilir ve güncelleme, PATH yeni sürümü çözdüğünde sayılır.

## coding-agents-kit 1.5.0'dan itibaren (arayüz 1)

Bu sürüm, `ak run --json` çıktısına yalnızca CLI tarafından bildirilen sayımları içeren `tokens` alanını ekler (`input`, `output`, `cache_read`, `cache_write` ve `total`). Bildirilmeyen değerler `null` kalır; kit bunları asla tahmin etmez. `ak usage --json` çıktısına `runs`, `tokens` ve `coverage` alanlarını içeren bir `advisory` bloğu eklenir. Bu bilgi amaçlıdır; sağlayıcı kota pencerelerini, kapasite kararını veya `ak pick` uygunluğunu değiştirmez.

`--ask` veya `AGENTKIT_PERMISSIONS=ask` etkinken `ak`, her CLI'nin açık ask modunu artık zorunlu kılar; ask bayrağı olmayan CLI'ler değişmez. Bu devre dışı bırakma etkinken pick-v2 `launch.argv`'nin sonuna `--ask` ekler. herdr-peers (v2.0.2) ve sonrası bu sondaki argümanı kabul eder; v2.0.1 reddeder.

## coding-agents-kit 1.5.1'den itibaren (arayüz 1)

Bu bir yama sürümüdür; `ak doctor --json` biçimi değişmez. `ak install` ve `ak update` artık npm CLI'larını `--include=optional` ile kurar; böylece Codex her platforma özgü yerel ikili dosyasını korur. Kurulan bir CLI başlamalıdır (`--version` 0 ile çıkar, anahtar değişkenleri olmadan denenir); aksi halde `ak` onu bir kez yeniden kurar, ardından kurulumu CLI'ın kendi hatasıyla başarısız olarak bildirir. `ak doctor`, bulunan ama başlamayan bir CLI'ı işaretler ve onarımı belirtir.

## coding-agents-kit 1.6.0'dan itibaren (arayüz 1)

Her değişiklik eklemelidir; yeni bayraklar olmadan `ak run` zarfı, her CLI'ın aldığı argv ve çıkış kodları değişmez.

- **`ak run --pick`** kendi hesabını seçer; `--failover N` (0–3), `--fallback KIND,…`, deneme başına bir kiralama için `--owner ADDR` ve `--exclude @profile` seçeneklerini sunar. Yalnızca `--cwd` tam olarak bırakıldığı gibi duran bir git çalışma ağacıysa sonraki seçeneğe geçer; düz bir başarısızlık veya zaman aşımı asla yeniden denenmez.
- **`ak fanout run|ls|clean`**, N görevi kendi worktree'lerinde N paralel şerit olarak çalıştırır ve tek bir `fanout-v1` sonucu yazdırır.
- **`ak ps [--all] [--json]`**, çalışan etkileşimli oturumları ve her birinin kullandığı hesabı (`sessions-v1`) bir sağlayıcıyı sorgulamadan listeler; herdr-peers 2.4.0, fleet haritasında hesapları ve kullanımı göstermek için bunu okur.
- **Bildirilmiş bir hesap havuzu**: `--only @a,@b` veya `AGENTKIT_POOL`, failover dahil her seçimi bu profillerin içinde tutar.
- `~/.config/agentkit/models.toml` içindeki **bir model politikası**, tür veya CLI başına varsayılan bir model, görev sınıfı başına bir model (`--class reasoning|execution`), bir engelleme listesi ve bir alt sürüm sınırı belirler. Çıkış kodu 2 ile reddeder ve asla başka bir modeli yerine koymaz; dosya yoksa hiçbir şey değişmez.
- `ak usage`, şu anda okuyamadığı bir hesabın bilinen son okumasını soluk ve tarihli olarak göstermeye devam eder ve bunu asla hesap seçmek için kullanmaz.
- Yeni şemalar `sessions-v1`, `fanout-v1` ve `run-envelope-v1`; `usage-v1` içinde isteğe bağlı `last_known` ve `pick-v2` içinde isteğe bağlı `class` anahtarları.

Kit v1.6.2, çalışma zamanı değişikliği içermeyen bir bakım sürümüdür.

## coding-agents-kit 1.7.0'dan itibaren (arayüz 1)

Bir minor sürüm; arayüz 1 değişmez.

- **Qwen Code** (`ak qwen`): `QWEN_HOME` üzerinden profiller, otonomi bayrağı olarak `--yolo`, opt-out altında `--approval-mode default` ve npm bütünlüğüne sabitlenmiş `ak install qwen`.
- **Yerel modeller**: `claude-local`, `codex-local`, `opencode-local`, `pi-local` ve `qwen-local`, her CLI’ı LM Studio (varsayılan adres), Ollama, llama.cpp veya vLLM tarafından sunulan bir modele yönlendirir. `LOCAL_LLM_MODEL` modeli adlandırır, model asla varsayılmaz; `LOCAL_LLM_HOST` ise sunucuyu değiştirir.
- **Tür takma adları** (`AGENTKIT_KIND_ALIASES`): her komutun kabul ettiği, herhangi bir tür için kendi adlarınız; bir takma ad asla bir türü veya CLI’ı gölgelemez.
- **Omarchy**: `@default`, Omarchy’nin Claude, Codex ve Grok için seçtiği abonelik hesabını izler ve `ak doctor` bir Omarchy bölümü gösterir; `AGENTKIT_OMARCHY=0` bunu kapatır. `ak update`, sistemdekinin gölgeleyeceği bir kopya kurmak yerine bir dağıtım paketine ait CLI’ı atlar.

Kit v1.7.1 bir yamadır: yerel model türleri varsayılan olarak en fazla 8192 çıktı token’ı ister (`LOCAL_LLM_MAX_TOKENS`, önceden 4096) ve kitin içerdiği skill’ler pack 8.1.7, herdr-peers 2.4.3 ve AI Diff Reviewer 3.4.5 sürümlerine geçer. Arayüz 1 değişmez.

## coding-agents-kit 1.8.0'dan itibaren (arayüz 1)

Bir minor sürüm; yalnızca anahtar ve bayrak eklendiği için arayüz 1 değişmez.

- **Medya komutları**: [Görseller ve ses](#görseller-ve-ses) bölümünde anlatılan `ak image`, `ak audio` ve `ak media` ile `agentkit-media` skill'i (`ak --skill media`).
- **`ak run --resume ID`**, Claude, Codex, Cursor, OpenCode, Pi, Grok, Antigravity ve Qwen Code için başsız bir oturuma bir tur daha verir. Çalıştırma zarfı artık sürdürülecek `session_id` değerini taşır.
- **Daha fazla çalıştırma yolu**: `--with <options> -- "<prompt>"` CLI'ın kendi seçeneklerini iletir, `--image FILE` bir görsel ekler (Codex), `--prompt-file FILE` istemi bir dosyadan okur ve `ak <kind> --headless`, `ak run <kind>` yazmanın başka bir yoludur.
- **Modeller**: `--model`, `--class` ve model politikası artık Cursor, Grok ve Antigravity'yi de kapsar.

## Varsayılan olarak özerklik, her zaman üstün gelen bir devre dışı bırakma seçeneğiyle

`v0.2.0` sürümünden bu yana `ak <kind>`, her agent'ı **özerk** olarak başlatır: CLI'ın yalnızca kitin `providers.toml` dosyasında tutulan kendi özerklik bayrağını ekler. Özerklik, bir geliştirme konteyneri gibi atılabilir ya da korumalı (sandbox) ortamlar için tasarlanmıştır.

**Devre dışı bırakma her zaman üstün gelir**: tek bir komutta `--ask` ya da ortamda veya kitin env dosyasında `AGENTKIT_PERMISSIONS=ask`, aynı komut `--auto` dese bile bayrağı bastırır. Devre dışı bırakılmış bir oturum, bu tercihi başlattığı agent'lara da aktarır. Bir ana makinede devre dışı bırakmayı ayarlayın.

Eklenti hiçbir özerklik bayrağı yazmaz ve asla `--auto` geçirmez. Bir plan devre dışı bırakmayı kaydettiğinde `--ask` geçirir. Bir ana makinede `agent_delegation` yetkisi veren bir plan, kendi worktree'leriyle sınırlı özerk delegeleri kabul eder; worktree bir korumalı alan değildir.

## Plana neler ekler

Sözleşmesi `agent_delegation` yetkisi veren bir v7 veya v8 planında `execute`, `parallel_safe` bir görevi başka bir CLI'a devredebilir: ayrılmış bir git worktree oluşturur, orada bir zaman aşımıyla `ak run` çalıştırır ve sonucu planın `analysis_results/delegations/` dizinine toplar. Sonuç, planın kendi kapı çalıştırıcısı onu gözlemleyene kadar `asserted` kanıttır. Bir delegeyi iptal etmek, onun tüm süreç ağacını durdurur.

## Agentkit mi Herdr mı

| Durum | Kullanın |
|---|---|
| Bildirilmiş bir çıktısı olan, sınırları belirli `parallel_safe` bir görev | Agentkit (başsız) |
| Görev etkileşim gerektiriyor, uzun sürüyor ya da başka bir makinede bulunuyor | [Herdr](/kit/herdr) (bir bölmedeki eş) |

İkisi birlikte kullanılabilir: herdr-peers, bir bölmede `ak env <kind> @profile` komutunun yazdırdığı ortamla bir eş başlatabilir. Aynı anda birçok şerit için [Birçok ajanı çalıştırmak](/methodology/06-orchestration) bölümüne bakın.

herdr-peers 2.0.0, isteğe bağlı autopilot beyni için bu arayüzü kullanır: `ak pick --kinds ... --json` pick-v2 başlatma sözleşmesini döndürür; Herdr bunu doğrular, `launch.permissions: ask` koşulunu şart koşar ve ardından dönen `launch.argv` değerini başlatır. Beyin, otonomi veya bypass bayraklarını etkinleştiremez. `ak update` insan tarafından çalıştırılmaya devam eder; beyin CLI'ları asla güncellemez.

## Notlar

İsteğe bağlıdır ve hiçbir zaman zorunlu değildir. API anahtarı değerleri asla yazdırılmaz, günlüğe kaydedilmez ya da bir yapılandırma dosyasına yazılmaz; belgelenmiş istisna, anahtarını komut satırında alan Cline'dır. OpenCode, Pi, Cline ve Grok için sonuç çıkarma, sağlayıcı belgelerinden oluşturulmuştur ve henüz canlı hesaplara karşı denenmemiştir; bilinmeyen çıktı ham metne geri döner.
