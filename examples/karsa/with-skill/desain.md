# Karsa Fulfillment — spesifikasi desain

## 1. Hierarki dan alur operator

**Pengguna:** operator toko kopi yang bekerja 6–8 jam per hari pada laptop 1366×768; supervisor memeriksa pada tablet 768px. **Tugas inti:** menemukan pembayaran belum pasti, membaca pesanan tanpa kehilangan daftar, lalu memulai pengemasan hanya untuk pesanan yang pembayaran dan statusnya jelas.

### Hierarki

1. **Konteks:** identitas Karsa, `Seluruh toko`, `Snapshot awal hari ini`, dan ringkasan 12 / 3 / Rp1.840.000.
2. **Daftar kerja:** `Pesanan terbaru`, cari, filter, jumlah hasil, lalu lima pesanan sampel.
3. **Bukti keputusan:** ID/waktu, pelanggan/produk, total, pembayaran, pemenuhan, dan tombol `Detail`.
4. **Detail:** status pembayaran sebagai pemeriksaan pertama, isi, total, catatan perlindungan, dan satu aksi yang valid.
5. **Konfirmasi:** alasan perubahan, konsekuensi, aksi batal/setuju, hasil sukses atau gagal.

### Alur utama

1. Operator memindai lima pesanan terbaru. Ringkasan awal hari diberi konteks terpisah agar tidak terbaca sebagai jumlah sampel.
2. Operator mencari ID atau nama, atau memilih status pembayaran. Jumlah hasil tetap terlihat.
3. Operator membuka `Detail`; dialog native menjaga fokus dan konteks daftar tetap ada di belakang.
4. `KR-2047` hanya menampilkan peringatan: pembayaran belum terkonfirmasi; tidak ada aksi persiapan.
5. `KR-2048` menampilkan `Siapkan pesanan`. Konfirmasi menjelaskan perubahan dari `Perlu diproses` ke `Sedang dikemas` dan menyatakan bahwa pesanan belum dikirim.
6. Simpan mensimulasikan 650 ms. Sukses memperbarui baris, menutup detail, mengembalikan fokus ke tombol pembuka, dan menampilkan pemberitahuan.

## 2. Layout responsif

### Desktop 1366×768

- Header espresso penuh dengan wordmark dan ringkasan tiga angka.
- Area kerja lebar 92%, daftar satu tabel enam kolom.
- Baris tabel menampilkan ID/waktu, pelanggan/produk, total, pembayaran, pemenuhan, dan detail.
- Detail muncul sebagai drawer native dari kanan; daftar tidak hilang dari konteks visual.

### Tablet 768px

- Ringkasan tetap di header, dengan angka dan label yang rapat.
- Pada 751–1050px, pencarian, pembayaran dan hapus filter berada dalam satu baris. Jumlah hasil pindah ke bawahnya.
- Tabel beralih menjadi baris grid: ID, total, pelanggan/produk, pembayaran, pemenuhan, dan detail tetap terlihat tanpa kolom penting hilang.
- Dialog tetap berfungsi sebagai panel setinggi viewport dengan isi dapat digulir.

### Mobile 390px / 375px / 320px

- Hingga 750px, header membagi wordmark dan konteks toko pada baris pertama, lalu tiga metrik pada baris berikutnya. Hingga 370px, penjualan mendapat baris sendiri.
- Pencarian penuh; filter pembayaran dan `Hapus filter` berada di bawahnya. Hingga 370px semua kontrol filter tersusun vertikal.
- Tiap pesanan menjadi kartu baris grid: ID + total, pelanggan/produk, pembayaran, pemenuhan, lalu tombol detail penuh pada lebar 320px.
- Dialog memenuhi viewport, tombol konfirmasi dan batal mudah dijangkau, detail tetap dapat digulir.
- Pada 390px, label pembayaran dan pemenuhan tidak hanya dibedakan melalui warna; status memakai ikon dan teks.

