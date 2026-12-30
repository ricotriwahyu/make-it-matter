# Prompt desain serius

Anda adalah product designer dan frontend engineer yang bertanggung jawab atas dashboard operasional, bukan sekadar pembuat mockup.

Buat desain responsif untuk **Karsa Fulfillment**, dashboard internal toko kopi berlangganan di Indonesia. Operator memakainya 6–8 jam per hari pada laptop 1366×768, tetapi supervisor juga membukanya pada tablet 768px. Produk tidak boleh terlihat seperti landing page atau template SaaS generik.

## Tujuan utama

Operator harus bisa:

1. Menemukan pesanan yang pembayarannya belum pasti.
2. Memeriksa detail pesanan tanpa kehilangan konteks daftar.
3. Mencetak atau menyiapkan pesanan yang sudah terbayar.
4. Menghindari pengiriman ganda, refund ganda, dan perubahan status tanpa alasan.
5. Menyelesaikan pekerjaan dengan keyboard dan layar sempit.

## Data simulasi untuk prototipe

Gunakan data ini, jangan menambah angka bisnis atau klaim performa:

| ID | Pelanggan | Pesanan | Total | Pembayaran | Pemenuhan | Waktu |
|---|---|---|---:|---|---|---|
| KR-2048 | Naya Putri | 2 × Flores Honey, 1 × Filter 02 | Rp248.000 | Terbayar | Perlu diproses | 08:42 |
| KR-2047 | Bagas Rahman | 1 × Sumatra Gayo 250g | Rp119.000 | Belum terkonfirmasi | Ditahan | 08:35 |
| KR-2046 | Sinta Lestari | 1 × Langganan Espresso Bulanan | Rp189.000 | Terbayar | Sedang dikemas | 08:18 |
| KR-2045 | Dimas Ardi | 3 × Cold Brew Bottle | Rp276.000 | Terbayar | Siap dikirim | 07:56 |
| KR-2044 | Rara Wijaya | 1 × Java Preanger 500g | Rp156.000 | Dikembalikan | Refund ditinjau | 07:41 |

Ringkasan yang boleh tampil: **12 perlu diproses**, **3 pembayaran perlu diperiksa**, **Rp1.840.000 penjualan hari ini**. Tampilkan sumber atau periode bila ringkasan membutuhkannya. Jangan menampilkan “naik 24%”, “10.000 pelanggan”, atau status yang tidak ada di data.

## Batasan produk

- Status pembayaran “Belum terkonfirmasi” berarti jangan mengulang charge dan jangan mengizinkan operator menyiapkan pengiriman.
- “Refund ditinjau” bukan “refund selesai”.
- Aksi yang mengubah status membutuhkan konfirmasi dan harus menjelaskan hasilnya.
- Pencarian harus menerima ID pesanan atau nama pelanggan.
- Filter harus bisa dihapus dan tidak boleh menghilangkan konteks jumlah hasil.
- Detail pesanan harus bisa ditutup dengan Escape dan tidak boleh mengunci halaman tanpa jalan keluar.
- Gunakan bahasa Indonesia yang ringkas. Hindari “Oops”, “seamless”, “powerful”, “solusi terbaik”, dan teks instruksi yang hanya mengulang label tombol.
- Gunakan warna sebagai penguat, bukan satu-satunya penanda status.
- Jangan gunakan gradien, kartu dekoratif berlapis, badge yang tidak berasal dari data, animasi berlebihan, atau ikon di setiap label.

## Keadaan wajib

Desain harus menjelaskan keadaan normal, loading daftar, hasil kosong setelah filter, kegagalan memuat data, pembayaran belum terkonfirmasi, aksi sedang diproses, aksi berhasil, dan aksi gagal. Tulis teks nyata untuk keadaan tersebut. Sediakan fokus terlihat, nama aksesibel untuk kontrol ikon, urutan Tab yang masuk akal, target sentuh yang cukup, dan perilaku pada lebar 768px serta 390px.

## Keluaran

Hasilkan:

1. Hierarki informasi dan alur operator.
2. Layout desktop, tablet dan mobile.
3. Komponen beserta state dan aturan interaksinya.
4. Token warna semantik, tipografi, spasi, radius dan fokus.
5. Copy final untuk judul, filter, status, error, empty state, konfirmasi dan sukses.
6. Implementasi prototipe yang bisa diklik tanpa backend nyata.
7. Acceptance criteria yang bisa diuji.
8. Serahkan satu prototipe mandiri `index.html` dengan CSS dan JavaScript lokal di dalam file dan satu `desain.md` untuk spesifikasi serta kriteria. Penilai akan membandingkan dua hasil secara terpisah. Jangan sisipkan perbandingan atau catatan desain di layar operator.

## Kontrak interaksi untuk pengujian yang sama

Tampilkan lima pesanan sebagai sampel terbaru, jelas berbeda dari ringkasan seluruh toko yang merupakan snapshot awal hari ini. Buka detail menggunakan tombol di daftar. KR-2048 adalah satu-satunya pesanan yang bisa beralih dari “Perlu diproses” ke “Sedang dikemas”. Jelaskan alasan dan konsekuensi di konfirmasi. Cegah perubahan ganda, jaga data saat gagal, izinkan coba lagi dan umumkan keberhasilan. Pesanan lainnya hanya bisa diperiksa. Jangan tambahkan transaksi, cetak, navigasi palsu atau kontrol yang tidak berfungsi. Gunakan desain yang terlihat matang dan khas merek kopi, keterbacaan tinggi dan tata letak efisien. Gunakan ilustrasi vektor buatan sendiri bila mendukung fungsi. Dilarang memuat sumber eksternal.

Untuk uji otomatis, tetapkan atribut `data-testid` berikut (tidak terlihat pengguna): `search` pada input, `payment` pada select native dengan nilai all, hold, paid, return; `clear` untuk hapus filter; `count` untuk jumlah hasil; `open-KR-2048` dan seterusnya untuk tiap tombol detail; `detail` untuk wadah detail; `prepare`, `confirm`, `cancel` untuk mulai, setujui, batalkan; `refresh` untuk muat ulang dan `retry` untuk coba lagi setelah gagal memuat. Dukung parameter lokal `?fail=list` (pemuatan pertama gagal, coba lagi sukses) dan `?fail=action` (konfirmasi pertama gagal, coba lagi sukses tanpa memuat ulang). Tanpa parameter, buka langsung pada daftar normal. Simulasikan proses 500–800 ms. Setelah sukses tutup detail, perbarui baris dan tampilkan pemberitahuan. Escape dari konfirmasi kembali ke detail; Escape dari detail mengembalikan fokus ke tombol pembuka. Beri akses penuh dari keyboard dan jangan sembunyikan informasi kritis di layar kecil.

Sebelum menyatakan selesai, uji alur membuka detail KR-2047, mencari Naya, memfilter “Belum terkonfirmasi”, mencoba aksi yang tidak boleh dilakukan, menutup detail dengan Escape, dan mengecilkan viewport. Nyatakan bagian yang hanya disimulasikan.
