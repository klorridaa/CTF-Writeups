# picoMini by CMU-Africa

## Challenge

Corrupted file

## Kategori

Forensics

## Tingkat Kesulitan

Easy

## Deskripsi

> This file seems broken... or is it? Maybe a couple of bytes could make all the difference. Can you figure out how to bring it back to life?
>
> Download the file here: [file](https://challenge-files.cylabacademy.net/library/36c94c30c43e4c401fb4e8503a6606cdd8b72a2d3d986547c104d27c019010a0/file)

- **Event:** picoMini by CMU-Africa
- **Poin:** 100
- **Challenge ID (Cylab Academy):** 519

## Analisis

File yang diberikan terdeteksi sebagai `data` (bukan JPEG valid). Pemeriksaan header dengan `xxd` menunjukkan byte awal `5c 78 ff e0 ... 4a 46 49 46` (`JFIF`) yang menandakan ini sebenarnya file JPEG, tetapi 2 byte magic header rusak.

Header JPEG yang benar adalah `ff d8 ff e0`. Jadi cukup memperbaiki 2 byte pertama.

## Langkah Penyelesaian

1. Unduh file dan periksa header.

   ```bash
   curl -sSL -o file 'https://challenge-files.cylabacademy.net/library/36c94c30c43e4c401fb4e8503a6606cdd8b72a2d3d986547c104d27c019010a0/file'
   file file
   xxd file | head -2
   ```

   Output:

   ```text
   file: data
   00000000: 5c78 ffe0 0010 4a46 4946 0001 0100 0001  \x....JFIF......
   00000010: 0001 0000 ffdb 0043 0008 0606 0706 0508  .......C........
   ```

2. Perbaiki magic header JPEG (`5c 78` -> `ff d8`).

   ```bash
   python3 - <<'PY'
   data = bytearray(open('file','rb').read())
   data[0] = 0xFF
   data[1] = 0xD8
   open('fixed.jpg','wb').write(data)
   print('fixed')
   PY
   file fixed.jpg
   ```

   Output:

   ```text
   fixed.jpg: JPEG image data, JFIF standard 1.01, aspect ratio, density 1x1, segment length 16, baseline, precision 8, 800x500, components 3
   ```

3. Buka/lihat gambar hasil perbaikan. Gambar menampilkan flag. OCR membantu membaca teks flag dari gambar:

   ```bash
   tesseract fixed.jpg stdout
   ```

   Output (hasil OCR, cukup untuk membaca flag):

   ```text
   academy{r3st0r1ng_th3_by73s_a6f66bd7}
   ```

## Flag

```text
academy{r3st0r1ng_th3_by73s_a6f66bd7}
```

## Kesimpulan

Kerusakan file seringkali hanya pada magic header. Dengan mengenali signature format file (mis. JPEG `FF D8 FF E0` + `JFIF`), kita bisa memperbaiki byte yang rusak dan memulihkan isi file.