## 3. Komponen dan state

### Header

- Wordmark Karsa dengan ilustrasi ranting kopi buatan sendiri dalam SVG inline.
- Ringkasan valid hanya untuk snapshot seluruh toko: `12 Perlu diproses`, `3 Pembayaran perlu diperiksa`, `Rp1.840.000 Penjualan hari ini`.
- Tidak ada persentase, jumlah pelanggan, atau status bisnis tambahan.

### Filter

- `search` menerima ID dan nama pelanggan.
- `payment` adalah native select dengan nilai `all`, `hold`, `paid`, `return`.
- `clear` hanya aktif ketika filter berubah, menghapus keduanya, dan mengembalikan fokus ke pencarian.
- `count` mengumumkan `5 dari 5 pesanan dalam sampel` melalui `role="status"`. Pencarian mengabaikan kapitalisasi dan spasi tepi, mencocokkan sebagian ID atau nama, lalu mengambil irisan dengan filter pembayaran. Saat memuat atau gagal, pesan menggantikan angka agar data belum tersedia tidak terbaca sebagai nol hasil.

### Baris pesanan

- `Belum terkonfirmasi` diberi ikon peringatan, teks, latar madu lembut, dan aksen baris.
- `Terbayar` memakai ikon centang dan label.
- `Dikembalikan` memakai ikon arah balik dan label.
- Tombol detail memiliki nama aksesibel `Detail KR-2048, Naya Putri` dan `data-testid="open-KR-2048"`.

### Detail

- `data-testid="detail"` ada pada dialog. Fokus awal pada `Tutup detail pesanan`. Tab bergerak ke aksi yang tersedia; bagian luar dialog tidak aktif. Escape dari detail mengembalikan fokus ke tombol pembuka. Posisi gulir dan filter dipertahankan.
- Pembayaran berada sebelum isi pesanan untuk mendukung keputusan aman.
- Pesanan `KR-2047` menjelaskan: `Pembayaran belum terkonfirmasi. Jangan tagih ulang atau siapkan pengiriman sampai hasil pembayaran jelas.`
- Pesanan `KR-2044` menjelaskan: `Status “Dikembalikan” belum berarti refund selesai. Jangan ajukan refund lagi.`
- Pesanan yang sudah dikemas atau siap dikirim hanya memiliki `Kembali ke daftar`; tidak ada aksi palsu.

### Konfirmasi dan proses

- `prepare` hanya terlihat untuk `KR-2048` saat `Perlu diproses` dan `Terbayar`.
- Konfirmasi memberi efek yang dapat diamati: status pemenuhan berubah; pengiriman belum dilakukan.
- Konfirmasi menggantikan aksi di bagian bawah dialog yang sama. Fokus awal pada `Batal`. `cancel` dan Escape kembali ke `Siapkan pesanan` tanpa perubahan. Tombol silang menutup seluruh detail.
- Saat `Menyimpan…`, persetujuan, pembatalan dan tutup dinonaktifkan selama simulasi 650 ms. Escape tidak memutus penyimpanan. Penjaga di fungsi simpan juga menolak pemanggilan berulang. Ini mencegah perubahan status ganda dalam halaman; tidak ada proses pengiriman nyata.
- Kegagalan mempertahankan `Perlu diproses`, menampilkan pesan, dan mengubah tombol menjadi `Coba lagi` tanpa reload.
- Sukses memperbarui nilai fase, menutup panel, mengembalikan fokus, dan menampilkan `Status KR-2048 berhasil diubah menjadi “Sedang dikemas”.`

### State daftar

