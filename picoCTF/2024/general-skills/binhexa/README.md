# picoCTF 2024

## Challenge

binhexa

## Kategori

General Skills

## Tingkat Kesulitan

Easy

## Deskripsi

> How well can you perfom basic binary operations?
>
> Start searching for the flag here `nc xebec.cylabacademy.net 37926`.

- **Author:** Nana Ama Atombo-Sackey
- **Event:** picoCTF 2024
- **Poin:** 100
- **Challenge ID (Cylab Academy):** 404

## Analisis

Service `nc` memberikan dua bilangan biner 8-bit, lalu menanyakan 6 operasi unik secara berurutan (AND, OR, XOR, penjumlahan, perkalian, pergeseran kiri/kanan). Setiap jawaban diminta dalam bentuk biner. Setelah 6 jawaban benar, service meminta hasil operasi terakhir dalam bentuk heksadesimal, lalu mencetak flag.

Karena urutan dan jenis operasi bisa berbeda tiap koneksi, solver perlu membaca pertanyaan dan menghitung jawabannya secara otomatis.

## Langkah Penyelesaian

1. Jalankan instance challenge di CyLab Academy untuk mendapatkan host dan port `nc`.

2. Koneksi ke service dan lihat format pertanyaannya.

   ```text
   Welcome to the Binary Challenge!"
   Your task is to perform the unique operations in the given order and find the final result in hexadecimal that yields the flag.

   Binary Number 1: 11001000
   Binary Number 2: 11100111

   Question 1/6:
   Operation 1: '<<'
   Perform a left shift of Binary Number 1 by 1 bits.
   Enter the binary result:
   ```

3. Gunakan `solver.py` untuk membaca setiap operasi, menghitung hasil dalam biner, lalu mengirim hasil operasi terakhir dalam heksadesimal.

   ```bash
   python3 solver.py xebec.cylabacademy.net 37926
   ```

   Contoh alur jawaban pada sesi tersebut:

   | No | Operasi | Perhitungan | Jawaban |
   | --- | --- | --- | --- |
   | 1 | `<<` Binary Number 1 | `200 << 1 = 400` | `110010000` |
   | 2 | `&` | `200 & 231 = 192` | `11000000` |
   | 3 | `\|` | `200 \| 231 = 239` | `11101111` |
   | 4 | `*` | `200 * 231 = 46200` | `1011010001111000` |
   | 5 | `>>` Binary Number 2 | `231 >> 1 = 115` | `1110011` |
   | 6 | `+` | `200 + 231 = 431` | `110101111` |

   Hasil operasi terakhir dalam heksadesimal: `431 = 0x1AF`.

4. Setelah semua jawaban benar, service mengembalikan flag.

   ```text
   Correct answer!
   The flag is: academy{b1tw^3se_0p3eR@tI0n_su33essFuL_da08c409}
   ```

## Flag

```text
academy{b1tw^3se_0p3eR@tI0n_su33essFuL_da08c409}
```

## Kesimpulan

Operasi bitwise dan aritmetika biner dapat diotomasi dengan parsing prompt service interaktif. Solver harus membaca jenis operasi dan operand dari setiap pertanyaan karena urutannya bervariasi, lalu mengonversi hasil akhir ke basis yang diminta (biner/heksadesimal).
