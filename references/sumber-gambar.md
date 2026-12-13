# Membuat materi dari sumber berupa gambar

Pakai panduan ini saat sumbernya tidak punya lapisan teks: PDF hasil pindai, catatan tulisan tangan, foto papan tulis, atau tangkapan layar. Ciri cepatnya, `pdftotext` mengembalikan nol kata. Untuk PPTX lama yang objeknya masih bisa disalin, pakai [panduan adaptasi](adaptasi-slide-lama.md).

Risiko utamanya adalah **isi yang hilang tanpa disadari**. Teks dari gambar tidak bisa dicari atau dihitung otomatis, jadi bagian yang terlewat tidak menimbulkan error apa pun. Karena itu daftar isi sumber ditulis sebelum slide pertama dibuat.

## 1. Baca setiap halaman sampai tepi

1. Ambil gambar asli di dalam PDF (`pdfimages -list`, lalu `pdfimages -all`). Render halaman bila sumbernya vektor.
2. Baca halaman satu per satu pada ukuran yang membuat huruf terkecil terbaca. Lembar kontak hanya untuk orientasi.
3. Perbesar tepi atas dan bawah. Periksa apakah gambar di sumber memang terpotong. Catat baris yang terbaca separuh dan baris yang hilang.

## 2. Tulis inventaris sebelum storyboard

Satu baris untuk setiap bagian bernama di sumber:

| Hlm. | Bagian di sumber | Jenis | Jumlah butir | Terbaca | Slide | Catatan |
|---|---|---|---|---|---|---|
| 4 | How an AI Agent Works | pembuka bab | 1 definisi, 1 catatan tempel | penuh | | |
| 4 | Key Takeaways | daftar | 6 | 5 penuh, 1 hilang | | terpotong di tepi bawah |

Bagian yang paling sering terlewat:

- judul bab dan paragraf pembukanya, termasuk yang isinya hanya teks
- catatan tempel, kotak kecil di pinggir, dan keterangan di sekitar diagram
- diagram kedua di dalam bagian yang sama
- daftar takeaway di bagian bawah halaman

Kolom **Slide** diisi saat produksi, dan kolom **Catatan** memuat setiap penyesuaian. Simpan inventaris ini di samping deck sebagai `cek-kelengkapan_<nama>.md`, lalu cocokkan ulang butir demi butir sebelum menyerahkan.

## 3. Sepakati ukuran satu slide dengan contoh

Kalimat seperti "setiap poin jadi satu slide" punya beberapa arti, dan jumlah slidenya bisa berbeda berkali lipat. Ambil **satu halaman** sumber, pecah menurut tafsiran yang paling mungkin, lalu tunjukkan hasilnya:

> Halaman 4 punya enam bagian bernama. Dengan ukuran ini, halaman itu jadi enam slide dan seluruh PDF sekitar 85 slide. Apakah pecahannya sudah sesuai?

Hitung total dari inventaris, jadi perkiraannya berasal dari jumlah bagian yang nyata.

## 4. Tangani teks yang hilang

- Baris yang terbaca separuh boleh dipakai bila kata kuncinya jelas. Tandai di kolom Catatan.
- Baris yang hilang dicatat sebagai hilang. Tanyakan apakah pengguna punya versi yang utuh.
- Isi pengganti, misalnya takeaway yang dirangkum dari isi bab atau kode yang dilengkapi, ditandai sebagai tambahan di notes dan di inventaris.

## 5. Periksa kebenaran isi sumber

Catatan yang rapi tetap bisa keliru. Cocokkan definisi, angka, arah panah, dan kode dengan dokumentasi resmi atau literatur. Perhatian khusus untuk:

- **Kode:** jalankan sedikitnya dengan layanan tiruan. Ganti pola yang tidak aman, misalnya `eval` pada teks dari luar atau kunci API yang ditulis di dalam kode.
- **Diagram alur:** telusuri siapa yang melakukan setiap langkah, dan ke mana panah kembali.
- **Klaim mutlak:** ubah "menjamin" atau "selalu" sesuai kekuatan buktinya.

Setiap koreksi dicatat di notes dengan tanda `[Catatan pembicara, tidak dibacakan]`, supaya pembicara tahu dan naskah tetap lancar. Sebutkan koreksi yang penting di laporan akhir.

## 6. Gambar ulang, jangan salin

Ilustrasi dari kreator lain digambar ulang dengan gaya sendiri. Catat pembuat, nama berkas, dan nomor halaman di notes. Contoh lokal boleh disesuaikan dengan audiens, dan perubahannya dicatat di inventaris.