| Keadaan | Copy | Pemulihan |
|---|---|---|
| Normal | `5 dari 5 pesanan dalam sampel` | Cari, filter, detail |
| Loading | `Memuat daftar pesanan…` | Menunggu selesai |
| Kosong | `Tidak ada pesanan yang cocok` · `Periksa ID atau nama pelanggan, atau pilih status pembayaran lain.` | `Tampilkan semua sampel` |
| Gagal memuat | `Daftar gagal dimuat. Jumlah hasil belum diketahui.` · `Pencarian dan filter tetap berlaku saat Anda mencoba lagi.` | `Coba lagi`, filter tetap ada |
| Aksi berlangsung | `Menyimpan…` | Menunggu hasil |
| Aksi sukses | `Status KR-2048 berhasil diubah menjadi “Sedang dikemas”.` | Baris diperbarui |
| Aksi gagal | `Perubahan gagal disimpan. Status KR-2048 tetap “Perlu diproses”.` | `Coba lagi` |

## 4. Token desain

| Token | Nilai | Peran |
|---|---|---|
| `--espresso` | `#342019` | Header dan identitas mendalam |
| `--bean` | `#833B24` | Aksi utama dan ID pesanan |
| `--roast` | `#622910` | Hover/pressed aksi |
| `--paper` | `#F7F4ED` | Latar kerja |
| `--sheet` | `#FFFEFA` | Permukaan daftar/dialog |
| `--ink` | `#30261F` | Teks utama |
| `--muted` | `#695E54` | Metadata dan instruksi |
| `--line` | `#DED7CA` | Pembatas |
| `--leaf` | `#205C45` | Terbayar, sukses |
| `--amber` | `#854307` | Pembayaran belum pasti |
| `--plum` | `#684665` | Refund ditinjau |
| `--error` | `#952D25` | Kegagalan |
| `--focus` | `#0860AD` | Ring fokus keyboard |

- Tipografi kerja: Segoe UI atau system-ui, dasar 16px, tinggi baris 1,45, baris daftar 15px, metadata 14px. Angka tabular meratakan total. Georgia untuk judul halaman (34px, 24–28px pada ponsel), ID di kepala detail (30px) dan merek.
- Skala spasi: 4, 6, 8, 10, 12, 14, 16, 18, 20, 24, 26, 40px sesuai konteks.
- Radius utama 7–9px. Border tipis dan bayangan tidak dipakai sebagai dekorasi berlapis.
- Semua kontrol interaktif minimal 44px, fokus `outline: 3px solid #0860AD` dengan offset 3px.
- Setiap status memiliki teks, dengan ikon tambahan untuk pembayaran. Tidak ada animasi. Batas input `#998B7E`, latar peringatan `#FAE6B6`, sukses `#E7F2E9`, gagal `#FFF0EB`. Tombol utama beralih dari `--bean` ke `--roast` saat disorot, `--espresso` saat ditekan dan `--muted` saat menyimpan.

## 5. Copy final

- Judul: `Pesanan terbaru`
- Pencarian: `Cari pesanan`; placeholder `ID pesanan atau nama pelanggan`
- Filter: `Pembayaran`; opsi `Semua pembayaran`, `Belum terkonfirmasi`, `Terbayar`, `Dikembalikan`
- Aksi: `Muat ulang`, `Hapus filter`, `Detail`, `Siapkan pesanan`, `Kembali ke daftar`, `Batal`, `Mulai pengemasan`, `Coba lagi`
- Status: `Terbayar`, `Belum terkonfirmasi`, `Dikembalikan`, `Perlu diproses`, `Ditahan`, `Sedang dikemas`, `Siap dikirim`, `Refund ditinjau`
- Peringatan pembayaran: `Pembayaran belum terkonfirmasi. Jangan tagih ulang atau siapkan pengiriman sampai hasil pembayaran jelas.`
- Peringatan refund: `Status “Dikembalikan” belum berarti refund selesai. Jangan ajukan refund lagi.`
- Konfirmasi: `Mulai pengemasan KR-2048?` · `Pembayaran Naya Putri sudah terkonfirmasi. Status pemenuhan akan berubah dari Perlu diproses menjadi Sedang dikemas. Pesanan belum dikirim.`
- Sukses: `Status KR-2048 berhasil diubah menjadi “Sedang dikemas”.`

