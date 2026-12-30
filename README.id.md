# Make It Matter

**v0.2.0 · Pratinjau publik**　 [English](README.md) · [Mulai](#mulai) · [Galeri](#galeri) · [Hasil uji](benchmarks/RESULTS.id.md) · [Sumber](locales/id/make-it-matter/SUMBER.md)

**[Buka demo langsung ↗](https://ricotriwahyu.github.io/make-it-matter/#id/poster)** · [Bandingkan A/B](https://ricotriwahyu.github.io/make-it-matter/benchmarks/#id) · [Unduh v0.2.0](https://github.com/ricotriwahyu/make-it-matter/releases/tag/v0.2.0)

![Make It Matter. Setiap kata, piksel dan baris kode punya alasan.](assets/banner.svg)

**Satu skill untuk tulisan, desain antarmuka, pengembangan game dan tinjauan kode.** Sebelum menghapus detail, tanyakan apa yang hilang bagi pengguna. Pada poster, ilustrasi bisa membuat orang mengingat acara. Di layar transfer, satu kalimat bisa mencegah orang mengirim uang dua kali.

Edisi [Indonesia](locales/id/make-it-matter/SKILL.md) dan [Inggris](skills/make-it-matter/SKILL.md) memakai satu ID dan enam belas referensi; agen hanya membuka yang dibutuhkan tugas. Skill hanya berisi teks. Demo dan alat bantu Python terpisah dari folder yang dipasang.

**Coba:** `Gunakan make-it-matter untuk meninjau layar ini di HP. Pertahankan ciri merek terkuat, cari satu interaksi berisiko, lalu tunjukkan cara menguji perbaikannya.`

## Galeri

Coba langsung di browser: [Press Room](https://ricotriwahyu.github.io/make-it-matter/benchmarks/poster/assisted/) · [Daun Sore](https://ricotriwahyu.github.io/make-it-matter/benchmarks/product/assisted/) · [Arus](https://ricotriwahyu.github.io/make-it-matter/benchmarks/banking/assisted/) · [Studio Sela](https://ricotriwahyu.github.io/make-it-matter/benchmarks/short-brief/assisted/) · [Karsa](https://ricotriwahyu.github.io/make-it-matter/examples/karsa/#id)

**Ini tangkapan layar prototipe yang berfungsi di browser.** Semua tampilan di galeri pembuka berasal dari sesi yang diberi Make It Matter. Bagian perbandingan di bawah juga menyertakan versi tanpa skill. Klik gambar untuk melihat ukuran asli.

| Press Room · acara | Daun Sore · toko | Arus · transfer |
|:---:|:---:|:---:|
| [![Poster pameran dengan ilustrasi lembar cetak, tanggal dan tombol kunjungan](benchmarks/poster/assisted/mobile.png)](benchmarks/poster/assisted/mobile.png) | [![Kemasan teh melati, harga satuan, jumlah dan keranjang](benchmarks/product/assisted/mobile.png)](benchmarks/product/assisted/mobile.png) | [![Tiga transfer dengan sorotan pada pembayaran yang belum pasti](benchmarks/banking/assisted/mobile.png)](benchmarks/banking/assisted/mobile.png) |
| [Desktop](benchmarks/poster/assisted/desktop.png) · [Prompt](benchmarks/poster/prompt.md) | [Desktop](benchmarks/product/assisted/desktop.png) · [Prompt](benchmarks/product/prompt.md) | [Desktop](benchmarks/banking/assisted/desktop.png) · [Prompt](benchmarks/banking/prompt.md) |

### Setelah tombol ditekan

| Jadwal kunjungan | Batas stok | Koneksi putus |
|:---:|:---:|:---:|
| [![Dialog jam buka dan lokakarya pukul 14.00](assets/gallery/schedule.png)](assets/gallery/schedule.png) | [![Tiga bungkus seharga Rp144.000 di keranjang, tombol tambah nonaktif](assets/gallery/cart-full.png)](assets/gallery/cart-full.png) | [![Galat TR-61 dengan tombol untuk memeriksa ulang status](assets/gallery/offline.png)](assets/gallery/offline.png) |
| Escape mengembalikan fokus ke tombol kunjungan. | [Dua bungkus](assets/gallery/cart-two.png) seharga Rp96.000. Tiga bungkus menghabiskan stok. | [Setelah dicoba lagi](assets/gallery/recovery.png), pemeriksaan berhasil tetapi transfer masih menunggu konfirmasi. |

<details><summary><b>Jelajahi alur lengkap · gambar, kode dan cara mencoba</b></summary>

| Prototipe | Desktop | Ponsel | Yang bisa dicoba pada demo lokal |
|---|---|---|---|
| [Press Room](benchmarks/poster/assisted/index.html) | [A](benchmarks/poster/baseline/desktop.png) / [B](benchmarks/poster/assisted/desktop.png) | [A](benchmarks/poster/baseline/mobile.png) / [B](benchmarks/poster/assisted/mobile.png) | Buka jadwal dengan Enter. Tutup dengan Escape dan periksa posisi fokus. |
| [Daun Sore](benchmarks/product/assisted/index.html) | [A](benchmarks/product/baseline/desktop.png) / [B](benchmarks/product/assisted/desktop.png) | [A](benchmarks/product/baseline/mobile.png) / [B](benchmarks/product/assisted/mobile.png) | Tambahkan dua bungkus, lalu satu lagi. Kosongkan keranjang dan coba tambah kembali. |
| [Arus](benchmarks/banking/assisted/index.html) | [A](benchmarks/banking/baseline/desktop.png) / [B](benchmarks/banking/assisted/desktop.png) | [A](benchmarks/banking/baseline/mobile.png) / [B](benchmarks/banking/assisted/mobile.png) | Saring transfer yang belum pasti, buka TR-61 dan periksa status dua kali. |

**A** = tanpa panduan. **B** = diberi panduan. Semua nominal dan hasil transfer berupa simulasi.

</details>

### Prompt singkat, dashboard lengkap

> Buat dashboard keuangan studio kreatif kecil yang bagus dan khas, buat cek tagihan klien dan arus kas bulan ini. Bahasa Indonesia, data contoh, nyaman di laptop dan HP. Buat satu index.html interaktif yang bisa dibuka offline tanpa dependensi.

Prompt ini menentukan tugas dan perangkat, tetapi membiarkan pilihan visual terbuka. Pasangan ini menguji panduan terbaru untuk brief singkat. **A lulus 3/6 pemeriksaan, B 6/6.** Pada B, perubahan bulan memperbarui arus kas dan kontrol tagihan berfungsi di HP. Lima prompt terdahulu yang lebih terperinci menghasilkan skor seri 30/30 untuk masing-masing kondisi.

[![Dashboard studio versi dengan skill, berisi tagihan dan arus kas bulanan](benchmarks/short-brief/assisted/desktop.png)](benchmarks/short-brief/assisted/desktop.png)

[Desktop tanpa skill](benchmarks/short-brief/baseline/desktop.png) · [Ponsel tanpa skill](benchmarks/short-brief/baseline/mobile.png) · [Ponsel dengan skill](benchmarks/short-brief/assisted/mobile.png) · [Kriteria](benchmarks/short-brief/criteria.md)

## Mulai

1. Unduh repositori dan pilih **satu** bahasa. Salin seluruh folder `locales/id/make-it-matter/` atau `skills/make-it-matter/` ke direktori skill proyek. Sertakan referensi dan lisensinya.
2. Alternatifnya, jalankan alat bantu Python 3.10+ dari akar repositori. Ganti `../toko` dengan proyek yang sudah ada. Tambahkan `--dry-run` untuk melihat tujuan tanpa menulis file.

```sh
python tools/install.py opencode --project "../toko" --lang id --commands
```

3. Coba `/mim Tinjau risiko pembayaran ganda di checkout ini. Jangan mengedit dahulu.` Perintah opsional OpenCode `/mim` dan `/make-it-matter` memakai panduan yang sama. Periksa riwayat alat untuk melihat apakah agen memuat skill atau membaca filenya. Jawaban bagus saja belum membuktikan aktivasi.

| Agen | Jalur di dalam proyek | Yang diperiksa |
|---|---|---|
| OpenCode | `.opencode/skills/make-it-matter/` | Salinan file, templat perintah dan konflik nama |
| Claude Code | `.claude/skills/make-it-matter/` | Salinan file dan perlindungan dari penimpaan |
| Codex | `.agents/skills/make-it-matter/` | Salinan file dan perlindungan dari penimpaan |

Uji memakai proyek sementara. Aktivasi langsung di setiap aplikasi belum diuji. [Pasang, perbarui dan lepas](docs/install.id.md) · [Contoh prompt dan cara memeriksa aktivasi](docs/usage.id.md)

## Bandingkan hasil dari prompt yang sama

![Press Room desktop. A memakai burung pembawa cetakan. B memakai kertas berlari dengan rol tinta.](assets/press-room.png)

Versi **A** tidak diberi Make It Matter. Versi **B** mendapat panduan secara eksplisit. Di tiap pasangan, tugasnya sama. A mengelompokkan tanggal, tempat dan tombol di bawah judul. B memberi ilustrasi lebih banyak ruang dan menaruh detail di bilah bawah. Mana yang lebih memudahkan rencana kunjungan?

Buka `benchmarks/index.html` secara lokal. Pilih **Bahasa Indonesia**, lalu **Sembunyikan label** sebelum memperlihatkan pasangan kepada penilai. Posisi diacak dan tetap sama saat label ditampilkan kembali. Gunakan [lembar penilaian](docs/review-card.id.md) untuk mencatat pilihan atau hasil seri. Tautan HTML di GitHub menampilkan kode; buka file hasil unduhan di browser untuk berinteraksi.

[Hasil dan batas pengujian](benchmarks/RESULTS.id.md) · [Prosedur uji](benchmarks/run.md) · [Masukan asli](benchmarks/original-inputs.json)

## Selain tampilan

| Pekerjaan | Yang perlu dilihat | Bukti |
|---|---|---|
| Pesan pelanggan | “We don’t know whether any data was lost.” Naskah mempertahankan ketidakpastian dan dua waktu UTC. | [Pesan dan kode](benchmarks/engineering/assisted/result.md) |
| Tinjauan kode | `if x is not None` mempertahankan angka nol dan duplikasi. `if x` membuang nol. | [Kasus uji](benchmarks/engineering/assisted/grading.json) |
| Performa game | Median turun dari 18 menjadi 16 ms, tetapi dua frame masih melewati anggaran 60 FPS. | [Analisis frame dan HUD](benchmarks/engineering/assisted/result.md) |
| Editorial | Pengunjung perpustakaan butuh jadwal penghentian. Staf perlu jumlah rekaman dan aturan membuka layanan kembali. | [Artikel dan panduan staf](benchmarks/editorial/assisted/result.md) |

<details><summary><b>Eksperimen terdahulu · Karsa Fulfillment</b></summary>

![Perbandingan historis dashboard Karsa di ponsel](examples/karsa/mobile.png)

B menggunakan panduan Indonesia lama sebelum edisi modular. Kedua dashboard lulus 12 pemeriksaan. Hanya B yang menampilkan status tertahan pesanan kedua tanpa menggulir pada 390 × 844. [Baca laporan](examples/karsa/RESULTS.id.md) · [Terjemahan Inggris](examples/karsa/english.png). Karsa tidak dihitung dalam skor saat ini.

</details>

## Enam belas referensi

| Tugas | Panduan |
|---|---|
| Menentukan arah visual tanpa menyembunyikan aksi utama | [Desain](locales/id/make-it-matter/references/design.md) · [Detail visual](locales/id/make-it-matter/references/visual-craft.md) · [Gaya](locales/id/make-it-matter/references/styles.md) |
| Membersihkan layar yang generik, atau meninjau dan menilainya | [Ciri generik](locales/id/make-it-matter/references/ui-tells.md) · [Tinjauan](locales/id/make-it-matter/references/review.md) |
| Menyesuaikan untuk iOS, Android, web atau bahasa kanan ke kiri | [Platform](locales/id/make-it-matter/references/platforms.md) |
| Menyunting naskah dan teks antarmuka, Indonesia atau Inggris | [Tulisan](locales/id/make-it-matter/references/writing.md) |
| Membangun formulir, status, akses papan ketik dan pemulihan | [Frontend](locales/id/make-it-matter/references/frontend.md) · [Aksesibilitas](locales/id/make-it-matter/references/accessibility.md) |
| Memperbaiki rasa bermain, tampilan dan waktu frame game | [Game](locales/id/make-it-matter/references/games.md) · [Grafis](locales/id/make-it-matter/references/games-graphics.md) · [Resep](locales/id/make-it-matter/references/games-recipes.md) · [Optimasi](locales/id/make-it-matter/references/games-optimization.md) |
| Mencari penyebab halaman atau aplikasi lambat | [Performa](locales/id/make-it-matter/references/performance.md) |
| Menelusuri regresi dan membandingkan pilihan | [Rekayasa](locales/id/make-it-matter/references/engineering.md) · [Verifikasi](locales/id/make-it-matter/references/verification.md) |

[Peta cakupan](docs/coverage.id.md) mencatat apa yang diambil dari tujuh skill sumber, apa yang diubah dan apa yang sengaja ditinggalkan. Pengujian di atas memakai v0.1.0; v0.2.0 belum diuji ulang.

## Proyek

[Kontribusi](CONTRIBUTING.md) · [Keamanan](SECURITY.md) · [Riwayat perubahan](CHANGELOG.md) · [MIT untuk kontribusi asli](LICENSE) · [Ketentuan pihak ketiga](NOTICE.md)
