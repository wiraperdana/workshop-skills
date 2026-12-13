---
name: buat-materi
description: Buat deck workshop PPTX baru atau adaptasi materi lama dengan menyalin slide utuh sebelum merapikan layoutnya. Gunakan mode Normal atau Detail, dengan sumber dan naskah bicara di slide notes.
---

# /buat-materi

Hasil akhirnya adalah deck PPTX 16:9 yang siap dipresentasikan. Setiap slide isi menjelaskan lewat gambar, dan setiap slide isi punya naskah bicara di slide notes.

Baca referensi ini sebelum mulai:

- [bahasa dan pengajaran](../../references/language-and-teaching.md), untuk suara, naskah bicara, dan tanda tulisan mesin
- [contoh suara](../../references/contoh-suara.md), untuk pola suara pembicara dan cara menerima contoh suara dari pengguna
- [mode slide](../../references/mode-slide.md), untuk Normal dan Detail
- [struktur workshop](../../references/workshop-structure.md), untuk anggaran, running example, dan pola segmen
- [pola visual](../../references/pola-visual.md) dan [produksi visual](../../references/visual-production.md)
- [sumber dan sitasi](../../references/sources-and-citations.md)
- [sumber berupa gambar](../../references/sumber-gambar.md), bila sumbernya PDF pindai, catatan tulisan tangan, atau foto
- [cakupan harness agen](../../references/agent-harness-curriculum.md), bila topiknya agent
- [analisis deck acuan](../../references/FGD_Child_Safety-analysis.md) dan [resep slide acuan](../../references/slide-recipes.md), bila pengguna meminta gaya deck acuan dan kedua berkas itu tersedia lokal

## Mode

Pakai mode **Normal** kecuali pengguna menulis `mode: detail` atau meminta deck untuk dibaca sendiri. Normal berarti paling banyak 45 kata di layar dan penjelasan dibawa naskah bicara. Detail berarti slide padat yang bisa dipahami tanpa pembicara. Sebutkan mode yang dipakai di awal balasan.

Untuk adaptasi dengan permintaan isi sumber tetap utuh, ikuti ketentuan adaptasi pada [mode slide](../../references/mode-slide.md). Nyatakan slide yang perlu memakai Detail.

## Input

Terima judul, arahan bebas, audiens, nama pembicara, durasi atau rundown, tujuan belajar, mode, `contoh-suara`, dan sumber dalam bentuk path, URL, teks, gambar, rekaman, transkrip, PDF, PPTX, atau Markdown. Pakai semua input yang tersedia.

`contoh-suara` bersifat opsional. Isinya contoh tulisan atau ucapan yang suaranya ingin ditiru, misalnya transkrip sesi atau naskah lama pembicara. Olah dengan prosedur di [contoh suara](../../references/contoh-suara.md), tunjukkan pola yang ditemukan, lalu pakai sebagai acuan suara utama untuk judul, label, dan naskah bicara. Bila input ini kosong, pakai pola yang sudah ada di berkas itu. Tanyakan hanya bagian yang menentukan isi atau durasi dan tidak bisa disimpulkan.

Bahan setiap workshop hanya dipakai untuk workshop itu. Nama, angka, kasus, dan gambar dari klien lain tetap di tempatnya.

## Bila pengguna meminta adaptasi materi lama

Baca [panduan adaptasi slide lama](../../references/adaptasi-slide-lama.md). Petakan setiap slide terpilih ke file dan nomor sumber, lalu salin seluruh slide terpilih secara utuh ke deck kerja sebelum mengubah layout. Pertahankan ilustrasi, diagram, gambar, konektor, teks, dan catatan sumber. Sesudah penyalinan selesai, rapikan tiap slide sesuai template pengguna. Ekstraksi teks hanya membantu pemeriksaan isi. Hindari membangun ulang slide dari teks hasil ekstraksi.

Ikuti proporsi slide lama dan sintesis baru yang diminta pengguna. Proporsi tersebut berlaku untuk brief yang sedang dikerjakan. Jika pengguna meminta bahan lengkap untuk dipilih di panggung, sesuaikan jumlah slide dengan kebutuhannya dan gunakan catatan fasilitator untuk panduan pendalaman.

## Langkah kerja

### 1. Baca sumber

Baca sumber lengkap yang relevan. Susun daftar istilah kanonik beserta lokasi buktinya. Pisahkan capaian, rencana, contoh hipotetis, dan rekomendasi.

