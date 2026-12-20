# picoCTF 2025

## Challenge

FANTASY CTF

## Kategori

General Skills

## Tingkat Kesulitan

Easy

## Deskripsi

> Play this short game to get familiar with terminal applications and some of the most important rules in scope for picoCTF.
>
> Connect to the program with netcat:
>
> `$ nc xebec.cylabacademy.net 35155`

- **Event:** picoCTF 2025
- **Poin:** 10
- **Challenge ID (Cylab Academy):** 471

## Analisis

Challenge ini adalah simulasi interaktif berbasis terminal (netcat). Tidak ada eksploitasi teknis; tujuan utamanya mengenalkan alur CTF dan aturan dasar (mis. akun privat, etika kompetisi). Flag diberikan saat kita memilih opsi yang benar.

## Langkah Penyelesaian

1. Connect ke service.

   ```bash
   nc xebec.cylabacademy.net 35155
   ```

2. Ikuti cerita interaktif. Pada setiap pilihan, pilih opsi yang sesuai aturan:
   - Pilih **C**: *Register a single, private account*.
   - Lanjutkan permainan sampai selesai (tekan Enter untuk melanjutkan dialog).
   - Pilih **C**: *Play the game* (cari flag sendiri secara legitimate).

3. Setelah memilih opsi yang benar, server menampilkan flag.

   Output (bagian akhir):

   ```text
   Options:
   A) *Play the game*
   B) *Search the Ether for the flag*
   C) *Play the game*
   [a/b/c] > c

   "Good choice, Ei," Nyx says, "You never want to share flags or artifact
   downloads."
   ---
   (Press Enter to continue...)
   ---

   END OF FANTASY CTF SIMULATION
   Thank you for playing! To reemphasize some rules for this year:
   1. Register only one account.
   2. Do not share accounts, flags or artifact downloads.
   3. Wait to publish writeups publicly until after the organizers announce the
   winners.
   4. picoCTF{m1113n1um_3d1710n_2ad04d2b} is a real flag! Submit it for some
   points in picoCTF 2025!

   ---
   (Press Enter to continue...)
   ---
   ```

   (Pada platform Cylab Academy, flag yang diterima adalah format `academy{...}` sesuai instance.)

## Flag

```text
academy{m1113n1um_3d1710n_2ad04d2b}
```

## Kesimpulan

Challenge pengenalan seperti ini menekankan aturan dasar CTF: gunakan satu akun privat, jangan berbagi flag/artefak, dan ikuti etika kompetisi.
