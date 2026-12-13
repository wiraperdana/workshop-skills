# Dua mode slide: Normal dan Detail

Setiap deck dan setiap slide dibuat dalam satu dari dua mode. **Normal adalah default.** Mode Detail dipakai hanya bila pengguna memintanya, misalnya dengan menulis `mode: detail`. (Keputusan Wira, K-261024-01, 24 Oktober 2026.)

Bedanya terletak pada siapa yang membawa penjelasan. Pada mode Normal, pembicara yang menjelaskan, dan slide menjadi panggungnya. Pada mode Detail, slide harus bisa dipahami tanpa pembicara, karena ia akan dibaca sendiri.

Analoginya seperti papan petunjuk jalan dan peta lipat. Papan petunjuk dibaca sekilas sambil bergerak, jadi isinya sedikit dan besar. Peta lipat dibaca sambil duduk, jadi ia boleh padat asalkan tertata. Slide Normal adalah papan petunjuk. Slide Detail adalah peta lipat.

| Aspek | Normal (panggung) | Detail (dokumen) |
|---|---|---|
| Dipakai untuk | Diproyeksikan saat sesi berlangsung | Dibaca sendiri, dibagikan, atau dikirim sesudah sesi |
| Teks layar | Paling banyak 45 kata di luar judul dan sumber | Padat boleh, sekitar 220 kata sebagai batas atas |
| Pembawa penjelasan | Naskah bicara di catatan pembicara | Slide itu sendiri |
| Visual | Satu hubungan besar yang terlihat dari jauh | Infografis berlapis: contoh, angka, langkah, dan kesimpulan dalam satu bidang |
| Bar kesimpulan bawah | Opsional, satu kalimat pendek | Dianjurkan |
| Patokan waktu | Sekitar 1,5 sampai 3 menit per slide | Sekitar 3 sampai 4 menit per slide bila dipresentasikan |
| Contoh | Satu skenario besar dengan tiga label | `The Accuracy Paradox` dan `From Alert to Action` di deck acuan |

Patokan waktu Detail diturunkan dari deck acuan, yaitu 28 slide untuk sesi 105 menit. Patokan Normal adalah titik awal kerja. Sesuaikan setelah durasi praktik ditetapkan.

## Aturan yang berlaku di kedua mode

- Sekitar 90% slide selain daftar referensi adalah infografis penjelas menurut [produksi visual](visual-production.md).
- Setiap slide isi punya naskah bicara di catatan pembicara. Pada mode Detail naskahnya boleh lebih pendek, karena slide sudah menjelaskan sendiri.
- Sitasi tampil sebagai teks native yang terbaca.
- Gerbang `scripts/audit_deck.py` dijalankan dengan mode yang sama dengan deck.

## Menjalankan gerbang

```bash
python3 -I scripts/audit_deck.py <deck.pptx> --mode normal
python3 -I scripts/audit_deck.py <deck.pptx> --mode detail
```

Skrip menandai tujuh hal. Kode-kode di bawah adalah label deskriptif milik workshop-skills (K-261024-03), dan tempat rujukannya di sini.

| Kode | Arti | Menggagalkan gerbang? |
|---|---|---|
| `KISI_KARTU` | Tiga kotak teks atau lebih yang seukuran, tanpa panah dan tanpa ilustrasi yang cukup | Ya, bila melebihi 10% slide isi |
| `DIAGRAM?` | Kotak seukuran yang disertai sedikitnya dua panah atau satu grafik | Tidak, periksa di render |
| `KARTU_BERGAMBAR?` | Kotak seukuran dengan ilustrasi berjumlah sedikitnya 12% luas slide. Ikon di bawah 2% tidak dihitung | Tidak, periksa di render |
| `TEKS_n>batas` | Teks layar sebanyak n kata, melebihi batas mode | Ya |
| `TANPA_NASKAH` | Slide notes kosong atau hanya berisi daftar sumber | Ya |
| `GAMBAR_ULANG` | Gambar besar yang sama dipakai di beberapa slide | Tidak, periksa manual |
| `TANPA_VISUAL?` | Slide tanpa gambar dan tanpa kisi kartu, mungkin hanya teks | Tidak, periksa manual |

Dua tanda `DIAGRAM?` dan `KARTU_BERGAMBAR?` ditambahkan pada 13 Desember 2026. Sebelumnya semua kotak seukuran dihitung sebagai kisi kartu, sehingga diagram alur ikut menggagalkan gerbang dan hasilnya cenderung diabaikan. Bila `KISI_KARTU` masih melebihi 10%, baca daftarnya. Tabel, tanya jawab, dan rangkuman wajar tampil sebagai daftar. Sisanya digambar ulang sebagai infografis.

Skrip hanya membaca teks native. Teks yang sudah menjadi piksel di dalam gambar tidak terhitung. Karena itu slide bergambar penuh pada mode Normal tetap diperiksa jumlah katanya lewat pembacaan visual. Tanda dari skrip adalah petunjuk. Putusan akhir apakah visual benar-benar menjelaskan tetap dibuat dari render setiap slide.

## Bila mode dicampur

Satu deck boleh memakai mode Normal untuk sesi dan menyertakan beberapa slide Detail sebagai lampiran rujukan di akhir. Tandai slide lampiran itu di judulnya, lalu audit kedua bagian dengan mode masing-masing.

## Bila isi slide lama harus dipertahankan

Permintaan eksplisit untuk mempertahankan isi sumber utuh dapat memerlukan mode Detail pada slide yang padat, misalnya prompt lengkap. Nyatakan slide yang memakai Detail dan alasannya. Bila pengguna menentukan posisi slide tersebut dalam alur, pertahankan posisinya. Audit bagian Normal dan Detail dengan mode masing-masing. Pilihan ini mengikuti permintaan keutuhan isi, bukan alasan untuk menaikkan batas kata pada semua slide.

Ikuti [panduan adaptasi slide lama](adaptasi-slide-lama.md) untuk penyalinan dan pemeriksaan visual. Tanda `KISI_KARTU` pada diagram asli yang memiliki kotak terhubung perlu penilaian manual. Keutuhan ilustrasi serta hubungan dalam diagram tetap dijaga. Catat pengecualian dan hasil skrip sebenarnya. Target proporsi infografis tidak membenarkan penggantian ilustrasi atau penghapusan isi sumber yang diminta pengguna untuk dipertahankan.