Periksa lebih dulu apakah sumber punya lapisan teks. Bila tidak, ikuti [sumber berupa gambar](../../references/sumber-gambar.md) dan tulis inventaris semua bagian sebelum storyboard. Inventaris yang sama dipakai untuk sumber apa pun bila pengguna meminta isinya lengkap.

Cocokkan definisi, kode, dan arah alur di sumber dengan rujukan resmi. Catat setiap koreksi.

### 2. Rancang alur dan anggaran

Tetapkan waktu demonstrasi, praktik, pembahasan, dan diskusi lebih dulu. Lalu hitung anggaran slide dan gambar menurut [struktur workshop](../../references/workshop-structure.md). Untuk materi baru, pilih satu running example dan susun setiap segmen dengan pola lima langkah: masalah konkret, contoh kerja, nama konsep, cek pemahaman, praktik. Untuk adaptasi, pertahankan contoh serta alur visual sumber dan gunakan slide penghubung sesuai brief.

Bila arti "satu poin" atau ukuran satu slide bisa ditafsirkan berbeda, pecah satu halaman sumber sebagai contoh dan tanyakan apakah pecahannya sesuai. Hitung jumlah slide dari inventaris.

Bila deck melebihi waktu sesi, atau durasinya belum diketahui dan slidenya lebih dari 40, susun juga jalur inti menurut [struktur workshop](../../references/workshop-structure.md).

### 3. Tulis storyboard

Untuk setiap slide, tulis satu baris berisi: pesan utama, pola visual dari katalog, unsur yang harus terlihat, teks layar, sumber, status fakta atau simulasi, dan inti naskah bicara. Slide latihan memakai pola tugas latihan: satu contoh hasil jadi, langkah bergambar, waktu, dan keluaran. Bila seri mungkin dipadatkan menjadi satu sesi, tandai jalur inti dan slide pendalaman.

### 4. Buat tiga slide pilot, lalu berhenti

Produksi tiga slide isi dari bagian yang berbeda, lengkap dengan gambar, teks native, sitasi, dan naskah bicara. Untuk adaptasi, ambil pilot dari salinan slide asli yang sudah dibuat. Sertakan slide dengan ilustrasi atau diagram untuk memeriksa keutuhannya. Render sumber dan hasilnya, lalu bandingkan. Tunjukkan pratinjau, anggaran slide dan gambar, serta storyboard ringkas kepada pengguna.

**Berhenti di sini dan tunggu persetujuan pengguna.** Produksi penuh baru dimulai setelah pengguna menyetujui arah visual, suara, dan anggarannya. Bila pengguna sudah menyatakan di awal bahwa pilot tidak perlu ditunjukkan, lanjutkan ke langkah 5.

### 5. Produksi penuh

Untuk materi baru dan tambahan yang diminta, buat gambar dengan GPT Image untuk badan infografis slide konseptual, memakai templat prompt di [pola visual](../../references/pola-visual.md). Di Codex, pakai tool gambar bawaan sesuai skill `imagegen`. Di Claude Code, periksa koneksi GPT Image lebih dulu. API berbayar atau model gambar lain dipakai hanya dengan izin pengguna. Untuk deck dengan banyak adegan, minta beberapa adegan dalam satu lembar lalu potong, mengikuti bagian lembar ilustrasi di skill `claude-imagegen`. Cara ini menjaga gaya tetap seragam dan menghemat kuota. Bila GPT Image tidak tersedia, buat infografis native yang setara fungsinya dan laporkan perbedaannya. Untuk slide adaptasi, rapikan objek yang sudah tersalin dan pertahankan visual asli.

Untuk deck baru, rakit PPTX 16:9 dari `templates/workshop-template.pptx` di folder skill ini, kecuali pengguna memberi template sendiri. Untuk adaptasi, terapkan template pada salinan slide sumber yang sudah lengkap. Pilih layout menurut pola visual, mengikuti tabel di [produksi visual](../../references/visual-production.md). Label, angka, rumus, panah berlabel, dan sitasi ditulis sebagai teks native di atas gambar, dekat objek yang dinamainya. Variasikan pola visual pada slide baru tanpa mengganti diagram sumber yang perlu dipertahankan.

### 6. Tulis naskah bicara di slide notes

