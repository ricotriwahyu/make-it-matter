# Karsa Fulfillment: perbandingan dua dashboard operasional

> **Perbandingan historis.** Versi B memakai [Make It Matter edisi awal dalam bahasa Indonesia](original-guide.md), sebelum panduan dibagi menjadi modul. Lihat [uji terbaru](../../benchmarks/README.md).

[English](RESULTS.md) · [Bahasa Indonesia](RESULTS.id.md) · [Prompt](BRIEF.id.md) · [Prosedur uji dalam bahasa Inggris](TESTING.md)

![Pesanan tertahan yang sama di kedua tampilan seluler](detail.png)

Dua sesi independen mendapat brief Indonesia yang sama. Hanya B yang diberi Make It Matter versi Indonesia. Setiap sesi membuat satu prototipe dengan data, aturan pembayaran, selector uji, simulasi galat dan target ukuran yang sama. Panduan Inggris diterjemahkan sesudahnya.

Setelah mengunduh repositori, buka `examples/karsa/index.html` untuk membandingkan kedua dashboard. Bahasa halaman pembanding dapat diganti. Teks dashboard tetap menggunakan bahasa Indonesia. Semua pesanan dan transaksi adalah simulasi lokal.

| Versi | Laptop | Tablet | Ponsel | Spesifikasi | Bukti |
|---|---|---|---|---|---|
| A · Tanpa skill gabungan | [Laptop](baseline/desktop.png) | [Tablet](baseline/tablet.png) | [Ponsel](baseline/mobile.png) | [Desain A](baseline/desain.md) | [Uji](baseline/grading.json), [layout](baseline/layout.json) |
| B · Dengan Make It Matter | [Laptop](with-skill/desktop.png) | [Tablet](with-skill/tablet.png) | [Ponsel](with-skill/mobile.png) | [Desain B](with-skill/desain.md) | [Uji](with-skill/grading.json), [layout](with-skill/layout.json) |

## Perbedaan desain

Keduanya lulus 12 pemeriksaan fungsi. A menempatkan ringkasan di bidang berilustrasi dan menambahkan gambar produk pada setiap pesanan. B memadukan ringkasan dengan kepala halaman, mengelompokkan pelanggan dan produk dalam satu kolom, serta menonjolkan pembayaran yang tertahan.

Pada 390 × 844, kedua desain menampilkan dua tombol detail. Bedanya, di B operator sudah dapat membaca **Belum terkonfirmasi** dan **Ditahan** pada pesanan kedua tanpa menggulir. Di A, kedua label ada di bawah batas layar. A lebih menonjolkan jenis produk. Untuk tugas menemukan pesanan tertahan, B lebih cocok. Tinggi halaman B 1.325 piksel CSS, sedangkan A 1.703 pada ukuran ini.

## Cara membaca hasil

Pemeriksaan dilakukan di Microsoft Edge dengan Playwright. Pengukuran tata letak menghitung tombol detail yang terlihat penuh sebelum menggulir. Lebih banyak tombol yang terlihat dapat mengurangi guliran namun menyisakan lebih sedikit ruang. Skor fungsi tidak mengukur selera visual, kinerja perangkat, kecepatan operator atau kesesuaian dengan semua teknologi bantu. Satu sesi per kondisi belum cukup untuk menyimpulkan keunggulan umum.

## Hasil
<!-- results -->

| Pemeriksaan | A · Tanpa skill gabungan | B · Make It Matter |
|---|---:|---:|
| Daftar dan ringkasan toko | Lulus | Lulus |
| Pencarian, filter dan jumlah | Lulus | Lulus |
| Hasil kosong dan reset | Lulus | Lulus |
| Pengaman pembayaran KR-2047 | Lulus | Lulus |
| Escape, fokus dan filter | Lulus | Lulus |
| Tiga pesanan lain hanya-baca | Lulus | Lulus |
| Batal dan Escape dari konfirmasi | Lulus | Lulus |
| Pencegahan kirim ulang dan status akhir | Lulus | Lulus |
| Pemulihan gagal memuat | Lulus | Lulus |
| Pemulihan gagal menyimpan | Lulus | Lulus |
| Lebar halaman daftar dan detail | Lulus | Lulus |
| Permintaan eksternal dan galat JS | Lulus | Lulus |
| **Total** | **12/12** | **12/12** |

### Tombol detail yang terlihat penuh sebelum menggulir

| Viewport | A | B |
|---|---:|---:|
| 1366 × 768 | 5/5 | 5/5 |
| 768 × 1024 | 5/5 | 5/5 |
| 390 × 844 | 2/5 | 2/5 |
