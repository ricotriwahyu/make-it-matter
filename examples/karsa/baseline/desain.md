# Karsa Fulfillment — Spesifikasi operasional

## 1. Hierarki informasi dan alur operator

Karsa Fulfillment adalah ruang kerja operator toko kopi, bukan halaman promosi. Layar memprioritaskan keputusan yang paling berisiko: **status pembayaran sebelum pemenuhan**.

Urutan perhatian:

1. Header menetapkan merek, ruang kerja, dan kontrol muat ulang.
2. Ringkasan seluruh toko memisahkan snapshot pagi dari lima sampel terbaru. Setiap angka punya sumber/periode: **12 perlu diproses**, **3 pembayaran perlu diperiksa**, **Rp1.840.000 penjualan hari ini**.
3. Bilah `Pesanan terbaru` menyediakan pencarian ID/nama, filter pembayaran, hasil saat ini, dan `Hapus filter`.
4. Tabel/card daftar selalu mempertahankan ID, pelanggan, isi, total, pembayaran, pemenuhan, waktu, dan tombol detail.
5. Detail memakai drawer modal sehingga daftar dan konteks sampel tidak hilang.
6. KR-2047 hanya menyediakan inspeksi dengan alasan hold yang eksplisit. KR-2044 hanya menyediakan inspeksi dengan status refund yang belum selesai. KR-2048 satu-satunya pesanan yang boleh berpindah dari `Perlu diproses` ke `Sedang dikemas`.
7. Konfirmasi menjelaskan alasan dan konsekuensi. Sukses menutup dialog/detail, memperbarui baris, mengumumkan hasil, dan mengembalikan fokus ke tombol pembuka. Gagal mempertahankan data dan menyediakan coba lagi.

## 2. Layout desktop, tablet, dan mobile

### Desktop 1366×768

- Konten dibatasi 1240px dan dipusatkan; lebar kerja efektif memberi jarak napas tanpa dashboard terlihat seperti kumpulan kartu.
- Header gelap 66px, ringkasan bernuansa pasir 126px, lalu tabel bersih dengan garis pemisah satu tingkat.
- Ringkasan tiga metrik berada di satu baris. Ilustrasi cabang kopi buatan sendiri berada di sisi kanan sebagai aksen merek yang tidak mengambil fungsi kontrol.
- Toolbar judul dan filter satu baris. Daftar tabel menggunakan seluruh lebar untuk operator 6–8 jam.
- Detail pesanan adalah `dialog` kanan selebar maksimum 454px; layar utama diberi backdrop dan tidak bisa berinteraksi sampai ditutup.

### Tablet 768px

- Header dan ringkasan tetap, ringkasan memiliki satu baris penjelasan dan metrik.
- Toolbar menjadi dua baris: judul/count, lalu kontrol filter.
- Tabel berubah menjadi baris dua tingkat. Kolom pertama berisi ID, waktu dan pelanggan, kedua isi dan total, ketiga label status pembayaran dan pemenuhan, terakhir tombol Detail. Kepala tabel tetap tersedia bagi pembaca layar. Ilustrasi produk hanya muncul di detail pada lebar ini.
- Semua informasi kritis tetap terlihat: ID/waktu, pelanggan, isi, total, pembayaran, pemenuhan, detail.

### Mobile 390px

- Header ringkas tetapi nama `Karsa` dan `Fulfillment` tetap terbaca. `Muat ulang` tetap punya label aksesibel.
- Tiga metrik tetap satu baris, dengan tipe angka yang mengecil; sumber ringkasan tetap ada.
- Pencarian satu baris penuh, select dan `Hapus filter` satu baris berikutnya.
- Setiap pesanan menjadi kartu-baris tanpa kartu dekoratif: ID/nama/detail, isi, total, pembayaran, pemenuhan. Informasi kritis tidak dihilangkan dan tidak memerlukan scroll horizontal.
- Drawer detail mengambil penuh layar. Kontrol memiliki target sentuh minimum 44px.

Breakpoint: `1190px` merapatkan kolom, `1050px` mengubah tabel menjadi grid, `850px` menyesuaikan ringkasan, `700px` masuk layout mobile, `370px` menata ulang ukuran tipe dan kontrol untuk perangkat 320–370px.

## 3. Komponen, state, dan aturan interaksi

