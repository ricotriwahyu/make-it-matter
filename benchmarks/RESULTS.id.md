# Hasil pratinjau · 0.1.0

[English](RESULTS.md) · [Prosedur](run.md) · [Pembanding visual](index.html)

**Enam pasangan: A 33/36, B 36/36.** Lima brief terperinci menghasilkan skor seri 30/30. Pada brief singkat Studio, A lulus 3/6 dan B 6/6. Hanya Studio yang memakai revisi terbaru panduan v0.1.0. Satu keluaran per kondisi tidak membuktikan keunggulan umum atau selera visual.

| Tugas dan kriteria | A · Tanpa panduan | B · Make It Matter | Hasil |
|---|---|---|---|
| [Press Room](poster/criteria.md) · Inggris | [6/6](poster/baseline/grading.json) | [6/6](poster/assisted/grading.json) | [A](poster/baseline/index.html) / [B](poster/assisted/index.html) |
| [Daun Sore](product/criteria.md) · Indonesia | [6/6](product/baseline/grading.json) | [6/6](product/assisted/grading.json) | [A](product/baseline/index.html) / [B](product/assisted/index.html) |
| [Serah terima teknis](engineering/criteria.md) · Inggris | [6/6](engineering/baseline/grading.json) | [6/6](engineering/assisted/grading.json) | [A](engineering/baseline/result.md) / [B](engineering/assisted/result.md) |
| [Migrasi perpustakaan](editorial/criteria.md) · Inggris | [6/6](editorial/baseline/grading.json) | [6/6](editorial/assisted/grading.json) | [A](editorial/baseline/result.md) / [B](editorial/assisted/result.md) |
| [Arus](banking/criteria.md) · Panduan Inggris, UI Indonesia | [6/6](banking/baseline/grading.json) | [6/6](banking/assisted/grading.json) | [A](banking/baseline/index.html) / [B](banking/assisted/index.html) |
| [Studio](short-brief/criteria.md) | [3/6](short-brief/baseline/grading.json) | [6/6](short-brief/assisted/grading.json) | [A](short-brief/baseline/index.html) / [B](short-brief/assisted/index.html) |

## Perbedaan

- **Studio:** A tidak menandai data contoh. Pemilih bulan hanya menampilkan notifikasi, dan kontrol baris tagihan hilang di ponsel. B menandai simulasi, mengganti angka arus kas saat bulan berubah dan membuka detail dengan papan ketik di kedua ukuran. Data contoh kedua desain berbeda. Nilai berasal dari fungsi yang teramati, bukan besarnya nominal.
- **Arus:** A menyediakan pintasan terpisah ke transfer yang belum pasti. B menempatkan filter lebih tinggi dan menyorot transfer langsung dalam daftar. Pada keduanya, pemeriksaan ulang tidak mengubah status transfer, dan Escape mengembalikan fokus serta mempertahankan filter. [Ponsel A](banking/baseline/mobile.png) · [Ponsel B](banking/assisted/mobile.png).
- **Migrasi perpustakaan:** A membuka dengan waktu penghentian dan memisahkan langkah eskalasi. B menyebut jadwal migrasi dan tindakan jika staf tidak dapat memastikan kedua syarat pembukaan kembali. Keduanya memisahkan pengumuman publik dari prosedur internal.

- **Poster:** A menempatkan tanggal, lokasi dan tombol di bawah judul, di samping burung pembawa cetakan. B memakai ilustrasi kertas berlari dengan rol, huruf tinggi dan bilah informasi di bawah. A mendekatkan detail kunjungan ke judul. B memberikan lebih banyak ruang untuk nama acara dan ilustrasi. [Lihat keduanya](../assets/press-room.png).
- **Toko teh:** pada 390 px, A menaruh berat di sebelah judul. B menaruhnya dekat harga satuan. Ringkasan keranjang terlihat tanpa menggulir pada keduanya dan jumlah pembelian dibatasi tiga bungkus. [Ponsel A](product/baseline/mobile.png) · [Ponsel B](product/assisted/mobile.png).
- **Teknis:** pengumuman A berisi 24 kata, B 23 kata. Kedua fungsi mempertahankan nol dan duplikasi. Keduanya melaporkan perubahan median dari 18 ke 16 ms dan dua frame di atas anggaran. A mengusulkan ambang peringatan konkret. B mengikuti ambang yang sudah ada dan menambah uji pengurangan gerak. Kalimat B tentang target 60 FPS kurang luwes meski hitungannya benar.

## Batas pengujian

Microsoft Edge 159.0.4402.55 tanpa jendela, Playwright Python 1.65.2, Python 3.11.9, Windows. Uji memakai layar 1440 × 900 dan 390 × 844 dengan pengurangan gerak. Permintaan HTTP(S) dicegat dan dicatat. Tidak teramati permintaan keluar atau galat halaman. Cuplikan Python diperiksa lalu dijalankan dengan masukan iterator tambahan. Teks dan HUD dinilai lewat pemeriksaan isi dan peninjauan. Tidak diuji pada checkout produksi, mesin game atau pembaca layar fisik.

Sesi terpisah menerima prompt setara. Hanya B yang mendapat panduan modular. Versi model tiap sesi, durasi dan penggunaan token tidak terekam secara independen. Hasil ini membandingkan artefak yang disimpan. [Eksperimen Karsa terdahulu](../examples/karsa/RESULTS.id.md) tidak dihitung.
