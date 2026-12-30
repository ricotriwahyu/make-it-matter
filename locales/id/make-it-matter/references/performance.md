# Diagnosis performa

Tentukan gejala dan batas pengukuran: masukan sampai respons terlihat, navigasi sampai isi berguna, atau satu frame pada adegan yang dapat diulang. Tetapkan perangkat, build, data, kondisi cache, ukuran layar dan alat ukur. Pisahkan pengujian awal dan saat cache sudah terisi. Catat jumlah dan satuan.

1. Ambil data awal dan rekaman bila tersedia. Pisahkan waktu menunggu I/O dari komputasi, tata letak, gambar ulang, kerja GPU, dekode dan tekanan memori. Tahap bersamaan bisa tumpang tindih; jangan jumlahkan begitu saja sebagai durasi total.
2. Pilih penyumbang terbesar menurut bukti. Ubah satu variabel dan siapkan cara membatalkan. Untuk daftar, bandingkan pengurangan baris aktif dengan fokus dan kemudahan mencari. Untuk gambar, bandingkan ukuran dengan kualitas potongan. Untuk game, bandingkan skala render dengan keterbacaan petunjuk.
3. Ulangi dalam kondisi setara. Sajikan sampel atau ringkasan yang dapat direproduksi, median dan nilai ekstrem bila sampel memadai. Tulis selisih absolut sebelum persentase. Jika nilai awal nol, pakai selisih absolut saja. Pisahkan estimasi dari pengukuran.
4. Periksa regresi kualitas, memori, masukan, aksesibilitas dan pemulihan. Jika belum bisa mengukur, usulkan eksperimen berikutnya tanpa mengarang peningkatan.
