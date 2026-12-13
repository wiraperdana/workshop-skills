---
name: buat-slide
description: Buat satu slide workshop baru atau rapikan slide lama dengan mempertahankan objek aslinya. Hasilkan PNG, SVG, PDF, atau PPTX dalam mode Normal atau Detail, lengkap dengan naskah bicara.
---

# /buat-slide

Buat tepat satu slide yang menjelaskan lewat gambar. Baca [bahasa dan pengajaran](../../references/language-and-teaching.md), [mode slide](../../references/mode-slide.md), [pola visual](../../references/pola-visual.md), [produksi visual](../../references/visual-production.md), dan [sumber dan sitasi](../../references/sources-and-citations.md). Bila pengguna meminta gaya deck acuan, baca juga [analisis deck acuan](../../references/FGD_Child_Safety-analysis.md) dan [resep slide acuan](../../references/slide-recipes.md).

## Mode

Pakai mode **Normal** kecuali pengguna menulis `mode: detail`. Normal berarti paling banyak 45 kata di layar. Detail berarti slide padat yang bisa dibaca tanpa pembicara.

Untuk adaptasi dengan permintaan isi sumber tetap utuh, ikuti ketentuan adaptasi pada [mode slide](../../references/mode-slide.md). Nyatakan slide yang perlu memakai Detail.

## Bila pengguna meminta adaptasi slide lama

Baca [panduan adaptasi slide lama](../../references/adaptasi-slide-lama.md). Salin slide asli secara utuh sebelum merapikan layout. Pertahankan ilustrasi, gambar, diagram, konektor, teks, dan catatan sumber. Kerjakan objek yang sudah ada pada salinan tersebut. Ekstraksi teks dipakai untuk pemeriksaan, bukan untuk mengetik ulang atau membangun ulang slide. Pada jalur ini, pembuatan visual baru hanya berlaku untuk tambahan yang diminta pengguna.

## Langkah

1. Ambil pesan utama, audiens, sumber, rasio, mode, gaya, format, dan `contoh-suara` yang sudah disebut pengguna. Suara mengikuti [contoh suara](../../references/contoh-suara.md). Bila `contoh-suara` diberikan, olah dulu dengan prosedur di berkas itu, lalu pakai sebagai acuan suara utama.
2. Untuk slide baru, pilih pola dari katalog menurut hubungan yang diajarkan. Bila dua pola sama-sama masuk akal dan hasilnya akan berbeda secara material, tawarkan pilihan sebagai satu keputusan ber-ID sesuai aturan workspace, dengan rekomendasi. Bila pengguna sudah memilih, langsung kerjakan. Untuk adaptasi, pertahankan hubungan visual pada slide sumber.
3. Untuk visual baru, buat badan infografis dengan GPT Image memakai templat prompt di katalog, tanpa teks di dalam gambar. Untuk angka dan diagram presisi, bentuk native boleh menjadi visual utama. Di Claude Code, periksa dulu apakah GPT Image terhubung. Bila belum, pakai diagram native atau gambar dengan izin pakai yang jelas. Pada slide adaptasi, gunakan ilustrasi dan diagram asli yang sudah tersalin.
4. Tambahkan judul, label, angka, dan sitasi sebagai teks native, dekat objek yang dinamainya. Judul dan label bisa dipahami sebelum istilah teknisnya dijelaskan. Bila istilah baku perlu muncul, beri padanan singkat di slide yang sama.
5. Tulis naskah bicara dengan empat bagian: pembuka, inti, satu pertanyaan ke audiens, dan transisi. Untuk PPTX, letakkan di slide notes. Untuk PNG, SVG, atau PDF, tampilkan di respons dan simpan sebagai berkas `.md` pendamping bila pengguna meminta berkas.
6. Untuk PPTX, jalankan `python3 -I scripts/audit_deck.py <slide.pptx> --mode <normal|detail>` dari folder skill ini. Lalu render pada ukuran presentasi dan periksa keterbacaan, ejaan, klise visual, serta uji lima detik dan uji baca keras. Untuk adaptasi, bandingkan dengan render sumber dan periksa keutuhan objek menurut panduan adaptasi. Laporkan tanda otomatis yang memerlukan penilaian manual.

## Format

PNG memerlukan teks yang sudah tepat pada hasil akhir. PPTX dan PDF memakai teks native bila memungkinkan. Untuk slide baru, PPTX dirakit dari `templates/workshop-template.pptx` di folder skill ini, kecuali pengguna memberi template sendiri. Pilih layout menurut tabel di [produksi visual](../../references/visual-production.md). Untuk adaptasi, mulai dari salinan slide sumber dan terapkan template pada salinan itu. SVG dari gambar GPT Image tetap berisi raster di dalam wadah SVG, dan hal itu disebutkan dengan jelas.

Kredit visual dan label contoh hipotetis ditulis terpisah dari sitasi isi. Tampilkan pratinjau di respons bila tersedia. Simpan berkas final di `_output/` scope terdekat bila pengguna meminta atau menyetujui keluaran berkas.
