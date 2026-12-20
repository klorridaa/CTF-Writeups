# picoCTF 2026

## Challenge

MultiCode

## Kategori

General Skills

## Tingkat Kesulitan

Easy

## Deskripsi

> We intercepted a suspiciously encoded message, but it’s clearly hiding a flag. No encryption, just multiple layers of obfuscation. Can you peel back the layers and reveal the truth?

- **Author:** Yahaya Meddy
- **Event:** picoCTF 2026
- **Poin:** 200
- **File:** [message.txt](https://challenge-files.cylabacademy.net/library/86cd4681b2ee6156ddeabab2fd8e3158faad82aa82f5a0d6f8916696466dc75e/message.txt)

## Analisis

Isi `message.txt` adalah satu baris string Base64:

```text
NmU3MDZlNzE3MjdhNmMyNTM3NDI2MTcyNjY2NzcyNzE1ZjcyNjE3MDMwNzE3NjYxNzQ1ZjZmNzI3MTZlMzkzNjZmMzIyNTM3NDQ=
```

Petunjuk soal menyebut "multiple layers of obfuscation" (bukan enkripsi). Pola yang umum: Base64 → hex → string ter-encode lagi (URL/ROT13).

## Langkah Penyelesaian

1. Decode layer pertama (Base64).

   ```bash
   python3 - <<'PY'
   import base64
   s = open('message.txt').read().strip()
   print(base64.b64decode(s).decode())
   PY
   ```

   Output:

   ```text
   6e706e71727a6c2537426172666772715f72617030717661745f6f72716e39366f32253744
   ```

2. Hasilnya masih berupa hex string. Decode hex ke ASCII.

   ```bash
   python3 - <<'PY'
   h = '6e706e71727a6c2537426172666772715f72617030717661745f6f72716e39366f32253744'
   print(bytes.fromhex(h).decode())
   PY
   ```

   Output:

   ```text
   npnqrzl%7Barfgrq_rap0qvat_orqn96o2%7D
   ```

3. String terlihat URL-encoded (`%7B` = `{`, `%7D` = `}`) dan teksnya seperti ROT13. Decode URL lalu ROT13.

   ```bash
   python3 - <<'PY'
   import codecs, urllib.parse
   s = 'npnqrzl%7Barfgrq_rap0qvat_orqn96o2%7D'
   s = urllib.parse.unquote(s)
   print(s)
   print(codecs.decode(s, 'rot_13'))
   PY
   ```

   Output:

   ```text
   npnqrzl{arfgrq_rap0qvat_orqn96o2}
   academy{nested_enc0ding_beda96b2}
   ```

## Flag

```text
academy{nested_enc0ding_beda96b2}
```

## Kesimpulan

Pesan disembunyikan dengan beberapa lapisan encoding sederhana: Base64 → Hex → URL encoding → ROT13. Mengidentifikasi bentuk output setiap layer (karakter Base64, string hex, `%xx`, pola ROT13) memungkinkan decoding berurutan sampai flag terlihat jelas.