| Komponen | State/copy | Aturan interaksi |
|---|---|---|
| Ringkasan | Normal; `Cuplikan awal hari ini` | Angka hanya berasal dari prompt, bukan count lima baris. |
| Daftar | Normal; `5 dari 5 pesanan dalam sampel` | Lima baris tampil langsung tanpa parameter URL. |
| Pencarian | `Cari pesanan`, placeholder `ID pesanan atau nama pelanggan` | Case-insensitive; cocok ke ID atau nama. |
| Select pembayaran | `Semua pembayaran`, `Belum terkonfirmasi`, `Terbayar`, `Dikembalikan` | Nilai native wajib `all`, `hold`, `paid`, `return`. |
| Hapus filter | Disabled saat filter bersih | Mengembalikan query dan select ke semua; count tetap menegaskan jumlah sampel. |
| Loading | `Memuat pesanan terbaru…` | Ditampilkan selama 650ms saat simulasi muat ulang/pemuatan pertama gagal. |
| Gagal memuat | `Daftar pesanan gagal dimuat`; `Pesanan belum bisa ditampilkan. Coba muat ulang daftar.`; `Coba lagi` | `?fail=list` gagal sekali, retry sukses. Data tidak diubah. |
| Hasil kosong | `Tidak ada pesanan yang cocok` | Alasan dan `Tampilkan semua pesanan` tersedia; jumlah menjadi `0 dari 5 pesanan dalam sampel`. |
| Detail | Drawer `dialog`, `Detail KR-xxxx`, tombol close bernama | Dibuka lewat tombol baris; Escape menutup dan mengembalikan fokus ke tombol pembuka. Backdrop juga menutup. |
| Pembayaran hold | `Pembayaran belum terkonfirmasi` | Tidak ada tombol pemenuhan. Copy melarang tagih ulang dan persiapan pengiriman. |
| Refund | `Refund masih ditinjau` | Tidak ada tombol pemenuhan. Copy menegaskan belum berarti refund selesai dan melarang proses refund lagi. |
| Siapkan KR-2048 | `Pesanan bisa disiapkan`; `Siapkan pesanan` | Satu-satunya aksi status yang tersedia; pesanan lain hanya diperiksa. |
| Konfirmasi | `Mulai pengemasan KR-2048?`; `Batal`; `Mulai pengemasan` | Dialog menjelaskan pembayaran, transisi status, konsekuensi pengemasan, belum dikirim, dan tidak ditagih lagi. Escape/Batal kembali ke detail. |
| Aksi berjalan | `Memproses…` | Tombol konfirmasi dan batal disabled. Guard `saving` menolak klik ganda. Simulasi 650ms. |
| Aksi gagal | `Perubahan gagal disimpan. Status KR-2048 tetap “Perlu diproses”. Coba lagi atau batalkan.` | `?fail=action` hanya gagal pada percobaan pertama, data dan detail tetap; tombol berubah `Coba lagi`, retry sukses tanpa reload. |
| Aksi berhasil | `KR-2048 berhasil diperbarui. Status sekarang: Sedang dikemas.` | Detail ditutup, baris diperbarui, hasil diumumkan lewat `role=status`. Fokus kembali ke pembuka. Pemberitahuan tetap di atas daftar sampai ditutup. |
| Refresh | `Muat ulang daftar` | Menampilkan loading dan menjaga data; `?fail=list` memakai percobaan awal sebagai failure lalu sukses. |

Kontrak `data-testid` pada implementasi: `search`, `payment`, `clear`, `count`, `open-KR-2048`, `open-KR-2047`, `open-KR-2046`, `open-KR-2045`, `open-KR-2044`, `detail`, `prepare`, `confirm`, `cancel`, `refresh`, dan `retry`.

### Keyboard dan perlindungan tindakan

- Tab bergerak dari Muat ulang ke Cari pesanan, Pembayaran, Hapus filter (jika aktif), lalu Detail sesuai urutan hasil. Shift+Tab bergerak balik. Enter atau Spasi mengaktifkan tombol. Pencarian dan filter digabung dengan syarat **keduanya cocok**. Menghapus filter memindahkan fokus ke pencarian.
- Saat detail dibuka, fokus berada di **Tutup detail pesanan**, kemudian **Siapkan pesanan** bila tersedia. Dialog modal membatasi interaksi pada lapisan teratas. Konfirmasi memfokuskan **Batal** dahulu agar Enter berulang tidak langsung mengubah status. Escape mengembalikan fokus satu tingkat: ke Siapkan pesanan lalu ke Detail baris asal.
- Selama penyimpanan 650 ms, Escape tidak membatalkan persetujuan yang sudah dikirim. Saat gagal, pesan `role=alert` muncul di konfirmasi; fokus ke **Coba lagi**. Batal tetap tersedia. Saat berhasil, aksi tidak muncul lagi walaupun daftar dimuat ulang. Ringkasan seluruh toko tetap mengacu pada awal hari.

## 4. Token visual

