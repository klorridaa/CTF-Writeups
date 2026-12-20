# picoCTF 2026

## Challenge

Forensics Git 0

## Kategori

Forensics

## Tingkat Kesulitan

Medium

## Deskripsi

> Can you find the flag in this disk image?

- **Author:** LT 'syreal' Jones
- **Event:** picoCTF 2026
- **File:** [disk.img.gz](https://challenge-files.cylabacademy.net/library/196e14a6a341661d834481bd0dc0c3cd353048d481c003e83b3e62acd05146dc/disk.img.gz)

## Analisis

File yang diberikan adalah image disk 1 GB (terkompresi gzip) dengan beberapa partisi Linux:

```bash
file disk.img.gz
# disk.img.gz: gzip compressed data, was "disk.img" ... original size 1073741824

gunzip -k disk.img.gz
file disk.img
# disk.img: DOS/MBR boot sector; partition 1 : ID=0x83 ... partition 2 : ID=0x82 ... partition 3 : ID=0x83 ...
```

Nama challenge "Git 0" mengarah ke artefak repository Git di dalam disk image. Mencari string Git pada image mentah menunjukkan adanya repo:

```bash
grep -aoP 'ref: refs/heads/[^\n\x00]+' disk.img | head
```

```text
ref: refs/heads/.invalid
...
ref: refs/heads/master
```

Objek Git (`blob`, `tree`, `commit`) disimpan dalam format zlib-compressed, sehingga flag tidak akan langsung muncul sebagai string plaintext di image. Pendekatannya adalah memindai image untuk stream zlib yang bisa didekompres menjadi objek Git, lalu mencari konten yang relevan.

## Langkah Penyelesaian

1. Unduh dan ekstrak image.

   ```bash
   curl -sSL -o disk.img.gz 'https://challenge-files.cylabacademy.net/library/196e14a6a341661d834481bd0dc0c3cd353048d481c003e83b3e62acd05146dc/disk.img.gz'
   gunzip -k disk.img.gz
   ```

2. Scan image untuk objek Git yang terkompresi zlib. Header zlib umum (`\x78\x9c`, `\x78\x01`, `\x78\xda`) dipakai sebagai titik awal, lalu dicoba didekompres dan dicek apakah diawali `blob`/`tree`/`commit`/`tag`.

   ```python
   import zlib

   data = open('disk.img', 'rb').read()

   for header in (b'\x78\x9c', b'\x78\x01', b'\x78\xda'):
       start = 0
       while True:
           i = data.find(header, start)
           if i == -1:
               break
           start = i + 1
           try:
               dobj = zlib.decompressobj()
               out = dobj.decompress(data[i:i+65536], max_length=100000)
               if out.startswith((b'blob ', b'commit ', b'tree ', b'tag ')):
                   low = out.lower()
                   if b'academy' in low or b'flag' in low or b'pico' in low:
                       print('OFFSET', i)
                       print(out[:500].decode(errors='replace'))
                       print('---')
           except Exception:
               pass
   ```

3. Hasil scan menemukan dua objek penting:

   Blob:

   ```text
   blob 110
   The CyLab Academy flag format is 'academy{}' where there is some leetspeak phrase in between the curly braces
   ```

   Commit:

   ```text
   commit 232
   tree 591eb5b49ffac89c880e70834d553b2786dea912
   author ctf-player <ctf-player@example.com> 1763542167 +0000
   committer ctf-player <ctf-player@example.com> 1763542167 +0000

   Wrap this phrase in the flag format: g17_1n_7h3_d15k_041217d8
   ```

4. Gabungkan sesuai instruksi commit (`academy{...}` + phrase).

   ```text
   academy{g17_1n_7h3_d15k_041217d8}
   ```

## Flag

```text
academy{g17_1n_7h3_d15k_041217d8}
```

## Kesimpulan

Artefak Git di dalam disk image bisa dipulihkan bahkan tanpa mount filesystem lengkap. Karena objek Git disimpan sebagai zlib stream, flag yang tersimpan di commit/blob tidak terlihat dengan `strings` biasa, tetapi bisa ditemukan dengan memindai dan mendekompresi kandidat zlib stream lalu memeriksa header objek Git (`commit`, `blob`, `tree`, `tag`).
