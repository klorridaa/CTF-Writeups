# picoCTF 2026

## Challenge

DISKO 4

## Kategori

Forensics

## Tingkat Kesulitan

Medium

## Deskripsi

> Can you find the flag in this disk image? This time I deleted the file! Let see you get it now!

- **Author:** Darkraicg492
- **Event:** picoCTF 2026
- **File:** [disko-4.dd.gz](https://challenge-files.cylabacademy.net/library/4642fdd92be0f083b557c67cba47484a62c74bfdf3a99153137b356902f5b13c/disko-4.dd.gz)

## Analisis

File yang diberikan adalah image disk FAT32 yang dikompresi gzip:

```bash
file disko-4.dd.gz
# disko-4.dd.gz: gzip compressed data, was "disko-4.dd" ...

gunzip -k disko-4.dd.gz
file disko-4.dd
# disko-4.dd: DOS/MBR boot sector ... FAT (32 bit) ... unlabeled
```

Deskripsi menyebut file flag sudah dihapus. Pada FAT32, penghapusan file biasanya hanya:
- menandai entri direktori dengan byte pertama `0xE5` (deleted),
- mengosongkan rantai FAT cluster,
- tetapi **data cluster-nya sering masih ada** di disk selama belum tertimpa.

Karena ukuran image hanya 100 MB, kita bisa mem-parsing struktur FAT32 untuk mencari entri direktori yang terhapus, lalu membaca data dari cluster awalnya.

## Langkah Penyelesaian

1. Unduh dan ekstrak image.

   ```bash
   curl -sSL -o disko-4.dd.gz 'https://challenge-files.cylabacademy.net/library/4642fdd92be0f083b557c67cba47484a62c74bfdf3a99153137b356902f5b13c/disko-4.dd.gz'
   gunzip -k disko-4.dd.gz
   ```

2. Enumerasi entri direktori FAT32 (termasuk yang dihapus). Dengan Python, kita parse boot sector, FAT, dan directory entry:

   ```python
   import struct, os

   img = open('disko-4.dd', 'rb').read()
   bs = img[:512]
   bytes_per_sector = struct.unpack_from('<H', bs, 11)[0]
   sectors_per_cluster = bs[13]
   reserved = struct.unpack_from('<H', bs, 14)[0]
   num_fats = bs[16]
   fat_size = struct.unpack_from('<I', bs, 36)[0]
   root_cluster = struct.unpack_from('<I', bs, 44)[0]

   cluster_size = bytes_per_sector * sectors_per_cluster
   fat_start = reserved * bytes_per_sector
   data_start = fat_start + num_fats * fat_size * bytes_per_sector

   def cluster_offset(c):
       return data_start + (c - 2) * cluster_size

   # ... walk directory entries, tandai entry[0] == 0xE5 sebagai deleted ...
   ```

   Hasil yang relevan:

   ```text
   DEL   704371  cluster=33252  log/?essages
   DEL       87  cluster=33252  log/?ont-delete.gz
   ```

   Terlihat file terhapus `?ont-delete.gz` (nama aslinya `dont-delete.gz`, huruf pertama tertimpa marker `0xE5`) berukuran 87 byte di cluster 33252.

3. Carve/recover isi file langsung dari cluster awalnya (karena ukurannya < 1 cluster, data masih utuh).

   ```python
   import struct

   img = open('disko-4.dd', 'rb').read()
   bs = img[:512]
   bytes_per_sector = struct.unpack_from('<H', bs, 11)[0]
   sectors_per_cluster = bs[13]
   reserved = struct.unpack_from('<H', bs, 14)[0]
   num_fats = bs[16]
   fat_size = struct.unpack_from('<I', bs, 36)[0]

   cluster_size = bytes_per_sector * sectors_per_cluster
   fat_start = reserved * bytes_per_sector
   data_start = fat_start + num_fats * fat_size * bytes_per_sector

   def cluster_offset(c):
       return data_start + (c - 2) * cluster_size

   cluster = 33252
   size = 87
   off = cluster_offset(cluster)
   open('recovered.gz', 'wb').write(img[off:off+size])
   ```

4. Identifikasi dan ekstrak file hasil recovery.

   ```bash
   file recovered.gz
   # recovered.gz: gzip compressed data, was "dont-delete", ...

   python3 -c "import gzip; print(gzip.open('recovered.gz','rb').read().decode())"
   ```

   Output:

   ```text
   Here is your flag
   academy{d3l_d0n7_h1d3_w3ll_f564c3ef}
   ```

   Alternatif (jika ada Sleuth Kit):

   ```bash
   fls -rd disko-4.dd      # cari entry terhapus
   icat disko-4.dd <inode> > recovered.gz
   ```

## Flag

```text
academy{d3l_d0n7_h1d3_w3ll_f564c3ef}
```

## Kesimpulan

Menghapus file di FAT32 tidak langsung menghapus isi datanya dari disk; yang hilang hanyalah metadata/penanda di direktori dan rantai FAT. Selama cluster data belum dioverwrite, file masih bisa dipulihkan dengan membaca directory entry yang bertanda `0xE5` lalu mengekstrak data dari cluster awalnya. Ini menunjukkan pentingnya secure erase/wipe untuk data sensitif.
