# picoCTF 2024

## Challenge

Collaborative Development

## Kategori

General Skills

## Tingkat Kesulitan

Easy

## Deskripsi

> My team has been working very hard on new features for our flag printing program! I wonder how they'll work together?
>
> You can download the challenge files here:
>
> - [challenge.zip](https://challenge-files.cylabacademy.net/library/39ef02ffbc2e61ad2188b7eef96c2cbf21f71c9512f32ed708e06d6a9c56fd4b/challenge.zip)

- **Author:** Jeffery John
- **Event:** picoCTF 2024
- **Poin:** 75
- **Challenge ID (Cylab Academy):** 410

## Analisis

Arsip berisi folder `drop-in/` yang merupakan sebuah repository Git. File `flag.py` di branch `main` hanya berisi baris `print("Printing the flag...")`, sedangkan fitur dicetak secara terpisah di tiga branch: `feature/part-1`, `feature/part-2`, dan `feature/part-3`. Masing-masing branch mencetak potongan flag, sehingga ketiga potongan perlu digabungkan sesuai urutan.

## Langkah Penyelesaian

1. Unduh dan ekstrak `challenge.zip`.

   ```bash
   unzip challenge.zip
   cd drop-in
   ```

2. Lihat seluruh branch yang tersedia.

   ```bash
   git branch -a
   ```

   Output:

   ```text
   feature/part-1
   feature/part-2
   feature/part-3
   * main
   ```

3. Ambil isi `flag.py` dari masing-masing branch.

   ```bash
   git show feature/part-1:flag.py
   git show feature/part-2:flag.py
   git show feature/part-3:flag.py
   ```

   Output potongan:

   ```text
   print("academy{t3@mw0rk_", end='')
   print("m@k3s_th3_dr3@m_", end='')
   print("w0rk_f92d3827}")
   ```

4. Gabungkan ketiga potongan menjadi satu flag.

   ```text
   academy{t3@mw0rk_ + m@k3s_th3_dr3@m_ + w0rk_f92d3827}
   ```

## Flag

```text
academy{t3@mw0rk_m@k3s_th3_dr3@m_w0rk_f92d3827}
```

## Kesimpulan

Repository Git dapat menyimpan fitur atau data pada branch yang berbeda tanpa harus digabung ke branch utama. Pemeriksaan seluruh branch (`git branch -a`) dan objek di dalamnya (`git show`) penting dilakukan saat menganalisis challenge bertema Git.
