# picoCTF 2026

## Challenge

Forensics Git 1

## Kategori

Forensics

## Tingkat Kesulitan

Medium

## Deskripsi

> Can you find the flag in this disk image?
>
> Download the disk image [here](https://challenge-files.cylabacademy.net/library/22372364d5a8dba279cfb716a43ec5352035919f816bcba4bb20fc30297c938c/disk.img.gz).

- **Author:** LT 'syreal' Jones
- **Event:** picoCTF 2026
- **Poin:** 300
- **Challenge ID (Cylab Academy):** 706

## Analisis

File yang diberikan adalah disk image 1 GB (gzip-compressed) dengan partisi Linux, mirip dengan seri *Forensics Git 0*. Nama challenge mengindikasikan artefak repository Git berada di dalam image.

Objek Git (`blob`, `tree`, `commit`) disimpan sebagai zlib stream, sehingga isi commit/blob tidak terlihat dengan `strings` biasa. Pendekatan yang efektif adalah memindai image untuk header zlib (`0x78 0x9c/0x01/0xda`), mencoba dekompresi, lalu memfilter hasil yang diawali header objek Git.

## Langkah Penyelesaian

1. Unduh dan ekstrak image.

   ```bash
   curl -sSL -o disk.img.gz 'https://challenge-files.cylabacademy.net/library/22372364d5a8dba279cfb716a43ec5352035919f816bcba4bb20fc30297c938c/disk.img.gz'
   gunzip -k disk.img.gz
   file disk.img
   # DOS/MBR boot sector; partition 1 : ID=0x83 ... partition 2 : ID=0x82 ... partition 3 : ID=0x83 ...
   ```

2. Scan zlib stream pada image dan cari objek Git yang mengandung flag.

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
               out = dobj.decompress(data[i:i+65536], max_length=200000)
               if out.startswith((b'blob ', b'commit ', b'tree ', b'tag ')):
                   low = out.lower()
                   if b'academy' in low or b'flag' in low or b'wrap' in low:
                       print('OFFSET', i)
                       print(out[:800].decode(errors='replace'))
                       print('---')
           except Exception:
               pass
   ```

3. Objek yang ditemukan:

   Blob flag:

   ```text
   blob 31
   academy{g17_r3m3mb3r5_d4ddf904}
   ```

   Commit terkait:

   ```text
   commit 179
   tree 34670eb2b45b4e90de5bf107d8a3b1fef8a4f846
   author ctf-player <ctf-player@example.com> 1763544005 +0000
   committer ctf-player <ctf-player@example.com> 1763544005 +0000

   Add flag
   ```

   ```text
   commit 230
   tree 4b825dc642cb6eb9a060e54bf8d69288fbee4904
   parent 2a25cc47c382540ecf63a6e97216d7c211d58c0f
   author ctf-player <ctf-player@example.com> 1763544005 +0000
   committer ctf-player <ctf-player@example.com> 1763544005 +0000

   Remove flag
   ```

   Commit history menunjukkan flag pernah ditambahkan (`Add flag`) lalu dihapus (`Remove flag`), tetapi blob-nya masih tersisa di disk image.

## Flag

```text
academy{g17_r3m3mb3r5_d4ddf904}
```

## Kesimpulan

Menghapus file dari working tree dan membuat commit baru tidak menghilangkan objek Git lama dari storage. Pada kasus forensik disk image, objek blob/commit yang "dihapus" masih bisa dipulihkan dengan memindai dan mendekompresi zlib stream Git object langsung dari raw image.