| Token semantik | Nilai | Pemakaian |
|---|---|---|
| Ink | `#2e2722` | Teks kerja |
| Espresso | `#32231f` | Header merek |
| Rust | `#963e22` | Aksi utama, aksen operasional |
| Paper | `#f9f7f2` | Latar aplikasi |
| Sheet | `#fffefa` | Permukaan tabel, kontrol, dialog |
| Sand | `#efe6d6` | Ringkasan dan latar konteks |
| Line | `#e1dbd0` | Pembatas |
| Muted | `#6c625a` | Waktu, deskripsi, label sekunder |
| Green/Mint | `#215941` / `#e5f1e8` | Terbayar, hasil sukses |
| Amber/Honey | `#804500` / `#ffebc0` | Belum terkonfirmasi, ditahan |
| Slate/Lilac | `#514c60` / `#eeebf3` | Dikembalikan, refund ditinjau |
| Error/Rose | `#942e22` / `#ffede7` | Kesalahan penyimpanan |
| Edge | `#c9bfb1` | Batas kontrol |
| Focus | `#0067b2` | Outline keyboard 3px dengan offset 3px |

- Tipografi kerja memakai `Segoe UI`/system sans untuk scan cepat; judul memakai Georgia sebagai karakter editorial kopi.
- Skala judul 32px desktop, 29px tablet, 27px mobile. Angka metrik 32px desktop dan adaptif di mobile. Data 14px, isi detail 15px, status 13px, kepala tabel 12px. Angka tabular menjaga posisi nominal dan waktu.
- Fokus di header gelap memakai `#98d8ff`. Kontrol minimal 44px. Batas tombol menggelap ketika penunjuk melintas, latar menggelap saat ditekan. Indikator proses berhenti berputar bila pengguna meminta gerak terbatas; teks proses tetap tampil.
- Spasi dominan 8/12/16/20/24px. Radius 8px untuk kontrol, 12px untuk sheet. Elevation hanya pada drawer/modal.
- Badge status memakai ikon dan teks, bukan warna tunggal. Hold juga memiliki latar baris dan garis aksen.
- Tidak ada gradien, badge buatan, animasi berlebihan, ikon di setiap label, atau kartu dekoratif bertumpuk.

## 5. Copy final

### Header dan ringkasan

- `Karsa` / `Fulfillment`
- `Muat ulang daftar`
- `Ringkasan seluruh toko`
- `Cuplikan awal hari ini`
- `Perlu diproses` / `Pembayaran perlu diperiksa` / `Penjualan hari ini`

### Daftar dan filter

- `Pesanan terbaru`
- Normal: `5 dari 5 pesanan dalam sampel`
- Pencarian: `Cari pesanan`
- Placeholder: `ID pesanan atau nama pelanggan`
- `Pembayaran`; opsi: `Semua pembayaran`, `Belum terkonfirmasi`, `Terbayar`, `Dikembalikan`
- `Hapus filter`, `Detail`, `Tampilkan semua pesanan`

### Status dan perlindungan bisnis

- Pembayaran: `Terbayar`, `Belum terkonfirmasi`, `Dikembalikan`
- Pemenuhan: `Perlu diproses`, `Ditahan`, `Sedang dikemas`, `Siap dikirim`, `Refund ditinjau`
- Hold: `Jangan tagih ulang pelanggan atau siapkan pengiriman. Pesanan ditahan sampai pembayaran terkonfirmasi.`
- Refund: `Status pembayaran “Dikembalikan” belum berarti refund selesai. Jangan proses refund lagi.`
- Duplikasi: `Jangan siapkan paket kedua untuk pesanan ini.`

### State

- Loading: `Memuat pesanan terbaru…`
- Error daftar: `Daftar pesanan gagal dimuat` / `Pesanan belum bisa ditampilkan. Coba muat ulang daftar.` / `Coba lagi`
- Empty: `Tidak ada pesanan yang cocok` / `Periksa ID atau nama pelanggan, atau ubah filter pembayaran.`
- Konfirmasi: `Mulai pengemasan KR-2048?`
- Alasan: `Pembayaran Naya Putri sebesar Rp248.000 sudah terkonfirmasi.`
- Keputusan: `Batal` atau `Mulai pengemasan`. Saat menyimpan: `Memproses…`.
- Konsekuensi: `Status berubah dari Perlu diproses menjadi Sedang dikemas. Tim bisa mulai mengemas. Pesanan belum dikirim dan pelanggan tidak ditagih lagi.`
- Error aksi: `Perubahan gagal disimpan. Status KR-2048 tetap “Perlu diproses”. Coba lagi atau batalkan.`
- Sukses: `KR-2048 berhasil diperbarui. Status sekarang: Sedang dikemas.`

