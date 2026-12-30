# Implementasi frontend

Mulai dari rute nyata dan satu data perwakilan. Petakan pemilik data, platform, kontrol dan dampak sebelum mengubah markup. Ikuti komponen, token dan penamaan proyek. Utamakan kontrol semantik dan peningkatan bertahap sebelum menambah kerangka kerja baru.

1. Petakan setiap status: pemicu, pesan, aksi dan jalan keluar. Bedakan data lama, memuat, kosong, akses ditolak, luring dan hasil belum pasti. Pertahankan draf dan filter saat terjadi galat yang bisa dipulihkan. Cegah respons lama menimpa hasil baru.
2. Gunakan satu sumber kebenaran per bidang. Untuk tindakan berisiko, jelaskan akibat sebelum konfirmasi, cegah aktivasi berulang dan periksa hasil yang belum pasti sebelum mencoba lagi. Tombol nonaktif tidak menjamin otorisasi server atau mencegah duplikasi di backend.
3. Ikuti kendala isi. Uji label terpanjang, data pertama dan terakhir, data kurang lengkap, layar sempit dan lebar. Sesuaikan tata letak dengan isi, pertahankan satuan perbandingan dan sediakan ruang gambar. Pindahkan detail sekunder ke kontrol yang terjangkau jika perlu.
4. Hubungkan semua aksi. Jaga rute, nama bidang, kontrak analitik, pemulihan fokus dan perilaku papan ketik, kecuali diminta mengubahnya. Hindari pesan sukses palsu. Tandai simulasi dan sediakan galat yang bisa diulang dan dipulihkan.
5. Telusuri jalur sukses dan gagal pada hasil render. Periksa [aksesibilitas](accessibility.md) dan telusuri kelambatan terukur dengan [performa](performance.md).
