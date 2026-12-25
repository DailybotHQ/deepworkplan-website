---
title: Agentkit
description: "Jedno polecenie dla każdego terminalowego agenta kodującego: konto na profil, ak pick dla konta z największym zapasem, autonomia z rezygnacją i tryb headless."
kind: addon
lang: pl
order: 8
---

# Addon Agentkit

Każdy terminalowy agent kodujący ma własne flagi do kontynuowania sesji, własny sposób oddzielenia drugiego konta, własny tryb headless i własny przełącznik pomijania pytań o uprawnienia. **[coding-agents-kit](https://github.com/DailybotHQ/coding-agents-kit)** nakłada na nie wszystkie jedną powierzchnię poleceń: `ak <kind> [@profile]`.

Ten addon integruje kit z **DWP v8** (pakiet `v8.2.0`) jako transport delegowania **headless**. Jest opcjonalny: bez niego każde zadanie wykonuje się w bieżącej sesji, dokładnie jak dotąd. Sam kit to produkt na licencji MIT, który działa bez Deep Work Plan.

Deep Work Plan ma cztery filary: Spec-first, repozytorium jest harnessem, Loop engineering i mierzona wydajność. Dodatki i integracje mogą rozszerzać harness oraz pętlę; metodologia działa także bez nich.

## Co daje kit

- **Jedna składnia dla każdego CLI.** `ak claude`, `ak codex`, `ak cursor`, `ak opencode`, `ak pi`, `ak cline`, `ak grok` i `ak antigravity`, a także trasy dostawców (Z.AI GLM, Azure OpenAI, xAI i Gemini API), z tymi samymi flagami sesji: `-c` kontynuuje, `-r <id>` wznawia.
- **Profile.** `ak claude @work` uruchamia drugie konto we własnym katalogu domowym, oddzielone od pierwszego.
- **Uruchomienia headless.** `ak run <kind> -- "<prompt>"` wykonuje jeden prompt nieinteraktywnie i zwraca udokumentowany kod wyjścia, opcjonalnie jako jeden obiekt JSON.
- **Obrazy i dźwięk.** `ak image`, `ak audio` i `ak media` pozwalają dowolnemu agentowi lub skryptowi uzyskać pliki multimedialne z konta Codex ([jak to działa](#obrazy-i-dźwięk)).
- **Doctor.** `ak doctor --json` raportuje, które CLI są zainstalowane, profile oraz nazwy ustawionych kluczy — nigdy ich wartości.
- **Zweryfikowane instalacje.** `ak install <cli>` instaluje brakujące CLI z oficjalnego kanału jego dostawcy w przypiętej wersji, sprawdzonej względem przypiętej sumy sha256 lub wartości integrity z rejestru npm.
- **Znajome nazwy.** Dwa presety aliasów, wyłączone, dopóki ich nie włączysz: `classic` (`claudex`, `codexx`, `cursorx`, `opencodex`, `pix`, `clinex`, `grokx`) i `providers` (`claude-glm`, `codex-azure`, `codex-xai`, `pi-glm`, …), z których każdy to `ak <kind>`.

## Konta, limity i wybór konta

Od wersji `v1.0.1` każdy profil — łącznie z `@default` — jest niezależnym kontem we własnym katalogu w katalogu głównym profili, co zapobiega wyciekom stanu i kolizjom poświadczeń. `ak profiles` wyświetla je wraz ze stanem logowania i nazwami ich kluczy; `ak profiles --json` daje narzędziom tę samą listę (schemat `profiles-v1`). Od `v0.5.1` pokazuje, gdzie naprawdę jest token Claude Code — `file`, `keychain` (macOS), `none` lub `unknown` — sprawdzając wyłącznie jego obecność i nigdy nie odczytując sekretu, a także rozpoznaje logowanie Cursor na Linuksie, w kontenerze lub na hoście z Linuksem. Od `v0.5.2` `AGENTKIT_DEFAULT_PROFILE_<CLI>` wskazuje konto, którego używa samo `ak <cli>` (pozycyjny `@profile` nadal ma pierwszeństwo), i właśnie tak dev container wybiera konto hosta, które współdzieli. Od `v0.5.3` `ak codex` dodaje `--no-daemon`, gdy katalog domowy Codex współdzielony z inną maszyną odnotowuje demona w tle, którego nie ma na tej maszynie.

`ak usage` (także `ak status`) wyświetla każde konto każdego CLI znanego kitowi, jeden wiersz na konto i profil pod jego CLI: limit na żywo dla subskrypcji Claude Code (okna 5-godzinne, tygodniowe i per model), logowań Codex przez ChatGPT, kluczy planu programistycznego Z.AI oraz, od `v0.7.0`, logowań Google w Antigravity na Linuksie i w kontenerach (okno pięciogodzinne i tygodniowe z własnego panelu `/usage` agy). Konto, którego limitu nie da się odczytać, nadal ma swój wiersz: `n/d` z informacją, jak jest połączone i dlaczego — Cursor, Grok, xAI, Azure OpenAI, klucz API Gemini albo logowanie Antigravity przechowywane w pęku kluczy macOS — lub `no login` z poleceniem, które je loguje, więc tabela pokazuje też, które konta każdego CLI są połączone. Polecenie działa tylko do odczytu: nigdy nie odświeża logowania, nigdy nie wypisuje tokenu i nigdy nie zapisuje niczego w profilu. `--json` daje narzędziom tę samą listę (schemat `usage-v1`). Endpointy zużycia są wewnętrzne dla dostawców i nieoficjalne.

`ak pick <kind>` odczytuje te same wiersze i wskazuje konto z największym zapasem. `--count N` zwraca do N kont, od najlepszego; `--exclude @<profile>` pomija zajęte konto; `--model` liczy tygodniowe okno jednego modelu; `--need 5h:40` odmawia wyboru bez takiego zapasu. `--json` daje schemat `pick-v1`.

```bash
ak usage                   # limit każdego konta i profilu
ak pick claude --count 3   # trzy konta Claude z największym zapasem
ak claude @work --trust-cwd  # drugie konto, folder zaufany z góry
ak profiles --json         # profiles-v1, dla narzędzi
ak setup verify            # uporządkowane kontrole, każda z poleceniem naprawy
```

`--trust-cwd` (lub `AGENTKIT_TRUST_CWD=1`) z góry oznacza jako zaufany folder, w którym startuje agent, dzięki czemu Claude Code i Codex otwierają się bez ekranu zaufania do folderu. `ak setup probe | verify | docker` to pomocnik tylko do odczytu, prowadzony przez skill `agentkit-setup`, który sprawdza maszynę, weryfikuje instalację i generuje przypiętą po tagu, zweryfikowaną recepturę kontenera.

## Wielu agentów, wiele kont

Skill `agentkit-orchestrate` (`ak --skill orchestrate`) uczy agenta rozkładać pracę na wielu agentów, konta i dostawców. Od kitu 1.6.0 używa dwóch poleceń zamiast ręcznej pętli: `ak run <kind> --pick --failover N` uruchamia jednego delegata headless na koncie wskazanym przez `ak pick` i przechodzi na inne konto (albo, z `--fallback`, na inny rodzaj) tylko wtedy, gdy próba w ogóle się nie rozpoczęła lub świeży odczyt zużycia pokazuje, że konto jest wyczerpane; `ak fanout run --tasks FILE` uruchamia N zadań jako N torów, każdy we własnym git worktree na nowej gałęzi, i wypisuje jeden wynik `fanout-v1`. Własna bramka repozytorium nadal sprawdza każdy wynik. `ak fanout` nigdy nie scala, nie pushuje i nie robi rebase, a `ak fanout clean` zachowuje niezacommitowaną pracę i niescalone commity, chyba że dostanie inne polecenie. Kit obserwuje, oblicza i uruchamia; nigdy nie planuje. Decyduje prowadzący — Ty albo agent, którego o to poprosisz — używając wyłącznie Twoich własnych kont i w granicach warunków każdego dostawcy.

W przypadku długich, interaktywnych torów każdy tor działa w panelu [Herdr](/kit/herdr) na własnym koncie. Rozdział metodyki [Uruchamianie wielu agentów](/methodology/06-orchestration) opisuje cały model: prowadzący i jego tory, konta wybierane według zapasu, koordynacja przez herdr-peers oraz jedna gałąź i jedno wydanie na repozytorium; [Autonomia roju](/pl/methodology/07-swarm-autonomy) dodaje kontrole pojemności, przekazanie i sukcesję prowadzącego.

## Pojemność i dzierżawy

Od `v0.6.0` agent może tanio, na każdej granicy zadania, zapytać, ile zapasu ma jego własne konto — to sygnał, dzięki któremu rój przekazuje pracę dalej, zanim konto się wyczerpie ([Autonomia roju](/pl/methodology/07-swarm-autonomy)).

- **`ak capacity --self --json`** (schemat `capacity-v1`) podaje dla bieżącego konta `headroom_pct`, jego `binding_window`, `resets_at` oraz `verdict`: `ok`, `low` (25 % lub mniej), `critical` (10 % lub mniej albo ograniczenie szybkości) lub `unknown` (brak źródła limitów: Cursor, Grok lub Antigravity na macOS). Używa arytmetyki `ak pick`, więc oba nigdy się nie rozjeżdżają, i odczytuje pamięć podręczną zużycia przechowywaną przez 300 sekund (`--max-age`), dzięki czemu kontrola na każdej granicy zadania pozostaje tania. `--self` ustala konto, które uruchomiło `ak`; poza uruchomieniem przez `ak` kończy się kodem 3 i nigdy nie zgaduje. `ak usage` nadal odczytuje dane na żywo i odświeża pamięć podręczną.
- **Progi i ćwiczenia.** `AGENTKIT_CAPACITY_LOW` i `AGENTKIT_CAPACITY_CRITICAL` (lub `--low` i `--critical`) przesuwają progi. `AGENTKIT_CAPACITY_CAP=@<profile>=<pct>` może jedynie obniżyć odczyt — w ten sposób ćwiczenie sprawia, że konto wygląda na ubogie — i nigdy nie może sprawić, że wygląda na bogatsze.
- **`ak lease <kind> @<profile> --owner <addr>`** rezerwuje konto dla jednego toru; `ak lease release …` zwalnia je, gdy następca przyjmie przekazanie, a `ak lease ls` wyświetla dzierżawy (schemat `leases-v1`). Profil Codex przyjmuje jedną dzierżawę — jeden piszący na plik uwierzytelniania — i tylko właściciel zwalnia dzierżawę. Dzierżawy wygasają i są doradczymi zapisami liczb, nazw profili i adresów paneli, nigdy poświadczeniem.
- **`ak pick <kind> --owner <lead>`** liczy każdą aktywną dzierżawę, również własne dzierżawy właściciela: szereguje kandydatów według `headroom / (1 + leases)` i nigdy nie proponuje wydzierżawionego konta Codex, nawet jego posiadaczowi. `--reuse @<profile>` przekazuje dalej jedną z własnych dzierżaw właściciela, na przykład następcy toru. Bez `--owner` ranking się nie zmienia.

```bash
ak capacity --self --json                        # własny zapas i werdykt tego agenta
ak lease claude @work --owner local:w2:p1        # zarezerwuj konto dla toru
ak pick codex --owner local:w1:p1 --count 2      # pomiń konta wydzierżawione innym
```

Praca przemieszcza się wyłącznie między kontami, które zadeklarowałeś dla planu, w granicach warunków każdego dostawcy: żaden agent nie tworzy konta, nie odnawia logowania ani nie zużywa resetu Codex. Pakiet Deep Work Plan odczytuje werdykt przez własnego pomocnika i zamienia go na kontynuację, przygotowanie lub przekazanie; bez kitu albo ze starszą wersją pojemność jest raportowana jako nieznana, nigdy jako ok.

## Obrazy i dźwięk

Od kitu 1.8.0 dowolny agent lub skrypt może poprosić konto Codex o obrazy i dźwięk. Codex generuje je w ramach własnego logowania; `ak` sprawdza pliki, umieszcza je we wskazanym miejscu i wypisuje ich ścieżki. Codex jest obecnie jedynym agentem, który generuje.

```bash
ak image -o hero.png --aspect 16:9 -- "A lighthouse at dusk, flat illustration, no text"
ak audio -o ding.mp3 --type sfx --seconds 2 -- "One soft bell, close and dry"
ak media -o cover.png -o theme.mp3 -- "A cover and a short theme for a podcast about the sea"
ak media check --json   # które konta mogą generować i czego brakuje
```

**Czego potrzebujesz**

- Obrazy: konto Codex zalogowane przez ChatGPT.
- Dźwięk: dodatkowo wtyczka Sound (`audiogen`), zainstalowana raz w każdym profilu: otwórz `ak codex @work`, następnie `/plugins` i wybierz Sound. `ak` nigdy nie instaluje wtyczki ani nie loguje się za Ciebie.
- `ffmpeg`, dla każdego formatu oprócz PNG i WAV.

**Czego się spodziewać**

- `ak` potwierdza, że plik jest kompletny i ma format wskazany w jego nazwie. Nie ocenia, jak wygląda ani jak brzmi: sprawdź wynik samodzielnie.
- Istniejący plik nigdy nie jest zastępowany bez `--overwrite`. `--skip-existing` zachowuje prawidłowe pliki i tworzy tylko brakujące.
- Każde generowanie wlicza się do własnych limitów konta, dlatego nic nie jest ponawiane automatycznie.
- Agent generujący może zapisywać tylko w prywatnym folderze zadania, niezależnie od polityki uprawnień.
- Jedno żądanie obejmuje do 8 obrazów, 8 plików referencyjnych (`--ref`) i 180 sekund dźwięku. `ak media batch FILE` wykonuje do 32 zadań, najwyżej 4 jednocześnie.
- `--new-voice` pozwala agentowi utworzyć jeden głos i zapisać go na koncie. Bez tej flagi żądanie, które wymaga nowego głosu, zatrzymuje się ze stanem `blocked`.

Gdy chcesz poprosić agenta Codex otwartego już w innym panelu, `ak media brief` zapisuje treść prośby, a `ak media verify` sprawdza zwrócone przez niego pliki. Wszystkie opcje opisuje [przewodnik po multimediach](https://github.com/DailybotHQ/coding-agents-kit/blob/v1.8.0/docs/media.md) kitu.

## Instalacja

```bash
git clone --branch v1.8.0 https://github.com/DailybotHQ/coding-agents-kit && ./coding-agents-kit/install.sh
ak doctor
```

Wymagania: `bash` na macOS lub Linuksie oraz `python3` 3.9 lub nowszy; nic więcej. Windows używa `install.ps1`. Przypnij `v1.8.0`: `v0.2.0` i `v0.2.1` nie są obsługiwane. Zweryfikuj wydanie za pomocą jego zasobu `SHA256SUMS`.

| Element | Wartość |
|---|---|
| Produkt | `DailybotHQ/coding-agents-kit`, tag `v1.8.0`, interfejs 1 |
| Klucz rejestru | `agentkit` w `.dwp/config.json` |
| Transport | headless: jedno `ak run` na delegata w dedykowanym git worktree |
| Zapewnia | `subagents`, `cancel_children`, `model_routing` |
| Wymaga | uprawnienia `agent_delegation` w kontrakcie planu |

**Stabilny od `v1.0.0`.** Publiczny interfejs kitu stosuje wersjonowanie semantyczne i zmienia się niekompatybilnie tylko w nowej wersji głównej: powierzchnia poleceń (`ak <kind> [@profile]` dla każdego rodzaju w `providers.toml` oraz każdy czasownik z udokumentowanymi flagami), polityka uprawnień, interfejs 1 (`ak doctor --json`, `ak env`, składnia i koperta `ak run`), schematy JSON (`doctor-v1`, `usage-v1`, `pick-v1`, `capacity-v1`, `leases-v1`, `profiles-v1`, `setup-probe-v1`, `setup-verify-v1`) oraz zainstalowany układ i nazwy zmiennych w pliku env. `v1.0.0` nie zmienia żadnego polecenia, flagi, klucza ani schematu względem `v0.7.1`.

Wydanie 1.2.0 dodaje **`ak last`**: każde interaktywne uruchomienie zapisuje swój kind i profil per katalog roboczy; `ak last` uruchamia je ponownie z `-c` (kontynuuje tam najnowszą sesję) w dowolnym terminalu, `ak last -r` otwiera selektor CLI na tym koncie, a `ak last ls` wyświetla wpis. Uruchomienie wewnątrz panela Herdr przeżywa też restart Herdra i restart maszyny: panel wraca przez `ak --resume` na tym samym koncie, z kluczem z pliku env i nietkniętą postawą uprawnień (`AGENTKIT_HERDR_RESUME=0` wyłącza to).

Wydanie zestawu 1.3.0 (interfejs 1 bez zmian) dodaje **pick-v2**: `ak pick --kinds codex,claude` rankuje między kindami, `--model-for KIND=NAME` nadpisuje model per kind, a `--json` zwraca kontrakt uruchomienia — `launch.argv` z `launch.permissions` (`auto` lub `ask`) i formą `qualifies: false`. `--model` staje się flagą główną mapowaną na własną flagę każdego CLI (codex `-m`) — zmiana zachowania dla skryptów przepuszczających `--model` dalej.

Zestaw 1.4.0 (interfejs 1 bez zmian) dodaje **`ak update`**, wywoływany wyłącznie przez człowieka: przenosi CLI do najnowszego wydania dostawcy z weryfikacją `ak install` — wykrywa, weryfikuje, instaluje i ponownie przypina `providers.toml` tego zestawu atomowo (zachowywany jest `.bak`). `--take-over` jest wymagany do zastąpienia dowiązania zarządzanego przez dostawcę, downgrade'y są odrzucane bez podania nazwy, a aktualizacja liczy się dopiero, gdy PATH rozwiąże nowe wydanie.

## Od coding-agents-kit 1.5.0 (interfejs 1)

To wydanie dodaje pole `tokens` do `ak run --json`; zawiera ono wyłącznie wartości zgłoszone przez CLI (`input`, `output`, `cache_read`, `cache_write` i `total`). Niepodane wartości pozostają `null`; kit ich nie szacuje. `ak usage --json` dodaje blok `advisory` z polami `runs`, `tokens` i `coverage`. Ma on charakter informacyjny i nie zmienia okien limitów dostawcy, oceny pojemności ani kwalifikacji w `ak pick`.

Gdy aktywne jest `--ask` lub `AGENTKIT_PERMISSIONS=ask`, `ak` wymusza teraz jawny tryb ask danego CLI; CLI bez flagi ask pozostają bez zmian. Przy aktywnym opt-out `launch.argv` w pick-v2 kończy się na `--ask`. herdr-peers (v2.0.2) lub nowszy akceptuje ten końcowy argument; v2.0.1 go odrzuca.

## Od coding-agents-kit 1.5.1 (interfejs 1)

To wydanie poprawkowe; kształt `ak doctor --json` się nie zmienia. `ak install` i `ak update` instalują teraz CLI z npm z `--include=optional`, dzięki czemu Codex zachowuje natywny plik binarny dla swojej platformy. Zainstalowane CLI musi się uruchamiać (`--version` kończy się kodem 0, sprawdzane bez zmiennych z kluczami); w przeciwnym razie `ak` instaluje je ponownie jeden raz, a potem zgłasza nieudaną instalację z własnym błędem CLI. `ak doctor` oznacza CLI, które jest odnajdywane, ale się nie uruchamia, i podaje sposób naprawy.

## Od coding-agents-kit 1.6.0 (interfejs 1)

Każda zmiana jest addytywna; bez nowych flag koperta `ak run`, argv, które otrzymuje każde CLI, i kody wyjścia pozostają bez zmian.

- **`ak run --pick`** wybiera konto samodzielnie, z `--failover N` (0–3), `--fallback KIND,…`, `--owner ADDR` dla dzierżawy na próbę i `--exclude @profile`. Przechodzi dalej tylko wtedy, gdy `--cwd` to git worktree pozostawiony dokładnie takim, jaki był; zwykłe niepowodzenie lub przekroczenie limitu czasu nigdy nie są ponawiane.
- **`ak fanout run|ls|clean`** uruchamia N zadań jako N równoległych torów w ich własnych worktree i wypisuje jeden wynik `fanout-v1`.
- **`ak ps [--all] [--json]`** wyświetla działające sesje interaktywne i konto, którego używa każda z nich (`sessions-v1`), bez odpytywania dostawcy; herdr-peers 2.4.0 czyta go, aby pokazać konta i zużycie na swojej mapie floty.
- **Zadeklarowana pula kont**: `--only @a,@b` lub `AGENTKIT_POOL` utrzymuje każdy wybór, failover włącznie, w obrębie tych profili.
- **Polityka modeli** w `~/.config/agentkit/models.toml` ustawia domyślny model dla każdego rodzaju lub CLI, model dla każdej klasy zadania (`--class reasoning|execution`), listę wykluczeń i minimalną wersję. Odmawia kodem wyjścia 2 i nigdy nie podstawia innego modelu; bez tego pliku nic się nie zmienia.
- `ak usage` nadal wyświetla ostatni znany odczyt konta, którego teraz nie można odczytać, przygaszony i opatrzony datą, i nigdy nie używa go do wyboru konta.
- Nowe schematy `sessions-v1`, `fanout-v1` i `run-envelope-v1`; opcjonalne klucze `last_known` w `usage-v1` i `class` w `pick-v2`.

Kit v1.6.2 to wydanie serwisowe bez zmian w działaniu.

## Od coding-agents-kit 1.7.0 (interfejs 1)

Wydanie minor; interfejs 1 się nie zmienia.

- **Qwen Code** (`ak qwen`): profile przez `QWEN_HOME`, `--yolo` jako flaga autonomii, `--approval-mode default` przy rezygnacji z autonomii oraz `ak install qwen` przypięte do integralności npm.
- **Modele lokalne**: `claude-local`, `codex-local`, `opencode-local`, `pi-local` i `qwen-local` kierują każde CLI do modelu serwowanego przez LM Studio (adres domyślny), Ollama, llama.cpp lub vLLM. `LOCAL_LLM_MODEL` wskazuje model, który nigdy nie jest zakładany, a `LOCAL_LLM_HOST` zmienia serwer.
- **Aliasy rodzajów** (`AGENTKIT_KIND_ALIASES`): własne nazwy dla dowolnego rodzaju, akceptowane przez każde polecenie; alias nigdy nie przesłania rodzaju ani CLI.
- **Omarchy**: `@default` podąża za kontem subskrypcji, które Omarchy wybrało dla Claude, Codex i Grok, a `ak doctor` pokazuje sekcję Omarchy; `AGENTKIT_OMARCHY=0` to wyłącza. `ak update` pomija CLI należące do pakietu dystrybucji zamiast instalować kopię, którą przesłania wersja systemowa.

Kit v1.7.1 to poprawka: rodzaje dla modeli lokalnych domyślnie żądają do 8192 tokenów wyjściowych (`LOCAL_LLM_MAX_TOKENS`, wcześniej 4096), a skille dołączone do kitu przechodzą na pakiet 8.1.7, herdr-peers 2.4.3 i AI Diff Reviewer 3.4.5. Interfejs 1 się nie zmienia.

## Od coding-agents-kit 1.8.0 (interfejs 1)

Wydanie minor; interfejs 1 się nie zmienia, ponieważ klucze i flagi są tylko dodawane.

- **Polecenia multimedialne**: `ak image`, `ak audio` i `ak media`, opisane w sekcji [Obrazy i dźwięk](#obrazy-i-dźwięk), oraz skill `agentkit-media` (`ak --skill media`).
- **`ak run --resume ID`** daje sesji headless kolejną turę, dla Claude, Codex, Cursor, OpenCode, Pi, Grok, Antigravity i Qwen Code. Koperta `ak run` zawiera teraz `session_id` potrzebne do wznowienia.
- **Więcej sposobów uruchamiania**: `--with <options> -- "<prompt>"` przekazuje własne opcje CLI, `--image FILE` dołącza obraz (Codex), `--prompt-file FILE` odczytuje prompt z pliku, a `ak <kind> --headless` to inny zapis `ak run <kind>`.
- **Modele**: `--model`, `--class` i polityka modeli obejmują teraz także Cursor, Grok i Antigravity.

## Autonomia domyślnie, z rezygnacją, która zawsze wygrywa

Od `v0.2.0` `ak <kind>` uruchamia każdego agenta w trybie **autonomii**: dodaje własną flagę autonomii danego CLI, przechowywaną wyłącznie w pliku `providers.toml` kitu. Autonomia jest przeznaczona dla środowisk jednorazowych lub odizolowanych, takich jak kontener deweloperski.

**Rezygnacja zawsze wygrywa**: `--ask` w pojedynczym poleceniu lub `AGENTKIT_PERMISSIONS=ask` w środowisku albo w pliku env kitu wyłącza flagę, nawet gdy to samo polecenie podaje `--auto`. Sesja z rezygnacją przekazuje ją agentom, których uruchamia. Na hoście ustaw rezygnację.

Addon nie zapisuje żadnej flagi autonomii i nigdy nie przekazuje `--auto`. Przekazuje `--ask`, gdy plan zapisuje rezygnację. Plan, który przyznaje `agent_delegation` na hoście, akceptuje autonomicznych delegatów ograniczonych do własnego worktree, a worktree nie jest piaskownicą.

## Co dodaje do planu

W planie v7 lub v8, którego kontrakt przyznaje `agent_delegation`, `execute` może przekazać zadanie `parallel_safe` innemu CLI: tworzy dedykowany git worktree, uruchamia tam `ak run` z limitem czasu i zbiera wynik do `analysis_results/delegations/` planu. Wynik jest dowodem `asserted`, dopóki własny gate runner planu go nie zaobserwuje. Anulowanie delegata zatrzymuje całe jego drzewo procesów.

## Agentkit czy Herdr

| Sytuacja | Użyj |
|---|---|
| Ograniczone zadanie `parallel_safe` z zadeklarowanym wynikiem | Agentkit (headless) |
| Zadanie wymaga interakcji, trwa długo lub działa na innej maszynie | [Herdr](/kit/herdr) (peer w panelu) |

Oba można łączyć: herdr-peers może uruchomić peera w panelu ze środowiskiem, które wypisuje `ak env <kind> @profile`. Przy wielu torach naraz zobacz [Uruchamianie wielu agentów](/methodology/06-orchestration).

herdr-peers 2.0.0 używa tego interfejsu dla opcjonalnego mózgu autopilota: `ak pick --kinds ... --json` zwraca kontrakt uruchomienia pick-v2; Herdr go weryfikuje, wymaga `launch.permissions: ask`, a następnie uruchamia zwrócone `launch.argv`. Mózg nie może włączyć flag autonomii ani obejścia uprawnień. `ak update` nadal uruchamia wyłącznie człowiek; mózg nigdy nie aktualizuje CLI.

## Uwagi

Opcjonalny i nigdy niewymagany. Wartości kluczy API nigdy nie są wypisywane, logowane ani zapisywane w pliku konfiguracyjnym; udokumentowanym wyjątkiem jest Cline, który otrzymuje klucz w wierszu poleceń. Ekstrakcja wyników dla OpenCode, Pi, Cline i Grok opiera się na dokumentacji dostawców i nie była jeszcze sprawdzana na rzeczywistych kontach; nierozpoznane wyjście jest przekazywane jako surowy tekst.
