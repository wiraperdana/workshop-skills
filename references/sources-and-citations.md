# Sumber dan sitasi untuk materi workshop

Gunakan panduan ini saat membuat outline berisi klaim, slide, atau workbook. Baca bahan yang benar-benar diberikan. Untuk setiap klaim penting, simpan sumber, lokasi tepat, dan status verifikasinya sebelum menulis konten.

## Pemetaan bukti

1. Catat sumber berupa file, URL, teks, gambar, atau transkrip. Simpan judul, pembuat, tanggal, jenis, dan path atau URL. Untuk file lokal, catat nomor halaman atau slide. Untuk transkrip, catat rentang waktu. Untuk gambar, catat pembuat dan izin pakai bila diketahui.
2. Petakan satu klaim ke bagian sumber yang benar-benar mendukungnya. Pisahkan fakta proyek, temuan riset, contoh hipotetis, rekomendasi, dan usulan desain. Gunakan istilah kanonik dari sumber.
3. Verifikasi artikel ilmiah dengan membuka DOI sampai tujuan akhirnya dan memeriksa judul, penulis, tahun, venue, serta dukungan terhadap klaim. Terapkan aturan mutu venue WiraOS. Jangan menambah paper dari hasil pencarian judul saja.
4. Untuk buku, dokumen organisasi, regulasi, artikel web, dan bahan pengguna yang tidak memiliki DOI, periksa identitas sumber asli dan bagian yang dikutip. Catat tanggal akses untuk web. Sumber lokal yang dibaca boleh dikutip sebagai dokumen yang diberikan, dengan halaman yang tepat. Jangan menggambarkannya sebagai verifikasi independen bila itu belum dilakukan.
5. Jika sumber tidak dapat diperiksa, tandai klaim `[UNVERIFIED]` dalam draft kerja dan cari sumber lain. Jangan tampilkan sitasi yang belum diperiksa sebagai referensi final. Bila dua dokumen otoritatif berbeda istilah, angka, atau status, minta keputusan Wira sebelum menulis klaim yang bergantung padanya.
6. Untuk screenshot dashboard, catat tanggal dan jam yang tampak, metrik, unit, cakupan, pembilang, serta penyebut yang diketahui. Sebut sebagai cuplikan historis, bukan keadaan terkini. Jangan menyimpulkan tren, sebab, atau perbedaan tingkat adopsi dari proporsi kelompok tanpa data pembanding yang tepat.

## Pemeriksaan retraksi

DOI yang terbuka belum berarti papernya masih berlaku. Paper yang ditarik tetap punya DOI aktif. Periksa setiap referensi ilmiah sebelum deck diserahkan:

- **DOI Crossref:** buka `https://api.crossref.org/works/<DOI>` dan baca `updated-by`, `relation`, serta judulnya.
- **DOI arXiv:** periksa halaman abstraknya untuk keterangan `withdrawn`.
- **Pembanding:** `is_retracted` di `https://api.openalex.org/works/doi:<DOI>`.

Paper yang ditarik tidak dipakai sebagai pendukung klaim. Untuk paper yang dikoreksi, baca isi koreksinya dan cocokkan dengan angka yang dikutip. Referensi yang tidak bisa diperiksa dilaporkan sebagai belum diperiksa.

## Cara menampilkan sumber

- Pada slide, tampilkan rujukan singkat di area bawah yang terbaca, misalnya `Sumber: Nama, tahun, hlm. 5` atau `Sumber: Organisasi, tahun, bagian 2`. Satu slide dapat memuat beberapa rujukan singkat jika klaimnya berasal dari sumber berbeda.
- Simpan referensi lengkap beserta URL atau DOI terverifikasi pada catatan pembicara atau slide daftar referensi. Kaitkan tiap rujukan singkat dengan entri lengkapnya.
- Untuk slide yang diambil dari presentasi lama, ikuti format atribusi pengguna. Jika formatnya author, tahun, dan event, tulis `Sumber: Nama Penulis (tahun) Nama Event`, tanpa kurung siku di sekitar nama event. Periksa nama event dan tahunnya dari sumber yang tersedia. Simpan file, versi, dan nomor slide asal di notes atau catatan pemetaan.
- Atribusi presentasi lama menjelaskan asal materi. Pertahankan pula sitasi ilmiah yang mendukung klaimnya. Nama event tidak menggantikan verifikasi sumber ilmiah, dan judul file tidak otomatis menjadi nama event.
- Untuk slide bergambar penuh, tambahkan rujukan sebagai kotak teks PowerPoint native di atas latar yang cukup kontras. Jangan meminta GPT Image menulis DOI, URL, nomor halaman, atau nama sumber. Periksa agar rujukan tidak menutupi isi penting.
- Pisahkan kredit visual dari sitasi isi. Tandai `Ilustrasi dibuat dengan GPT Image` saat gambar generatif dapat disangka foto kejadian atau hasil sistem nyata. Foto lapangan, tangkapan layar, dan logo memakai kredit serta izin yang sesuai.
- Beri label `contoh hipotetis` pada angka, antarmuka, atau skenario yang disusun untuk mengajar. Beri label `rencana` atau `usulan` pada fitur yang belum terbukti diterapkan.

## Pemeriksaan akhir

Tinjau setiap slide atau bagian workbook. Pastikan setiap angka, definisi, klaim sebab akibat, status proyek, dan rekomendasi penting memiliki dukungan yang tepat. Cocokkan kutipan dalam konten dengan daftar referensi. Pastikan rujukan terlihat pada hasil render, bukan hanya tercatat di metadata. Untuk sumber yang berubah, periksa ulang saat materi dipakai kembali.
