# CyLab Academy — picoMini by CMU-Africa

## Challenge

Riddle Registry

## Kategori

Forensics

## Tingkat Kesulitan

Easy

## Deskripsi

> Hi, intrepid investigator! 📄🔍 You've stumbled upon a peculiar PDF filled with what seems like nothing more than garbled nonsense. But beware! Not everything is as it appears. Amidst the chaos lies a hidden treasure—an elusive flag waiting to be uncovered.

File challenge: **confidential.pdf** ([Hidden Confidential Document](https://challenge-files.cylabacademy.net/library/ceb9652e54e6e40458e46a4c7bb96b66980ccd362a7945217cba574db7b7ea0b/confidential.pdf))

- **Author:** Prince Niyonshuti N.
- **Event:** picoMini by CMU-Africa

## Analisis

Challenge memberikan sebuah file PDF (`confidential.pdf`) yang isinya tampak seperti teks acak. Petunjuk utamanya ada pada kalimat *"uncover the flag within the metadata"*, sehingga yang perlu diperiksa adalah metadata PDF, bukan isi halamannya.

Saat metadata diperiksa, field `/Author` berisi string yang terlihat seperti Base64:

```text
YWNhZGVteXtwdXp6bDNkX20zdGFkYXRhX2YwdW5kIV8yZDk0NzM4NX0\075
```

Dalam string PDF, `\075` merupakan escape oktal untuk karakter `=` (desimal 61), sehingga nilai sebenarnya adalah `YWNhZGVteXtwdXp6bDNkX20zdGFkYXRhX2YwdW5kIV8yZDk0NzM4NX0=` — sebuah string Base64 yang valid.

## Langkah Penyelesaian

1. Unduh file challenge, lalu pastikan tipe filenya.

   ```bash
   curl -sSL -o confidential.pdf 'https://challenge-files.cylabacademy.net/library/ceb9652e54e6e40458e46a4c7bb96b66980ccd362a7945217cba574db7b7ea0b/confidential.pdf'
   file confidential.pdf
   ```

   Output:

   ```text
   confidential.pdf: PDF document, version 1.7, 1 page(s)
   ```

2. Periksa metadata PDF. Bisa menggunakan `exiftool` atau `pdfinfo`; jika belum tersedia, gunakan `strings`.

   ```bash
   strings -n 5 confidential.pdf | head -10
   ```

   Output (bagian yang relevan):

   ```text
   2 0 obj
   /Producer (PyPDF2)
   /Author (YWNhZGVteXtwdXp6bDNkX20zdGFkYXRhX2YwdW5kIV8yZDk0NzM4NX0\075)
   endobj
   ```

3. Ambil nilai field `/Author`, ubah escape oktal `\075` menjadi `=`, lalu decode Base64-nya.

   ```bash
   echo 'YWNhZGVteXtwdXp6bDNkX20zdGFkYXRhX2YwdW5kIV8yZDk0NzM4NX0=' | base64 -d
   ```

   Output:

   ```text
   academy{puzzl3d_m3tadata_f0und!_2d947385}
   ```

   Alternatif dengan Python untuk membaca metadata dan men-decode-nya sekaligus:

   ```python
   import base64, re

   data = open("confidential.pdf", "rb").read()
   raw = re.search(rb"/Author \(([^)]*)\)", data).group(1)
   # Ubah escape oktal PDF (\075) menjadi karakter aslinya
   decoded_pdf_string = re.sub(rb"\\([0-7]{3})", lambda m: bytes([int(m.group(1), 8)]), raw)
   print(base64.b64decode(decoded_pdf_string).decode())
   ```

   Output:

   ```text
   academy{puzzl3d_m3tadata_f0und!_2d947385}
   ```

## Flag

```text
academy{puzzl3d_m3tadata_f0und!_2d947385}
```

## Kesimpulan

Metadata dokumen seperti PDF dapat menyimpan informasi tersembunyi pada field `Author`, `Producer`, `Title`, dan lainnya. String yang terlihat acak di metadata bisa saja merupakan data yang di-encode (misalnya Base64), sehingga selalu periksa metadata file sebelum berfokus pada isi dokumen.
