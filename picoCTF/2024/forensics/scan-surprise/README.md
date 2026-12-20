# picoCTF 2024

## Challenge

Scan Surprise

## Kategori

Forensics

## Tingkat Kesulitan

Easy

## Deskripsi

> I've gotten bored of handing out flags as text. Wouldn't it be cool if they were an image instead?
> You can download the challenge files here:
> - [challenge.zip](https://challenge-files.cylabacademy.net/library/55c0e897129786cdc2c3f7c8f08e346866d9c187f20adf8b2f22a0ed2fe76e37/challenge.zip)
>
> The same files are accessible via SSH here:
> `ssh -p 19814 ctf-player@tharsis.cylabacademy.net`
> Using the password `f3b61b38`. Accept the fingerprint with `yes`, and `ls` once connected to begin. Remember, in a shell, passwords are hidden!

- **Event:** picoCTF 2024
- **Poin:** 50
- **Challenge ID (Cylab Academy):** 444

## Analisis

Arsip berisi sebuah gambar QR code (`flag.png`). Flag tidak diberikan sebagai teks, tetapi dikodekan di dalam QR. Cukup scan/decode QR tersebut.

## Langkah Penyelesaian

1. Unduh dan ekstrak arsip.

   ```bash
   curl -sSL -o challenge.zip 'https://challenge-files.cylabacademy.net/library/55c0e897129786cdc2c3f7c8f08e346866d9c187f20adf8b2f22a0ed2fe76e37/challenge.zip'
   unzip -o challenge.zip
   file home/ctf-player/drop-in/flag.png
   ```

   Output:

   ```text
   home/ctf-player/drop-in/flag.png: PNG image data, 99 x 99, 1-bit colormap, non-interlaced
   ```

2. Decode QR code. Contoh menggunakan API decoder QR (atau bisa pakai `zbarimg`/scanner QR lain):

   ```bash
   curl -sS -F "file=@home/ctf-player/drop-in/flag.png" https://api.qrserver.com/v1/read-qr-code/
   ```

   Output:

   ```json
   [{"type":"qrcode","symbol":[{"seq":0,"data":"academy{p33k_@_b00_5f0d36e7}","error":null}]}]
   ```

## Flag

```text
academy{p33k_@_b00_5f0d36e7}
```

## Kesimpulan

Flag bisa disembunyikan dalam bentuk barcode/QR code. Saat diberikan gambar QR, langkahnya cukup decode isinya dengan scanner QR.
