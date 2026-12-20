# 🚩 CTF Writeups

Kumpulan writeup **Capture The Flag (CTF)** dari berbagai platform dan kompetisi, ditulis dalam Bahasa Indonesia sebagai dokumentasi pembelajaran dan media berbagi pengetahuan.

## 👤 Penulis

**Fachri Ahsani** ([@klorridaa](https://github.com/klorridaa))

## 📂 Struktur Repository

Setiap writeup disimpan di folder challenge-nya sendiri agar rapi, mudah dinavigasi, dan tidak mencampur aset antar-challenge.

```text
CTF-Writeups/
├── README.md                     # Halaman utama & daftar writeup
├── TEMPLATE.md                   # Template penulisan writeup
├── <Platform>/                   # picoCTF, HackTheBox, TryHackMe, PortSwigger, ...
│   └── <Tahun/Track>/            # 2026, Jr-Penetration-Tester, ...
│       └── <kategori>/           # web-exploitation, general-skills, ...
│           └── <nama-challenge>/
│               ├── README.md     # Isi writeup
│               └── assets/       # Screenshot & file pendukung
└── picoCTF/
    └── 2026/
        └── general-skills/
            └── ping-cmd/
                ├── README.md
                └── assets/
                    └── challenge.png
```

### Konvensi Penamaan

| Bagian | Format | Contoh |
| --- | --- | --- |
| Platform | Nama resmi platform | `picoCTF`, `HackTheBox`, `TryHackMe` |
| Tahun/Track | Tahun kompetisi atau nama learning path | `2026`, `Jr-Penetration-Tester` |
| Kategori | Huruf kecil, dipisah tanda hubung | `web-exploitation`, `general-skills` |
| Challenge | Slug huruf kecil, dipisah tanda hubung | `ping-cmd`, `sql-injection` |
| Assets | Folder `assets/`, nama file deskriptif | `challenge.png`, `burp-sqli.png` |

## 🗂️ Kategori

| Ikon | Kategori | Slug |
| --- | --- | --- |
| 🌐 | Web Exploitation | `web-exploitation` |
| 🔍 | Reverse Engineering | `reverse-engineering` |
| 🔐 | Cryptography | `cryptography` |
| ⚙️ | Binary Exploitation (Pwn) | `binary-exploitation` |
| 📂 | Forensics | `forensics` |
| 🧩 | Miscellaneous | `misc` |
| 🎯 | General Skills | `general-skills` |

> Kategori mengikuti label resmi platform/kompetisi. Jika platform memakai kategori lain (misalnya OSINT, Steganography, atau Mobile), gunakan slug huruf kecil yang sesuai.

## 📝 Daftar Writeup

| Platform | Event / Tahun | Kategori | Challenge | Kesulitan | Status |
| --- | --- | --- | --- | --- | --- |
| CyLab Academy | picoMini by CMU-Africa | Forensics | [Riddle Registry](CyLab-Academy/picoMini-by-CMU-Africa/forensics/riddle-registry/README.md) | Easy | ✅ Solved |
| CyLab Academy | picoMini by CMU-Africa | Forensics | [Flag in Flame](CyLab-Academy/picoMini-by-CMU-Africa/forensics/flag-in-flame/README.md) | Easy | ✅ Solved |
| CyLab Academy | picoMini by CMU-Africa | Forensics | [Corrupted file](CyLab-Academy/picoMini-by-CMU-Africa/forensics/corrupted-file/README.md) | Easy | ✅ Solved |
| picoCTF | 2026 | Web Exploitation | [No FA](picoCTF/2026/web-exploitation/no-fa/README.md) | Medium | ✅ Solved |
| picoCTF | 2026 | General Skills | [MultiCode](picoCTF/2026/general-skills/multicode/README.md) | Easy | ✅ Solved |
| picoCTF | 2026 | General Skills | [Password Profiler](picoCTF/2026/general-skills/password-profiler/README.md) | Easy | ✅ Solved |
| picoCTF | 2026 | Forensics | [Forensics Git 1](picoCTF/2026/forensics/git-1/README.md) | Medium | ✅ Solved |
| picoCTF | 2026 | Forensics | [Forensics Git 0](picoCTF/2026/forensics/git-0/README.md) | Medium | ✅ Solved |
| picoCTF | 2026 | Forensics | [DISKO 4](picoCTF/2026/forensics/disko-4/README.md) | Medium | ✅ Solved |
| picoCTF | 2026 | Reverse Engineering | [Autorev 1](picoCTF/2026/reverse-engineering/autorev-1/README.md) | Medium | ✅ Solved |
| picoCTF | 2025 | Forensics | [RED](picoCTF/2025/forensics/red/README.md) | Easy | ✅ Solved |
| picoCTF | 2025 | General Skills | [FANTASY CTF](picoCTF/2025/general-skills/fantasy-ctf/README.md) | Easy | ✅ Solved |
| picoCTF | 2024 | Forensics | [Verify](picoCTF/2024/forensics/verify/README.md) | Easy | ✅ Solved |
| picoCTF | 2024 | Forensics | [Scan Surprise](picoCTF/2024/forensics/scan-surprise/README.md) | Easy | ✅ Solved |
| picoCTF | 2024 | Forensics | [CanYouSee](picoCTF/2024/forensics/canyousee/README.md) | Easy | ✅ Solved |
| picoCTF | 2024 | General Skills | [Collaborative Development](picoCTF/2024/general-skills/collaborative-development/README.md) | Easy | ✅ Solved |
| picoCTF | 2024 | General Skills | [binhexa](picoCTF/2024/general-skills/binhexa/README.md) | Easy | ✅ Solved |
| picoCTF | 2024 | Web Exploitation | [Bookmarklet](picoCTF/2024/web-exploitation/bookmarklet/README.md) | Easy | ✅ Solved |
| picoCTF | 2026 | General Skills | [ping-cmd](picoCTF/2026/general-skills/ping-cmd/README.md) | Easy | 🚧 Draft |

## 🧩 Template Writeup

Gunakan [`TEMPLATE.md`](TEMPLATE.md) sebagai kerangka standar penulisan:

1. Salin `TEMPLATE.md` ke `README.md` di folder challenge baru.
2. Isi seluruh bagian: deskripsi, analisis, langkah penyelesaian, flag, dan kesimpulan.
3. Simpan screenshot/file pendukung di folder `assets/` challenge tersebut.
4. Perbarui tabel **Daftar Writeup** di README ini.

## ⚠️ Catatan

- Semua writeup dipublikasikan setelah kompetisi berakhir atau sesuai dengan ketentuan penyelenggara.
- Konten di repository ini dibuat untuk tujuan edukasi dan referensi belajar keamanan siber.
