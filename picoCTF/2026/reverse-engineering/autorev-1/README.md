# picoCTF 2026

## Challenge

Autorev 1

## Kategori

Reverse Engineering

## Tingkat Kesulitan

Medium

## Deskripsi

> You think you can reverse engineer? Let's test out your speed

Connect to the service:

```bash
nc chatelaine.cylabacademy.net 29196
```

- **Author:** SkrubLawd
- **Event:** picoCTF 2026

## Analisis

Saat connect ke service, kita langsung diberi pesan:

```text
Welcome! I think I'm pretty good at reverse enginnering. There's NO WAY anyone's better than me. Wanna try? I have 20 binaries I'm going to send you and you have 10 seconds EACH to get the secret in each one. Good luck >:)
Here's the next binary in bytes:
7f454c46...
What's the secret?:
```

Service mengirim **20 binary ELF x86-64** secara berurutan dalam format hex. Untuk setiap binary kita harus mengirim "secret" yang benar dalam waktu 10 detik.

Contoh binary pertama (disassembly `main`):

```asm
0000000000401136 <main>:
  401136: push   rbp
  401137: mov    rbp,rsp
  40113a: sub    rsp,0x10
  40113e: mov    DWORD PTR [rbp-0x4],0x30ce90c2   ; secret yang diharapkan
  401145: mov    DWORD PTR [rbp-0x8],0x0
  40114c: mov    edi,0x402010                      ; "What's the secret?"
  401151: call   401030 <puts@plt>
  401156: lea    rax,[rbp-0x8]
  40115a: mov    rsi,rax
  40115d: mov    edi,0x402023                      ; format "%u"
  401162: mov    eax,0x0
  401167: call   401040 <__isoc99_scanf@plt>
  40116c: mov    eax,DWORD PTR [rbp-0x8]
  40116f: cmp    DWORD PTR [rbp-0x4],eax           ; bandingkan input dengan secret
  401172: jne    401180 <main+0x4a>
  401174: mov    edi,0x402026                      ; "Correct!"
  401179: call   401030 <puts@plt>
  40117e: jmp    40118a <main+0x54>
  401180: mov    edi,0x40202f                      ; "Nice try :("
  401185: call   401030 <puts@plt>
  40118a: mov    eax,0x0
  40118f: leave
  401190: ret
```

Pola binary pertama sangat jelas:
- Program menyimpan konstanta `0x30ce90c2` ke stack.
- Program membaca input sebagai unsigned integer (`%u`) via `scanf`.
- Input dibandingkan dengan konstanta tersebut.
- Jika sama, program mencetak `Correct!`.

Jadi secret untuk binary ini adalah nilai desimal dari `0x30ce90c2`:

```text
0x30ce90c2 = 818843842
```

Karena ada 20 binary dan masing-masing hanya diberi waktu 10 detik, proses ini harus diotomasi.

## Langkah Penyelesaian

1. Connect ke service dan amati formatnya.

   ```bash
   nc chatelaine.cylabacademy.net 29196
   ```

2. Untuk setiap binary yang diterima (hex), decode menjadi file ELF lalu disassemble `main`.

   ```bash
   objdump -d -M intel --no-show-raw-insn b1.bin | sed -n '/<main>:/,/^$/p'
   ```

   Dari disassembly, ambil konstanta yang di-`mov` ke stack lalu dibandingkan dengan hasil `scanf("%u")`.

3. Otomasi seluruh proses dengan script Python. Script menerima hex binary, mengekstrak konstanta dari `main`, mengirim jawabannya, lalu mengulang sampai 20 ronde selesai.

   ```python
   import socket, re, subprocess, os

   HOST = 'chatelaine.cylabacademy.net'
   PORT = 29196
   WORK = '/tmp/autorev1'
   os.makedirs(WORK, exist_ok=True)

   def recv_until_prompt(sock):
       sock.settimeout(10)
       data = b''
       while True:
           try:
               chunk = sock.recv(65536)
           except socket.timeout:
               break
           if not chunk:
               break
           data += chunk
           if b"What's the secret?:" in data:
               sock.settimeout(0.2)
               try:
                   while True:
                       c = sock.recv(4096)
                       if not c:
                           break
                       data += c
               except socket.timeout:
                   pass
               return data
       return data

   def extract_hex(data):
       m = re.search(rb"Here's the next binary in bytes:\n([0-9a-f]+)\nWhat's the secret\?:", data)
       if not m:
           return None
       return bytes.fromhex(m.group(1).decode())

   def solve_binary(bin_bytes, path):
       open(path, 'wb').write(bin_bytes)
       dis = subprocess.check_output(
           ['objdump', '-d', '-M', 'intel', '--no-show-raw-insn', path],
           text=True, errors='replace'
       )
       # Ambil fungsi main
       main = ''
       in_main = False
       for line in dis.split('\n'):
           if re.match(r'^0[0-9a-f]+ <main>:', line):
               in_main = True
           if in_main:
               if line == '' and main:
                   break
               main += line + '\n'

       # Pola: mov DWORD PTR [rbp-0x?], 0xCONST  (konstanta yang dibandingkan)
       m = re.search(r"mov\s+dword ptr \[(?:rbp|rsp)\s*-\s*0x[0-9a-f]+\],\s+(0x[0-9a-f]+)", main)
       if not m:
           raise RuntimeError('Pattern not found:\n' + main)
       return str(int(m.group(1), 16))

   s = socket.create_connection((HOST, PORT), 10)
   buf = recv_until_prompt(s)

   for i in range(1, 21):
       bin_bytes = extract_hex(buf)
       if not bin_bytes:
           print(buf.decode(errors='replace'))
           break
       ans = solve_binary(bin_bytes, os.path.join(WORK, f'b{i}.bin'))
       print(f'Round {i}: secret={ans}')
       s.sendall((ans + '\n').encode())

       buf = b''
       s.settimeout(10)
       while True:
           try:
               chunk = s.recv(65536)
           except socket.timeout:
               break
           if not chunk:
               break
           buf += chunk
           if b"What's the secret?:" in buf:
               s.settimeout(0.2)
               try:
                   while True:
                       c = s.recv(4096)
                       if not c:
                           break
                       buf += c
               except socket.timeout:
                   pass
               break
           if b'flag{' in buf.lower() or b'academy{' in buf.lower() or b"do that" in buf.lower():
               s.settimeout(1)
               try:
                   while True:
                       c = s.recv(4096)
                       if not c:
                           break
                       buf += c
               except socket.timeout:
                   pass
               break

   print(buf.decode(errors='replace'))
   s.close()
   ```

4. Jalankan solver.

   ```bash
   python3 solve_autorev1.py
   ```

   Output (diringkas):

   ```text
   Round 1: secret=3172727458
   Round 2: secret=3800290075
   Round 3: secret=2973075933
   ...
   Round 18: secret=1378521159
   Round 19: secret=1887912271
   Round 20: secret=1099250053
   Correct!
   Woah, how'd you do that??
   Here's your flag: academy{4u7o_r3v_g0_brrr_78c345aa}
   ```

## Flag

```text
academy{4u7o_r3v_g0_brrr_78c345aa}
```

## Kesimpulan

Challenge ini menguji kecepatan reverse engineering dengan memberikan 20 binary sederhana secara berurutan. Setiap binary hanya membandingkan input `%u` dengan satu konstanta 32-bit yang hardcoded di stack, sehingga solusinya cukup mengekstrak konstanta tersebut dari disassembly `main` secara otomatis. Automasi dengan socket + parsing `objdump` memungkinkan semua 20 ronde diselesaikan jauh di bawah batas 10 detik per binary.
