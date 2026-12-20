# picoCTF 2026

## Challenge

Password Profiler

## Kategori

General Skills

## Tingkat Kesulitan

Easy

## Deskripsi

> We intercepted a suspicious file from a system, but instead of the password itself, it only contains its SHA-1 hash. Using OSINT techniques, you are provided with personal details about the target. Your task is to leverage this information to generate a custom password list and recover the original password by matching its hash.

- **Author:** Yahaya Meddy
- **Event:** picoCTF 2026
- **Poin:** 100
- **File:**
  - [userinfo.txt](https://challenge-files.cylabacademy.net/library/eee2a66921bd7ab65c6464f5293a9d15cc01c8631a0dc4c9668db8a2525639fc/userinfo.txt)
  - [hash.txt](https://challenge-files.cylabacademy.net/library/eee2a66921bd7ab65c6464f5293a9d15cc01c8631a0dc4c9668db8a2525639fc/hash.txt)
  - [check_password.py](https://challenge-files.cylabacademy.net/library/eee2a66921bd7ab65c6464f5293a9d15cc01c8631a0dc4c9668db8a2525639fc/check_password.py)

## Analisis

Isi file yang diberikan:

`userinfo.txt`

```text
First Name: Alice
Surname: Johnson
Nickname: AJ
Birthdate: 15-07-1990
Partner's Name: Bob
Child's Name: Charlie
```

`hash.txt`

```text
3d92bc3071ba0fb04cf57eaabc3d23135dbce2d0
```

`check_password.py` menunjukkan password dicek dengan SHA-1 terhadap wordlist `passwords.txt` (komentar di script menyebut wordlist dibuat menggunakan CUPP). Jika cocok, script mencetak:

```python
print(f"Password found: academy{{{result}}}")
```

Artinya, kita perlu membuat wordlist profil target (OSINT-style) lalu mencocokkan hash SHA-1.

## Langkah Penyelesaian

1. Unduh semua file.

   ```bash
   curl -sSLO 'https://challenge-files.cylabacademy.net/library/eee2a66921bd7ab65c6464f5293a9d15cc01c8631a0dc4c9668db8a2525639fc/userinfo.txt'
   curl -sSLO 'https://challenge-files.cylabacademy.net/library/eee2a66921bd7ab65c6464f5293a9d15cc01c8631a0dc4c9668db8a2525639fc/hash.txt'
   curl -sSLO 'https://challenge-files.cylabacademy.net/library/eee2a66921bd7ab65c6464f5293a9d15cc01c8631a0dc4c9668db8a2525639fc/check_password.py'
   ```

2. Buat wordlist berbasis profil menggunakan CUPP.

   ```bash
   git clone --depth 1 https://github.com/Mebus/cupp.git
   cd cupp
   python3 cupp.py -i
   ```

   Input yang digunakan (sesuai `userinfo.txt`):

   ```text
   First Name: Alice
   Surname: Johnson
   Nickname: AJ
   Birthdate (DDMMYYYY): 15071990
   Partners name: Bob
   Partners nickname: (kosong)
   Partners birthdate: (kosong)
   Child's name: Charlie
   Child's nickname: (kosong)
   Child's birthdate: (kosong)
   Pet's name: (kosong)
   Company name: (kosong)
   Add key words?: N
   Add special chars at the end of words?: Y
   Add random numbers at the end of words?: Y
   Leet mode?: Y
   ```

   CUPP menghasilkan wordlist (`alice.txt`).

3. Cocokkan hash SHA-1 dengan wordlist.

   ```python
   import hashlib

   target = open('hash.txt').read().strip()
   for line in open('alice.txt', encoding='utf-8', errors='ignore'):
       p = line.strip()
       if hashlib.sha1(p.encode()).hexdigest() == target:
           print('FOUND:', p)
           print('FLAG: academy{' + p + '}')
           break
   ```

   Output:

   ```text
   FOUND: aliceaj7515
   FLAG: academy{aliceaj7515}
   ```

   (Alternatif: rename `alice.txt` menjadi `passwords.txt` lalu jalankan `python3 check_password.py`.)

## Flag

```text
academy{aliceaj7515}
```

## Kesimpulan

Informasi personal (nama, panggilan, tanggal lahir, relasi) bisa dipakai untuk membangun wordlist target yang jauh lebih kecil dan relevan daripada wordlist umum. Tools seperti CUPP mengotomasi kombinasi tersebut, sehingga password berbasis data pribadi mudah dipulihkan jika hanya dilindungi hash cepat seperti SHA-1.
