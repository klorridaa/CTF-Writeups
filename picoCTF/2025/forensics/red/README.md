# picoCTF 2025

## Challenge

RED

## Kategori

Forensics

## Tingkat Kesulitan

Easy

## Deskripsi

> RED, RED, RED, RED
>
> Download the image: [red.png](https://challenge-files.cylabacademy.net/library/fefcf06050d98347e1585e5cb9f2940967f82e0b89c591966473c752de9f3aba/red.png)

- **Event:** picoCTF 2025
- **Poin:** 100
- **Challenge ID (Cylab Academy):** 460

## Analisis

Gambar `red.png` (128x128 RGBA) terlihat hampir merah polos. Nilai channel sangat sempit (R sekitar 254-255, G/B 0-1, A 254-255), yang merupakan pola umum steganografi LSB (Least Significant Bit).

Petunjuk "RED" juga mengarah ke inspeksi channel/bit pada gambar.

## Langkah Penyelesaian

1. Unduh file dan cek propertinya.

   ```bash
   curl -sSL -o red.png 'https://challenge-files.cylabacademy.net/library/fefcf06050d98347e1585e5cb9f2940967f82e0b89c591966473c752de9f3aba/red.png'
   file red.png
   ```

   Output:

   ```text
   red.png: PNG image data, 128 x 128, 8-bit/color RGBA, non-interlaced
   ```

2. Ekstrak LSB dari semua channel (RGBA, MSB-first) lalu decode sebagai Base64.

   ```bash
   python3 - <<'PY'
   from PIL import Image
   import base64

   img = Image.open('red.png').convert('RGBA')
   px = img.tobytes()

   bits = []
   for i in range(0, len(px), 4):
       for c in range(4):  # R,G,B,A
           bits.append(px[i+c] & 1)

   out = bytearray()
   for j in range(0, len(bits)-7, 8):
       b = 0
       for k in range(8):
           b = (b << 1) | bits[j+k]
       out.append(b)

   s = out.split(b'\x00')[0]
   s2 = bytes(c for c in s if c in b'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/=')
   pad = (-len(s2)) % 4
   print(base64.b64decode(s2 + b'='*pad).decode(errors='replace'))
   PY
   ```

   Output (dipotong, berisi flag berulang):

   ```text
   academy{r3d_1s_th3_ult1m4t3_cur3_f0r_54dn355_}...
   ```

3. Ambil flag.

## Flag

```text
academy{r3d_1s_th3_ult1m4t3_cur3_f0r_54dn355_}
```

## Kesimpulan

Gambar yang tampak polos bisa membawa pesan tersembunyi pada bit paling rendah (LSB) tiap channel warna. Teknik ini umum pada steganografi gambar PNG.
