# picoMini by CMU-Africa

## Challenge

Flag in Flame

## Kategori

Forensics

## Tingkat Kesulitan

Easy

## Deskripsi

> The SOC team discovered a suspiciously large log file after a recent breach. When they opened it, they found an enormous block of encoded text instead of typical logs. Could there be something hidden within? Your mission is to inspect the resulting file and reveal the real purpose of it. The team is relying on your skills to uncover any concealed information within this unusual log.
>
> Download the encoded data here: Logs Data. Be prepared to get your hands dirty and uncover the hidden secrets within this captured data.

- **Event:** picoMini by CMU-Africa
- **Poin:** 100
- **Challenge ID (Cylab Academy):** 523

## Analisis

File `logs.txt` berisi satu blok teks Base64 yang sangat panjang. Setelah didekode, hasilnya bukan log teks biasa melainkan file PNG (`logs.png`, 896x1152). Artinya data "log" hanya wadah untuk menyembunyikan file lain.

Saat gambar diperiksa, ada string heksadesimal panjang yang tertulis di dalam gambar. String hex ini jika didekode menjadi ASCII membentuk flag.

## Langkah Penyelesaian

1. Unduh file dan decode Base64 menjadi PNG.

   ```bash
   curl -sSL -o logs.txt 'https://challenge-files.cylabacademy.net/library/e6fc51b98dd61381c5cd54dc836c8344fb475f17728f2095969e3a0f401ea195/logs.txt'
   base64 -d logs.txt > logs.png
   file logs.png
   ```

   Output:

   ```text
   logs.png: PNG image data, 896 x 1152, 8-bit/color RGB, non-interlaced
   ```

2. Ekstrak string heksadesimal yang terlihat di dalam gambar. String dapat dibaca dengan OCR pada area bawah gambar (band teks), lalu dibersihkan menjadi hex murni:

   ```text
   61636164656d797b666f72656e736963735f616e616c797369735f69735f616d617a696e675f32303433646264317d
   ```

3. Decode hex tersebut menjadi ASCII.

   ```bash
   python3 - <<'PY'
   h = "61636164656d797b666f72656e736963735f616e616c797369735f69735f616d617a696e675f32303433646264317d"
   print(bytes.fromhex(h).decode())
   PY
   ```

   Output:

   ```text
   academy{forensics_analysis_is_amazing_2043dbd1}
   ```

## Flag

```text
academy{forensics_analysis_is_amazing_2043dbd1}
```

## Kesimpulan

Data yang tampak seperti log/Base64 bisa menyembunyikan file lain (polyglot/container sederhana). Setelah mengekstrak payload sebenarnya, pemeriksaan visual/OCR pada gambar dapat mengungkap data tambahan seperti string hex yang berisi flag.
