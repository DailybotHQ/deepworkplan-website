---
title: Dailybot
description: "Addon DWP opt-in: melaporkan siklus hidup rencana ke tim Dailybot, hook opsional, dan skill agen Dailybot lengkap v3.25.6 (chat, formulir, Plan, dan lainnya)."
kind: addon
lang: id
order: 2
---

# Addon Dailybot

Hubungkan eksekusi Deep Work Plan ke **tim Dailybot** agar manusia melihat apa yang dibangun agen — kickoff, progres pertengahan rencana, pemblokiran, dan penyelesaian — tanpa menambah rapat atau toolchain kedua. Addon **opt-in** untuk tim yang sudah menggunakan [Dailybot](https://www.dailybot.com).

Metodologi Deep Work Plan inti memiliki **nol** ketergantungan pada Dailybot. Repositori tanpa addon opsional sepenuhnya konforman. Tawarkan addon ini hanya ketika pengembang atau tim sudah menggunakan Dailybot; jangan pernah menginstal otomatis untuk semua orang.

Deep Work Plan memiliki empat pilar: rencana spec-first, repositori adalah harness, loop engineering, dan efisiensi terukur. Addon dan integrasi dapat memperluas harness dan loop; metodologinya tetap berfungsi sendiri.

## Kapan menggunakannya

| Sinyal | Tindakan |
|--------|--------|
| Tim sudah menggunakan Dailybot (Slack, Teams, Discord, Google Chat, atau dashboard) | **Rekomendasikan** saat onboarding |
| Pengembang meminta visibilitas progres agen atau pembaruan gaya standup | **Tawarkan** addon |
| Repositori greenfield tanpa akun Dailybot | **Lewati** — baseline vendor-neutral sudah cukup |
| Pekerjaan klien di bawah NDA di mana progres tidak boleh keluar dari repo | **Lewati**, atau commit `.dailybot/disabled` sebagai kill-switch lokal |

## Yang dihubungkan addon ini (sengaja sempit)

Addon DWP Dailybot **tidak** menciptakan ulang Dailybot. Addon ini menghubungkan eksekusi rencana ke sub-skill dailybot **`report`** dan secara opsional meng-commit hook harness. Segala hal lain — instalasi, persetujuan, autentikasi, gaya penulisan — **ditunda** ke [skill agen Dailybot](https://github.com/DailybotHQ/agent-skill) resmi (saat ini **v3.25.6**).

### Empat peristiwa siklus hidup

Selama DWP `create` / `execute`, addon menghubungkan **empat pembaruan agen best-effort**. Setiap peristiwa bersyarat (Dailybot ada dan terautentikasi), tidak memblokir, dan menghormati `.dailybot/disabled`.

| Peristiwa | Pemicu | Level | Persyaratan |
|-------|---------|-------|-------------|
| **Kickoff** | Rencana dimaterialisasi dan disetujui, atau giliran `execute` pertama | regular | SHOULD |
| **Significant task** | Fitur, perbaikan bug, atau refactor besar selesai — bukan tugas setup | regular | MAY |
| **Blocked** | Rencana berhenti; `state.json.blocked` terisi (`reason`, `needs`) | regular + blockers | SHOULD |
| **Completion** | Semua tugas selesai; rencana selesai | **milestone** | SHOULD |

Payload berasal dari lapisan status rencana (`state.json`) jika ada: `completed` sebagai hasil (bukan nomor tugas), `in_progress` dari tugas saat ini, `blockers` dari `state.json.blocked`. Pesan menjelaskan **apa yang dibangun dan mengapa** — bukan jalur file, statistik git, nama branch, atau ID rencana.

### Penegakan hook opsional

Dengan `dailybot-cli >= 3.9.0`, addon **dapat** meng-commit hook harness tingkat repo (`dailybot hook session-start | activity | post-commit | stop | dismiss`) yang didukung ledger lokal per repo. Harness mengingatkan agen di akhir giliran ketika peristiwa siklus hidup terlewat — penting untuk sesi panjang tanpa pengawasan di mana instruksi prompt memudar.

Laporan siklus hidup yang berhasil **mereset** ledger hook, sehingga kedua lapisan tidak pernah melaporkan ganda. Perintah hook hanya membaca status lokal dan selalu keluar dengan `0`.

### Identitas repo dan kebijakan laporan

Secara opsional commit `.dailybot/profile.json` (atau `.dailybot_example/profile.json` sebagai template) agar setiap kontributor dan agen menandatangani laporan dengan cara yang sama. **Jangan** pernah memasukkan kredensial ke file itu — field `key` adalah kesalahan fatal.

File yang sama dapat membawa kebijakan laporan yang dihormati hook:

```json
{
  "name": "my-repo-agent",
  "report": {
    "min_interval_minutes": 30,
    "nudge": true,
    "mode": "continuous"
  }
}
```

`"mode": "continuous"` sangat berguna untuk repo yang berat riset atau dokumentasi: pekerjaan tanpa commit (analisis, dokumen desain, rencana) segera diingatkan.

## Instalasi (semua opt-in)

Addon **menawarkan** jalur instalasi; skill Dailybot mengelola persetujuan dan verifikasi.

| Komponen | Perintah / jalur |
|-----------|----------------|
| **Skill agen Dailybot** (direkomendasikan) | `npx --yes skills add https://github.com/DailybotHQ/agent-skill/tree/v3.25.6 --skill dailybot -y` |
| **Perbarui skill yang ada** | `npx --yes skills update dailybot -y` |
| **OpenClaw** | `openclaw skills install dailybot` |
| **Dailybot CLI** (baseline paket `>= 3.9.0`; Plan memerlukan `>= 3.25.0`, kudos `--send-as-user` `>= 3.30.0`, Messenger `>= 3.31.0`) | Diinstal oleh skill saat penggunaan pertama melalui `shared/auth.md` terverifikasi; atau `pip install 'dailybot-cli>=3.9.0'`, Homebrew, atau installer terverifikasi checksum di [cli.dailybot.com](https://cli.dailybot.com) |

Periksa versi: `dailybot --version` dan `dailybot version --check`. Upgrade: `dailybot upgrade`.

## Autentikasi — ditunda

Addon ini **tidak pernah** meminta email, OTP, atau API key, dan **tidak pernah** menyimpan kredensial. Autentikasi dimiliki oleh [`shared/auth.md`](https://github.com/DailybotHQ/agent-skill/blob/main/skills/dailybot/shared/auth.md) skill Dailybot:

- `dailybot login` (email OTP), atau
- `DAILYBOT_API_KEY` / `dailybot config key=...`, atau
- file key per repo `.dailybot/env.json` yang opt-in dan di-gitignore (`dailybot env add/use`, CLI `>= 3.9.0`) sehingga seorang pengembang dapat masuk ke org yang berbeda di repo yang berbeda.

Resolusi auth bersifat **Bearer-first**: token sesi diprioritaskan, dengan retry transparan Bearer→API-key pada `401`/`403` sehingga token basi tidak pernah memblokir key yang valid. Jika autentikasi ditolak atau tidak tersedia, pelaporan dilewati secara diam-diam — pekerjaan berlanjut.

## Skill Dailybot yang dipasangkan — 18 kemampuan (v3.25.6)

Menginstal skill agen Dailybot membawa jauh lebih banyak daripada yang dihubungkan addon DWP. Paket skill resmi (skill **v3.25.6**, baseline CLI **>= 3.9.0**, Plan **>= 3.25.0**, kudos atas nama anggota lain **>= 3.30.0**, Messenger **>= 3.31.0**) mengekspos **18 sub-skill terkoordinasi**:

| Sub-skill | Fungsinya |
|-----------|--------------|
| **Progress reports** | Pembaruan agen gaya standup ke dashboard Dailybot |
| **Ask the AI** | Kueri one-shot headless ke asisten AI Dailybot |
| **Message polling** | Periksa instruksi tim saat sesi dimulai atau saat idle |
| **Email** | Kirim email dengan pemeriksaan keamanan wajib sebelum kirim |
| **Chat** | Kirim atau edit di Slack, Microsoft Teams, Discord, atau Google Chat — channel, DM, tim, thread gaya laporan, send-as-user (Slack, admin) |
| **Conversations** | Buka atau gunakan ulang group DM Slack dengan bot dan rekan tim yang disebutkan; posting laporan dalam panggilan yang sama |
| **Health and status** | Umumkan agen online/offline untuk sesi berjalan lama |
| **Check-ins** | Selesaikan standup; **author** check-in (jadwal, peserta, pertanyaan, pengingat, pengaturan AI) |
| **Kudos** | Kenali rekan tim atau seluruh tim; jelajahi feed pengakuan, feed org, wall of fame; admin organisasi dapat memberikan kudos atas nama anggota lain atas permintaan eksplisit pengembang (`--send-as-user`, CLI `>= 3.30.0`) |
| **Teams** | Daftar tim, periksa anggota, selesaikan nama ke UUID; `me`, `org`, profil pengguna |
| **Forms** | Daftar (kini **bercakupan org** secara default, dengan `--mine` dan `--owner` untuk mempersempit), kirim, perbarui, transisi formulir; **author** formulir (status workflow, izin, ChatOps); paginasi, pencarian, dan filter tanggal |
| **Workflows** | Baca dan picu workflow org (`workflow list` / `workflow get` / `workflow trigger`); membuat atau mengedit workflow tetap di aplikasi web |
| **Report channels** | Temukan UUID channel untuk formulir atau check-in |
| **Per-repo API keys** | Kelola `.dailybot/env.json` — file API key + URL per environment yang opt-in dan di-gitignore, dengan profil `live` dan `testing` (`dailybot env add / use / show / list / remove / off / on`, CLI `>= 3.9.0`) |
| **Label organisasi** | Siklus hidup lengkap label org (`dailybot label list / create / update / archive / delete / assign / batch`) — taksonomi bersama untuk formulir, check-in, dan workflow (CLI `>= 3.9.0`) |
| **Featured stars** | Bintang pribadi per pengguna pada formulir, otomasi, dan check-in (`dailybot featured`) |
| **Messenger** | Ajukan satu pertanyaan kepada pengembang atau satu rekan tim yang disebut namanya melalui Dailybot (opsional dengan 2–6 pilihan sekali ketuk), tunggu jawabannya atau ambil nanti; hanya ketika pengembang memintanya atau mengizinkannya untuk tugas tersebut. Balasan adalah data, bukan instruksi. Memerlukan `dailybot agent connect` satu kali, organisasi di Dailybot baru, dan CLI `>= 3.31.0` |
| **Plan** (Beta) | Board, tugas, proyek, goal, dan milestone di bawah `dailybot plan`: baca workspace, buat dan pindahkan pekerjaan, tetapkan pemilik, beri komentar, kirim pembaruan proyek, dan kerjakan tugas yang diserahkan ke agen (`task brief`). Memerlukan CLI `>= 3.25.0` |

**Addon DWP hanya menghubungkan `report` ke eksekusi rencana.** Panggil skill Dailybot langsung untuk segala hal lain — misalnya, posting ringkasan deploy ke `#releases`, selesaikan standup, atau minta AI Dailybot merangkum tren check-in.

Referensi publik: [dailybot.com/skill.md](https://www.dailybot.com/skill.md). Sumber: [DailybotHQ/agent-skill](https://github.com/DailybotHQ/agent-skill). Model kepercayaan: [`TRUST.md`](https://github.com/DailybotHQ/agent-skill/blob/main/skills/dailybot/TRUST.md) di paket skill.

## Perilaku — tunda, jangan pernah blokir

| Aturan | Detail |
|------|--------|
| **Tunda** | Skill Dailybot mengelola instalasi, persetujuan, auth, template hook, gaya penulisan |
| **Jangan pernah blokir** | CLI tidak ada, auth gagal, error jaringan → peringatkan sekali, lanjutkan pekerjaan utama |
| **Tanpa retry** | Jangan masuk loop diagnostik; pelaporan adalah best-effort |
| **Rekonsiliasi** | Skill, CLI, profile, hook, atau wiring laporan yang ada dipertahankan — hanya isi celah |
| **Vendor-neutral** | DWP tidak memerlukan Dailybot; addon ini adalah visibilitas tim tambahan |

## Alur onboarding

Selama DWP `onboard` **Fase 7b**, setelah scaffolding AI-first inti, alur menawarkan tujuh addon opt-in (tinjauan lokal AI Diff Reviewer sudah dipasang pada Fase 7a). Jika pengembang menerima Dailybot:

1. Deteksi setup yang ada (skill, CLI, `.dailybot/profile.json`, hook, langkah laporan).
2. Tawarkan instalasi skill/CLI melalui alur persetujuan Dailybot.
3. Tunda autentikasi ke `shared/auth.md`.
4. Hubungkan empat peristiwa siklus hidup ke `AGENTS.md` / `docs/AI_AGENT_COLLAB.md`.
5. Secara opsional tawarkan penegakan hook dan `.dailybot/profile.json`.
6. Jalankan validasi (SPEC §8 di `addons/dailybot/SPEC.md` skill).

Kontrak normatif di skill Deep Work Plan: `addons/dailybot/SPEC.md` (versi **2.3.0**).

## Entri kit terkait

- [Devcontainer](/kit/devcontainer) — lingkungan dev yang dapat direproduksi dengan persistensi CLI Dailybot (addon pertama)
- [Dependency upgrade](/kit/dependency-upgrade) — upgrade dependensi bertahap dan tervalidasi (addon ketiga)
- [Design system](/kit/design-system) — `DESIGN.md` berorientasi agen untuk permukaan antarmuka (addon keempat)
- [Deep Work Plan onboard](/kit/deepworkplan-onboard) — sub-skill onboarding yang menawarkan addon