## 6. Implementasi prototipe

`index.html` adalah file mandiri: CSS, JavaScript, SVG ilustrasi kopi, ikon, data, dan interaksi seluruhnya lokal. Tidak ada package, backend, font eksternal, request jaringan, transaksi, cetak, navigasi palsu, atau asset eksternal.

Parameter lokal:

- `index.html?fail=list`: memulai loading 650ms, pemuatan awal gagal, tombol `retry` berhasil tanpa mengubah filter.
- `index.html?fail=action`: klik konfirmasi pertama gagal setelah 650ms; dialog tetap terbuka, data aman, `confirm` menjadi coba lagi, dan percobaan berikutnya berhasil tanpa reload.

Data berada di memori tab. **Muat ulang daftar** mempertahankan hasil perubahan dan filter; memuat ulang dokumen di browser mengembalikan kondisi awal simulasi. Perlindungan klik ganda berlaku di tab yang sama. Tidak ada sinkronisasi antaroperator.

## 7. Acceptance criteria

- [ ] Tanpa parameter, lima pesanan sampel tampil dan count menyebut `5 dari 5 pesanan dalam sampel`.
- [ ] Snapshot menampilkan tepat 12, 3, dan Rp1.840.000 serta sumber/periode `Cuplikan awal hari ini`.
- [ ] Pencarian `Naya` menampilkan KR-2048. Tambahkan `hold`: hasil kosong, jumlah `0 dari 5 pesanan dalam sampel`. Hapus teks saja: muncul KR-2047. Tanpa teks, `paid` menghasilkan tiga baris dan `return` satu baris. Pencarian `  kr-2047  ` juga cocok.
- [ ] `clear` menghapus query, mengembalikan select `all`, dan mengembalikan lima hasil.
- [ ] `open-KR-2047` membuka `detail`, menampilkan `Belum terkonfirmasi`, alasan hold, dan tidak menampilkan `prepare`.
- [ ] `open-KR-2044` menampilkan `Refund ditinjau` dan bukan `refund selesai`.
- [ ] `open-KR-2048` menampilkan `prepare`; `prepare` membuka konfirmasi dengan alasan dan konsekuensi nyata.
- [ ] `cancel` atau Escape dari konfirmasi kembali ke detail; Escape dari detail kembali ke tombol pembuka.
- [ ] Selama aksi 650ms, `confirm` dan `cancel` disabled; klik ganda tidak menghasilkan perubahan ganda.
- [ ] Sukses mengubah hanya KR-2048 menjadi `Sedang dikemas`, menutup modal/detail, memperbarui row, dan mengumumkan keberhasilan.
- [ ] `?fail=list` gagal pada pemuatan pertama dan `retry` sukses.
- [ ] `?fail=action` gagal pada konfirmasi pertama, menjaga status, lalu retry sukses tanpa reload.
- [ ] Tab melewati refresh, search, payment, clear jika aktif, lalu Detail. Dalam detail, urutannya Tutup lalu Siapkan pesanan jika tersedia. Dalam konfirmasi, Batal lalu Mulai pengemasan. Fokus terlihat.
- [ ] Label kontrol ikon memakai `aria-label`, dialog memakai role native modal, hasil dan announcement memakai live region.
- [ ] Pada 768px dan 390px, semua informasi kritis tetap tersedia; mobile tidak memerlukan horizontal scroll untuk status dan tindakan.

## 8. Verifikasi lokal

Pengujian lokal dilakukan dengan Python Playwright dan browser channel `msedge`:

- membuka detail KR-2047;
- mencari `Naya`;
- memilih `Belum terkonfirmasi`;
- memastikan aksi yang tidak boleh dilakukan tidak muncul;
- menutup detail dengan Escape dan memeriksa fokus kembali;
- menjalankan alur KR-2048 sampai sukses;
- menjalankan `?fail=list` dan retry;
- menjalankan `?fail=action` dan retry tanpa reload;
- mengecilkan viewport ke 768px dan 390px.

Hasil: alur di atas lulus. Pengujian juga memeriksa kombinasi filter kosong, pembatalan, klik ganda saat memproses, pembukaan ulang setelah sukses, pemuatan ulang daftar, dan batas horizontal sel serta kontrol pada 13 lebar dari 320px hingga 1366px. Uji berbasis DOM dan keyboard; keluaran suara pembaca layar belum diuji.

Bagian yang disimulasikan: pemuatan daftar, kegagalan pemuatan, perubahan status, kegagalan aksi, dan semua data bisnis. Tidak ada pembayaran, refund, pengiriman, atau backend nyata.
