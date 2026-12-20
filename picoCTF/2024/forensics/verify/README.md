# picoCTF 2024

## Challenge

Verify

## Kategori

Forensics

## Tingkat Kesulitan

Easy

## Deskripsi

> People keep trying to trick my players with imitation flags. I want to make sure they get the real thing! I'm going to provide the SHA-256 hash and a decrypt script to help you know that my flags are legitimate.
>
> `ssh -p 22085 ctf-player@xebec.cylabacademy.net`
> Using the password `fd7746b4`. Accept the fingerprint with `yes`, and `ls` once connected to begin. Remember, in a shell, passwords are hidden!
>
> - Checksum: `deb0a6ad170cd3033d30cae15146719dd4abf37d39136bcb10d88d9c33413374`
> - To decrypt the file once you've verified the hash, run `./decrypt.sh files/<file>`.

- **Event:** picoCTF 2024
- **Poin:** 50
- **Challenge ID (Cylab Academy):** 450

## Analisis

Di server tersedia banyak file di folder `files/` dan sebuah script `decrypt.sh`. Hanya satu file yang legitimate, yaitu yang SHA-256-nya sama dengan checksum yang diberikan. Jadi tugasnya: cari file dengan hash yang cocok, lalu decrypt.

## Langkah Penyelesaian

1. Login ke instance via SSH.

   ```bash
   ssh -p 22085 ctf-player@xebec.cylabacademy.net
   # password: fd7746b4
   ```

2. Cari file yang checksum SHA-256-nya cocok.

   ```bash
   cd drop-in
   sha256sum files/* | grep deb0a6ad170cd3033d30cae15146719dd4abf37d39136bcb10d88d9c33413374
   ```

   Output:

   ```text
   deb0a6ad170cd3033d30cae15146719dd4abf37d39136bcb10d88d9c33413374  files/a906870d
   ```

3. Decrypt file yang cocok.

   ```bash
   ./decrypt.sh files/a906870d
   ```

   Output:

   ```text
   academy{trust_but_verify_a906870d}
   ```

## Flag

```text
academy{trust_but_verify_a906870d}
```

## Kesimpulan

Verifikasi integritas file dengan hash kriptografis (SHA-256) memastikan file yang diproses benar-benar file asli yang diharapkan, bukan tiruan/berbahaya.