Setiap slide isi punya naskah bicara di slide notes PPTX, pada kedua mode. Pertahankan notes sumber yang masih relevan saat mengadaptasi slide lama. Tambahan naskah mengikuti isi asli dan suara pembicara. Naskah ditulis dalam bahasa lisan dengan empat bagian: pembuka, inti termasuk analogi bila perlu, satu pertanyaan ke audiens, dan transisi ke slide berikutnya. Di bawah naskah, tulis `Sumber:` diikuti rujukan lengkap, URL atau DOI, dan tanggal akses. Untuk slide lama, simpan juga file dan nomor slide asal.

Naskah ini yang membawa suara pembicara. Ikuti bagian suara dan tanda tulisan mesin di [panduan bahasa](../../references/language-and-teaching.md). Pada mode Normal, semua penjelasan yang dipangkas dari layar pindah ke sini.

### 7. Pasang sitasi

Verifikasi referensi ilmiah dengan skill `ref-verify` bila terpasang, termasuk status retraksinya. Bila tidak terpasang, jalankan pemeriksaan di [sumber dan sitasi](../../references/sources-and-citations.md). Laporkan referensi yang belum bisa diperiksa.

Tampilkan rujukan singkat yang terbaca pada setiap slide dengan klaim bersumber. Rincian bibliografi masuk slide notes atau slide referensi. Kredit visual dipisah dari sitasi isi. Tandai ilustrasi AI dan contoh hipotetis bila bisa disangka bukti nyata. Sumber `[UNVERIFIED]` tetap di draft kerja dan tidak tampil sebagai sitasi final.

### 8. Audit, lalu serahkan

1. Jalankan gerbang `python3 -I scripts/audit_deck.py <deck.pptx> --mode <normal|detail>` dari folder skill ini. Perbaiki pelanggaran yang benar. Untuk adaptasi, tangani tanda pada diagram asli menurut [panduan adaptasi](../../references/adaptasi-slide-lama.md). Nyatakan bila skrip masih gagal meskipun pemeriksaan manual mendukung pengecualian; jangan menyebutnya lolos otomatis.
2. Render **setiap slide** di PowerPoint atau renderer PPTX yang setia. Bila keduanya tidak ada dan DeckCraft terpasang, jalankan `python3 -I scripts/render_deck.py <deck.pptx> <folder> --lembar 8`. Buka hasilnya dan pastikan isinya slide yang dimaksud. Klasifikasikan setiap slide sebagai infografis penjelas atau pengecualian, lalu hitung rasionya terhadap target 90%.
3. Baca ulang teks di dalam gambar dengan pembacaan visual, dan OCR bila tersedia.
4. Jalankan uji lima detik, uji baca keras, dan uji tanda tulisan mesin dari [panduan bahasa](../../references/language-and-teaching.md) pada judul, label, dan naskah.
5. Periksa daftar klise dan audit prinsip multimedia di [pola visual](../../references/pola-visual.md).
6. Untuk adaptasi, cocokkan setiap hasil dengan slide asal. Periksa teks, ilustrasi, gambar, diagram, konektor, label, urutan, dan notes. Pemindahan satu kelompok diagram harus menjaga hubungan antarbagiannya.
7. Untuk sumber yang punya inventaris, cocokkan setiap butir dengan slidenya. Isi kolom Slide dan Catatan sampai tidak ada baris kosong.

Bila renderer PPTX tidak tersedia, katakan dengan jelas, dan tahan sebutan "siap presentasi" sampai ada pemeriksaan visual yang setara.

## Keluaran

Simpan PPTX final di `_output/` scope kerja terdekat. Simpan juga sumber, gambar terpilih, dan prompt gambar agar deck bisa direvisi. Simpan inventaris sebagai `cek-kelengkapan_<nama>.md` bila dibuat. Deck acuan tetap utuh. Bila pengguna meminta PDF pendamping, ekspor dari deck final lalu periksa jumlah dan tampilan halamannya.

Bila pengguna memberi `contoh-suara`, tanyakan di akhir apakah polanya perlu disimpan untuk run berikutnya, sesuai prosedur di [contoh suara](../../references/contoh-suara.md).

Laporkan di akhir: mode, jumlah slide, rasio infografis, hasil gerbang audit, koreksi penting terhadap sumber, teks sumber yang hilang, slide yang masih menjadi pengecualian beserta alasannya, dan keterbatasan produksi.
