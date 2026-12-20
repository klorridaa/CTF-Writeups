#!/usr/bin/env python3
"""Solver for picoCTF 2024 - binhexa.

Usage:
    python3 solver.py <host> <port>

Example:
    python3 solver.py xebec.cylabacademy.net 37926
"""

import re
import socket
import sys
import time

HOST = sys.argv[1] if len(sys.argv) > 1 else "xebec.cylabacademy.net"
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 37926

PROMPTS = [
    "Enter the binary result:",
    "Enter the results of the last operation in hexadecimal:",
    "The flag is:",
]


def recv_until(sock, markers, timeout=15):
    buf = b""
    end = time.time() + timeout
    while time.time() < end:
        text = buf.decode(errors="replace")
        for marker in markers:
            if marker in text:
                return text
        try:
            data = sock.recv(4096)
        except socket.timeout:
            continue
        if not data:
            break
        buf += data
    return buf.decode(errors="replace")


def main():
    sock = socket.create_connection((HOST, PORT), timeout=10)
    sock.settimeout(3)

    try:
        buf = recv_until(sock, PROMPTS)
        print(buf)

        num1 = int(re.search(r"Binary Number 1:\s*([01]+)", buf).group(1), 2)
        num2 = int(re.search(r"Binary Number 2:\s*([01]+)", buf).group(1), 2)

        last_result = None
        for _ in range(6):
            perf = re.search(r"Perform[^\n]*", buf).group(0)
            op = re.search(r"Operation \d+:\s*'([^']+)'", buf).group(1)

            which = int(re.search(r"Binary Number\s+([12])", perf, re.I).group(1))
            value = num1 if which == 1 else num2

            if op == "<<":
                n = int(re.search(r"by\s+(\d+)\s+bits?", perf, re.I).group(1))
                result = value << n
            elif op == ">>":
                n = int(re.search(r"by\s+(\d+)\s+bits?", perf, re.I).group(1))
                result = value >> n
            elif op == "&":
                result = num1 & num2
            elif op == "|":
                result = num1 | num2
            elif op == "^":
                result = num1 ^ num2
            elif op == "+":
                result = num1 + num2
            elif op == "*":
                result = num1 * num2
            elif op == "-":
                result = num1 - num2
            else:
                raise ValueError(f"Unsupported operation: {op}")

            last_result = result
            answer = format(result, "b")
            print(f"{op} (Binary Number {which}) -> {answer}")
            sock.sendall((answer + "\n").encode())

            buf = recv_until(sock, PROMPTS)
            print(buf)

        # Final prompt asks for the last operation's result in hexadecimal.
        if last_result is not None:
            answer = format(last_result, "X")
            print(f"last result in hex -> {answer}")
            sock.sendall((answer + "\n").encode())
            buf = recv_until(sock, PROMPTS)
            print(buf)
    finally:
        sock.close()


if __name__ == "__main__":
    main()
