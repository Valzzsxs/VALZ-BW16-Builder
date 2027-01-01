# VALZ BW16 Builder

Ubah sketch Arduino menjadi firmware `.bin` untuk **Ai-Thinker BW16 (RTL8720DN)** lewat GitHub Actions. Kamu bisa mengunggah kode langsung dari browser.

## Cara pakai

1. Buka folder [ino/](ino/), pilih **Add file → Upload files**, lalu unggah file seperti `Jam.ino`.
2. Pilih **Commit changes**. Upload dan commit hanya menyimpan kode. Build dimulai saat kamu menjalankannya secara manual.
3. Buka [Actions → Build BW16](https://github.com/Valzzsxs/VALZ-BW16-Builder/actions/workflows/build-bw16.yml), lalu klik **Run workflow**. Pilih branch tempat kamu mengunggah kode, biasanya `main`.
4. Isi nama sketch dengan `Jam` atau `Jam.ino` untuk satu proyek. Kosongkan untuk semua proyek. Klik tombol hijau **Run workflow**.
5. Buka proses yang baru kamu jalankan. Setelah centang hijau muncul, klik **Unduh BW16-BIN.zip** di ringkasan atau **BW16-BIN** di bagian **Artifacts**.
6. Ekstrak ZIP. Untuk `Jam.ino`, gunakan `Jam.bin`. File `SHA256SUMS.txt` berisi checksum setiap BIN. Hasil build disimpan selama 30 hari.

## Susunan file

| Yang kamu unggah | Hasil |
| --- | --- |
| `ino/Jam.ino` | `Jam.bin` |
| `ino/Jam.ino`, `ino/Layar.h`, `ino/Layar.cpp` | `Jam.bin` |
| `ino/Jam.ino` dan `ino/Timer.ino` | `Jam.bin` dan `Timer.bin` |
| `ino/Layar/Layar.ino`, `ino/Layar/Config.h`, `ino/Layar/Menu.cpp` | `Layar.bin` |

Kamu bisa menaruh `Jam.ino`, `Layar.h`, dan `Layar.cpp` langsung di `ino/`. Gunakan `#include "Layar.h"` di `Jam.ino` dan `Layar.cpp`. Arduino akan mengompilasi `Layar.cpp` bersama sketch.

Setiap `.ino` langsung di `ino/` menghasilkan BIN sendiri. Semua sketch di tingkat ini memakai file pendamping yang sama. Untuk memisahkan file antarproyek atau menggabungkan beberapa tab `.ino`, pakai subfolder dengan nama yang sama seperti sketch utama. Gunakan nama unik tanpa spasi, misalnya `Jam_Digital`.

Selama `ino/` belum berisi sketch, workflow menguji [HelloBW16](examples/HelloBW16/HelloBW16.ino). Contoh ini mengirim `Halo dari BW16!` melalui Serial pada 115200 baud setiap detik. Setelah kamu mengunggah sketch, contoh ini tidak ikut dibangun.

## Library tambahan

- **Arduino Library Manager** — tulis satu nama per baris di [libraries.txt](libraries.txt), misalnya `Adafruit GFX Library`. Tambahkan `@versi` jika perlu.
- **Library lokal** — ekstrak setiap library ke subfolder [libraries/](libraries/), misalnya `libraries/MySensor/src/MySensor.h`.

Jika muncul `No such file or directory`, cek nama header, huruf besar dan kecil, serta ketersediaan library untuk AmebaD. Jika satu proyek bermasalah, gunakan **Run workflow** untuk memilih proyek lain.

## Detail build

Workflow memakai Arduino CLI 1.3.1, [Realtek AmebaD](https://github.com/Ameba-AIoT/ameba-arduino-d) 3.1.9, dan target `realtek:AmebaD:Ai-Thinker_BW16`. Skrip menyalin `km0_km4_image2.bin` dari hasil kompilasi dengan nama sketch. Isinya adalah firmware aplikasi Image2 tanpa bootloader. Gunakan mode Image2 saat memilih alat flash yang mendukung BW16.

Untuk menjalankan build lokal di Linux x86-64 dengan versi Arduino CLI, core dan library yang sama, gunakan `python3 scripts/build.py`. Hasil masuk ke `dist/`. Untuk menyimpan build berikutnya di folder kosong, gunakan `python3 scripts/build.py Jam --output build/jam`.