## 6. Kontrak prototipe

`index.html` mandiri: CSS, JavaScript, dan SVG lokal berada dalam satu file. Tidak ada backend, package, font, gambar, atau request eksternal. Data lima pesanan sama dengan prompt. Perubahan hanya hidup di memori halaman; ringkasan tetap snapshot awal hari.

### Atribut pengujian

Tersedia: `search`, `payment`, `clear`, `count`, `open-KR-2048`, `open-KR-2047`, `open-KR-2046`, `open-KR-2045`, `open-KR-2044`, `detail`, `prepare`, `confirm`, `cancel`, `refresh`, `retry`.

### Parameter simulasi

- Tanpa parameter: daftar normal.
- `?fail=list`: loading 650 ms, gagal, lalu `retry` memulihkan daftar setelah 650 ms dengan filter yang dipertahankan.
- `?fail=action`: konfirmasi pertama gagal setelah 650 ms tanpa mengubah status; percobaan berikutnya berhasil tanpa reload.
- Proses memakai delay 650 ms, dalam rentang 500–800 ms yang diminta.

## 7. Acceptance criteria

- [ ] Lima pesanan sampel dan tepat tiga ringkasan yang diizinkan tampil.
- [ ] Pencarian `Naya` menghasilkan hanya `KR-2048`; pencarian ID juga bekerja.
- [ ] Filter `Belum terkonfirmasi` menghasilkan `KR-2047`; jumlah hasil dan konteks tetap terlihat.
- [ ] `KR-2047` tidak memiliki aksi persiapan, dan alasannya terbaca.
- [ ] `KR-2044` menjelaskan bahwa refund ditinjau belum berarti selesai.
- [ ] Detail dapat ditutup dengan tombol silang atau Escape; fokus kembali ke pembuka. Pesanan baca saja juga memiliki tombol `Kembali ke daftar`.
- [ ] Hanya `KR-2048` yang dapat berpindah dari `Perlu diproses` ke `Sedang dikemas`.
- [ ] Konfirmasi menyebut alasan dan konsekuensi; Escape dari konfirmasi kembali ke detail.
- [ ] Simpan ganda dicegah; sukses menutup detail dan mengumumkan hasil.
- [ ] `?fail=list` memperlihatkan loading/error/retry; `?fail=action` mempertahankan data lama saat gagal dan retry berhasil tanpa reload.
- [ ] State loading, kosong, gagal, proses, sukses, dan error memiliki copy nyata.
- [ ] Tab order masuk akal, fokus terlihat, label aksesibel, dan target kontrol minimal 44px.
- [ ] Pada 768px dan 390px pembayaran, pemenuhan, pencarian, count, dan detail tetap dapat ditemukan serta digunakan.
- [ ] Tidak ada transaksi, cetak, navigasi palsu, badge rekaan, angka tambahan, atau klaim performa.

## 8. Verifikasi prototipe

**Dijalankan:** Python Playwright dengan channel `msedge`, headless, offline, pada lebar 1366, 1051, 768, 390, 375, 320, dan 683px. Diuji: daftar normal, pencarian Naya, filter pembayaran, hasil kosong, refresh, detail KR-2047, Escape, detail seluruh pesanan lain, `?fail=list`, aksi sukses, `?fail=action`, retry tanpa reload, pencegahan klik ganda, fokus, tinggi target, dan overflow horizontal.

**Hasil:** semua alur yang diuji lulus; tidak ada `pageerror` dan tidak ada permintaan eksternal. Pada 1366×768, kelima baris masuk dalam viewport. Pemuatan data, penyimpanan status, kegagalan satu kali, dan ringkasan merupakan simulasi. `Muat ulang` mempertahankan perubahan dalam halaman; memuat ulang tab mengembalikan data awal. Pembaca layar dan perangkat sentuh fisik belum diuji.
