# Peta cakupan, v0.2.0

Apa yang diambil Make It Matter dari tujuh sumbernya, apa yang diubah dan apa yang ditinggalkan. Sumber dan lisensi ada di [SUMBER.md](../locales/id/make-it-matter/SUMBER.md).

## Cara menghitungnya

Empat peninjau independen, masing-masing agen AI terpisah, mendaftar aturan konkret di berkas sumber lalu mencarinya satu per satu di edisi Inggris. Ini dilakukan tiga kali: sebelum revisi selesai, setelah perbaikan pertama dan setelah perbaikan kedua. Tabel ini memuat hitungan ketiga. Butir terbuka yang mereka nilai layak ditambah sudah dimasukkan sesudahnya, dan **belum ada hitungan keempat**.

| Sumber | Aturan terdaftar | Tercakup di hitungan terakhir | Ditinggalkan dengan alasan | Sebagian atau belum ada saat itu |
|---|---|---|---|---|
| Stop Slop | 35 | 35 | 0 | 0 |
| Anti-AI-Slop Writing | 46 | 45 | 0 | 1 |
| Ponytail | 88 | 87 | 0 | 1 |
| Unslop UI | 66 | 62 | 3 | 1 |
| Unslop Anything | 344 | 339 | 2 | 3 |
| Gamedev | 538 | 500 (93%) | 10 | 28 |
| Impeccable | sekitar 803 | sekitar 704 (88%) | sekitar 10 | 89 |

Stop Slop, Anti-AI-Slop Writing dan Ponytail dihitung dua kali, bukan tiga; barisnya memuat hitungan kedua.

**Baca angka ini dengan hati-hati.** Semuanya hitungan tangan. Pembaca lain akan memecah aturannya dengan cara berbeda: peninjaunya memberi rentang 88 sampai 95% untuk Gamedev dan 83 sampai 91% untuk Impeccable. Teksnya direvisi mengikuti daftar peninjau sendiri, sehingga skornya diuntungkan. Aturan yang tercakup berarti teksnya memuat aturan itu, bukan berarti agen pasti menaatinya.

## Perbandingan buta dengan skill asli

Satu agen bekerja dengan skill asli dan agen lain dengan panduan ini, pada tugas yang sama. Dua juri per tugas, yang tidak tahu mana yang mana, menilai keduanya dengan kriteria yang ditulis sebelumnya. Tiap kondisi dijalankan sekali, jadi ini contoh, bukan persentase. Keluarannya tidak disimpan di repositori ini.

| Tugas | Skill asli | Panduan ini | Pilihan kedua juri |
|---|---|---|---|
| Email Indonesia dan posting Inggris | 5,5 dan 5,5 dari 6 | 6 dan 6 dari 6 | Panduan ini, tipis |
| Review kode dengan kesalahan yang ditanam | 7,5 dan 7,5 dari 8 | 7,5 dan 7,5 dari 8 | Panduan ini, tipis |
| Layar meja depan klinik | 8 dan 7,5 dari 8 | 7,5 dan 7,5 dari 8 | Skill asli, tipis |
| Rencana kabin Godot | 8 dan 8 dari 8 | 7,5 dan 8 dari 8 | Skill asli, tipis |
| Hitung stok di ponsel, setelah revisi | 7,5 dan 7,5 dari 8 | 8 dan 8 dari 8 | Skill asli, tipis |
| Rencana platformer Unity, setelah revisi | 7,5 dan 7,5 dari 8 | 7,5 dan 7,5 dari 8 | Skill asli, tipis |

Panduan ini disunting setelah tiap putaran untuk menjawab temuan juri. Suntingan terakhir belum dicoba.

## Ke mana tiap kelompok masuk

| Kelompok sumber | Referensi |
|---|---|
| Frasa, kata, struktur, ritme, format kanal, suara, penilaian | [Tulisan](../locales/id/make-it-matter/references/writing.md) |
| Perubahan terkecil, tingkat kedalaman, review, audit, utang, tugas ke pull request | [Engineering](../locales/id/make-it-matter/references/engineering.md) |
| Brief, arah, jenis layar, tahap kerja, orientasi awal, dokumen desain | [Desain](../locales/id/make-it-matter/references/design.md) |
| Huruf, warna, tata letak, gerak, lebih berani, lebih tenang, sarikan, kesenangan, efek | [Detail visual](../locales/id/make-it-matter/references/visual-craft.md) |
| Ciri generik dengan alasan mempertahankan, grafik, pola pencarian, pagar pengaman | [Ciri UI generik](../locales/id/make-it-matter/references/ui-tells.md) |
| Monochrome, editorial, iOS native, Material You | [Gaya](../locales/id/make-it-matter/references/styles.md) |
| Audit, kritik, keparahan, skor, persona, tindak lanjut | [Tinjauan](../locales/id/make-it-matter/references/review.md) |
| iOS, Android, stack, web, adaptasi, kanan ke kiri, bahasa, perintah tangkapan | [Platform](../locales/id/make-it-matter/references/platforms.md) |
| Status, mutasi, gestur, ketahanan | [Frontend](../locales/id/make-it-matter/references/frontend.md) |
| Nama, papan ketik, status, batas bawah, cuplikan pengukur | [Aksesibilitas](../locales/id/make-it-matter/references/accessibility.md) |
| Kecepatan web dan aplikasi, alat profil | [Performa](../locales/id/make-it-matter/references/performance.md) |
| Putaran kerja, panduan pemain, rasa, animasi, pertarungan, level, cerita, HUD, suara | [Game](../locales/id/make-it-matter/references/games.md) |
| Cahaya, bake, material, benda, 2D, dunia, tingkat grafis, kesalahan visual | [Grafis game](../locales/id/make-it-matter/references/games-graphics.md) |
| Nilai awal menurut keluhan | [Resep game](../locales/id/make-it-matter/references/games-recipes.md) |
| Waktu frame, memori, upscaling, Unity, Godot, Unreal | [Optimasi game](../locales/id/make-it-matter/references/games-optimization.md) |

## Yang ditinggalkan

Alasan utamanya ada di [SUMBER.md](../locales/id/make-it-matter/SUMBER.md): program dan unduhan, perintah dan berkas mode, serta aturan yang bertentangan dengan sumber lain. Butir kecil berikut juga tidak ada, karena pengaruhnya sedikit atau cepat usang:

- **Huruf dan warna:** jarak garis bawah, `size-adjust`, memberi rona pada netral.
- **Gerak:** pustaka pegas, filter SVG, morph grafik, API animasi yang bisa disela.
- **Performa web:** HTTP/2 dan sprite, service worker, penganalisis bundel, pemuatan sesuai koneksi.
- **Adaptasi:** TV dan jam, tautan email ke aplikasi, kepala halaman cetak.
- **Orientasi awal:** tingkat dilewati, memastikan latihan berhasil.
- **Tinjauan:** uji lingkaran 24px, terbaru dan favorit, satu tawaran penutup.
- **Stack:** tabel komponen per framework di luar bahan bangunan utama, pembacaan shader jank dan bundel per rute.
- **Game:** daftar upscaler per plugin mesin, nama middleware audio, nama kurva, harmoni warna bernama, detail isi ulang lanjutan.

## Jika mengubah aturan

Perbarui referensi Inggris dan Indonesia bersamaan, lalu halaman ini. `python tools/check.py` membandingkan judul dan baris tabel kedua edisi; alat itu tidak bisa membandingkan makna.
