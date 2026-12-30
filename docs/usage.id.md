# Menggunakan Make It Matter

[English](usage.md) · [Instalasi](install.id.md) · [Beranda](../README.id.md)

[Panduan utama](../locales/id/make-it-matter/SKILL.md) mengarahkan agen ke referensi sesuai pekerjaan. Anda juga bisa menyebut referensi yang diinginkan. Skill berisi instruksi. Menyebut namanya di prompt saja belum membuktikan agen memuatnya.

## Periksa pemasangan

Mulai sesi baru di proyek tujuan, lalu minta:

> Muat `make-it-matter`. Sebut jalur dan versi yang dibaca. Buka referensi desain. Jelaskan satu kondisi ketika ilustrasi membantu pengguna. Jangan ubah file.

Periksa riwayat pemuatan skill atau pembacaan file `make-it-matter/SKILL.md` dan `references/design.md`. Jawaban benar saja belum membuktikan aktivasi. Jika agen tidak dapat memuat skill, berikan kedua file sebagai konteks. Perintah opsional OpenCode dijelaskan di [panduan instalasi](install.id.md).

## Lima prompt yang bisa disesuaikan

| Pekerjaan | Prompt |
|---|---|
| Menyunting pesan | Gunakan Make It Matter untuk menulis ulang pemberitahuan pembayaran ini dalam 35 kata. Pertahankan ID, nominal dan ketidakpastian. Kembalikan pesannya saja. |
| Merancang produk | Gunakan Make It Matter untuk membuat dashboard tagihan studio kecil. Pakai data contoh. Buat klien yang terlambat membayar mudah ditemukan di HP. Uji halaman detail dengan papan ketik. |
| Meninjau sebelum mengedit | Gunakan Make It Matter untuk memeriksa diff ini. Telusuri pemanggil dan jalur galat. Berikan lokasi, pemicu, dampak dan uji regresi tiap temuan. Jangan mengedit. |
| Menyetel game | Gunakan Make It Matter untuk membandingkan level ini pada 30 dan 120 FPS. Samakan kamera serta rute. Pisahkan jarak hasil perhitungan dari waktu frame yang diukur. |
| Membandingkan versi | Gunakan Make It Matter untuk menilai dua alur pembayaran seluler saat transaksi gagal. Tunjukkan aksi yang aman, pemulihan, dan hal yang belum diperiksa. Hasil boleh seri. |

## Menilai hasil

Untuk tinjauan, cari bukti dan temuan sebelum usulan. Untuk implementasi, periksa interaksi terpenting dan satu jalur gagal. Untuk brief singkat, cari penanda data contoh. Lengkapi batas yang belum jelas bila menyangkut uang sungguhan, izin atau kehilangan data. Bandingkan tangkapan layar pada ukuran yang sama dan pisahkan pengamatan dari preferensi pengguna.
