# Upload sketch di sini

1. Pilih **Add file → Upload files**, unggah misalnya `Jam.ino`, lalu **Commit changes**. Upload tidak memulai build.
2. Saat siap, buka [Actions → Build BW16](https://github.com/Valzzsxs/VALZ-BW16-Builder/actions/workflows/build-bw16.yml) dan klik **Run workflow**.
3. Isi `Jam` untuk satu sketch atau kosongkan untuk semua. Klik tombol hijau **Run workflow**.
4. Setelah build berhasil, unduh **BW16-BIN** di bagian **Artifacts** dan ekstrak ZIP untuk mengambil `Jam.bin`.

Jika ada beberapa tab Arduino, file `.h` atau `.cpp`, simpan semuanya di satu subfolder.
Contoh struktur proyek jam dengan tiga file dalam folder `Jam/` berikut.

- `Jam/Jam.ino`
- `Jam/Tampilan.ino`
- `Jam/Config.h`
