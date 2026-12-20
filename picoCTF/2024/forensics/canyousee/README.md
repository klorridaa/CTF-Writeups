# picoCTF 2024

## Challenge

CanYouSee

## Kategori

Forensics

## Tingkat Kesulitan

Easy

## Deskripsi

> How about some hide and seek?
>
> Download this file [here](https://challenge-files.cylabacademy.net/library/11fdb597bbb1d536206281294ff4deaab719218f36d44e69c4eafde5926144a6/unknown.zip).

- **Author:** Mubarak Mikail
- **Event:** picoCTF 2024
- **Poin:** 100
- **Challenge ID (Cylab Academy):** 408

## Analisis

Arsip `unknown.zip` berisi file gambar `ukn_reality.jpg`. Flag tidak terlihat pada isi gambar, melainkan disembunyikan di metadata XMP gambar. Field `cc:attributionURL` berisi string Base64 yang setelah didekode menghasilkan flag.

## Langkah Penyelesaian

1. Unduh dan ekstrak arsip.

   ```bash
   unzip unknown.zip
   file ukn_reality.jpg
   ```

2. Periksa metadata gambar. Karena `exiftool` tidak tersedia, gunakan `strings` untuk melihat blok XMP.

   ```bash
   strings -n 6 ukn_reality.jpg | head -20
   ```

   Output:

   ```xml
   <cc:attributionURL rdf:resource='YWNhZGVteXtNRTc0RDQ3QV9ISUREM05fYjY1ZmU1Zjd9Cg=='/>
   ```

3. Decode string Base64 tersebut.

   ```bash
   python3 - <<'PY'
   import base64
   s = 'YWNhZGVteXtNRTc0RDQ3QV9ISUREM05fYjY1ZmU1Zjd9Cg=='
   print(base64.b64decode(s).decode())
   PY
   ```

   Output:

   ```text
   academy{ME74D47A_HIDD3N_b65fe5f7}
   ```

## Flag

```text
academy{ME74D47A_HIDD3N_b65fe5f7}
```

## Kesimpulan

Metadata gambar (EXIF/XMP) dapat menyimpan data tersembunyi di luar piksel gambar. Pemeriksaan metadata dengan `exiftool` atau `strings` merupakan langkah awal penting pada forensics gambar.
