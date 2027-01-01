# Upload sketch di sini

1. Pilih **Add file → Upload files**. Kamu bisa mengunggah `Jam.ino`, `Layar.h`, dan `Layar.cpp` sekaligus langsung ke folder ini. Pilih **Commit changes**. Upload tidak memulai build.
2. Saat siap, buka [Actions → Build BW16](https://github.com/Valzzsxs/VALZ-BW16-Builder/actions/workflows/build-bw16.yml) dan klik **Run workflow**.
3. Isi `Jam` untuk satu sketch atau kosongkan untuk semua. Klik tombol hijau **Run workflow**.
4. Setelah build berhasil, unduh **BW16-BIN** di bagian **Artifacts** dan ekstrak ZIP untuk mengambil `Jam.bin`.

Tulis `#include "Layar.h"` di `Jam.ino` dan `Layar.cpp`. Arduino mengompilasi file `.cpp` secara otomatis saat kamu menjalankan build.

Kalau ada beberapa `.ino` langsung di sini, masing-masing menghasilkan BIN terpisah dan memakai file `.cpp` serta `.h` yang sama. Untuk memisahkan file per proyek atau menggabungkan beberapa tab Arduino, simpan semuanya di satu subfolder seperti contoh berikut.

- `Jam/Jam.ino`
- `Jam/Tampilan.ino`
- `Jam/Config.h`
