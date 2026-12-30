# Instalasi per proyek

[English](install.md) · [Beranda](../README.id.md)

Ekstrak repositori. Jalankan `python tools/check.py` terlebih dahulu. Pilih satu edisi: `locales/id/make-it-matter/` untuk Indonesia atau `skills/make-it-matter/` untuk Inggris. Salin satu folder lengkap beserta referensi dan lisensinya. Jalur akhir harus berujung `make-it-matter/SKILL.md` tanpa folder ganda.

| Agen | Tujuan di dalam proyek | Cakupan verifikasi |
|---|---|---|
| [OpenCode](https://opencode.ai/docs/skills) | `.opencode/skills/make-it-matter/` | Jalur dokumentasi, salinan lokal dan [templat perintah](https://opencode.ai/docs/commands) |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/make-it-matter/` | Jalur dokumentasi dan salinan lokal |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/make-it-matter/` | Jalur dokumentasi dan salinan lokal |

Uji menggunakan proyek sementara untuk memeriksa jalur, isi dan perlindungan dari penimpaan. Aktivasi otomatis pada tiap agen belum diuji. Untuk agen lain, berikan panduan dan referensi yang dibutuhkan sebagai konteks.

## Alat bantu opsional

Dari akar repositori, pakai Python 3.10+ tanpa pustaka tambahan. Ganti `../toko` dengan proyek yang sudah ada. Pilih satu perintah:

```sh
python tools/install.py opencode --project "../toko" --lang id --commands
python tools/install.py claude --project "../toko" --lang id
python tools/install.py codex --project "../toko" --lang id
```

Tambahkan `--dry-run` untuk pratinjau. Tanpa `--lang id`, edisi Inggris yang dipilih. Opsi `--commands` khusus OpenCode menyalin dua [templat Markdown](../integrations/opencode/commands/) ke `.opencode/commands/` untuk `/mim` dan `/make-it-matter`. Bisa juga disalin manual. Alat ini tidak menjalankan agen atau mengubah hak akses.

**Verifikasi:** minta agen memuat `make-it-matter`, menyebut referensi yang dipilih dan meninjau satu paragraf tanpa mengedit. Di OpenCode, coba `@make-it-matter`. Jika tidak tersedia, periksa proyek aktif, nama folder, izin dan definisi ganda. Hindari memasang kedua versi pada proyek yang sama.

**Perbarui atau lepas:** cadangkan suntingan, pindahkan folder skill dari direktori agen, lalu pindahkan `mim.md` dan `make-it-matter.md` dari `.opencode/commands/` jika ikut dipasang. Pasang kembali untuk memperbarui. Bila jalur sudah ada, alat akan berhenti. Setelah gagal menulis, periksa apakah ada folder kosong yang perlu dipindahkan.
