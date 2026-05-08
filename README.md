# caesar-cryptanalysis-demo

A Python project simulating a local client/server communication where a Caesar-encrypted message is intercepted and automatically cracked using cryptanalysis techniques — bruteforce with linguistic scoring and frequency analysis.

## Overview

This project demonstrates that **weak encryption (Caesar cipher) remains vulnerable even when used over a functional network transport**. Security depends not only on the communication channel, but on the strength of the encryption algorithm itself.

The simulation involves three actors:

- **Client** — encrypts a plaintext message with a Caesar cipher and sends it over a TCP socket
- **Server** — receives and displays the ciphertext
- **Interceptor (passive attacker)** — captures the ciphertext without altering the communication and saves it for analysis
- **Cracker** — applies automated cryptanalysis to recover the original plaintext

## Project Structure

```
P1_C2-main/
├── bin/
│   └── crack_caesar.py       # CLI entrypoint for cryptanalysis
├── crypto/
│   ├── caesar.py             # Caesar encrypt/decrypt functions
│   ├── bruteforce.py         # Generates all 25 key candidates
│   ├── frequency.py          # Frequency analysis attack
│   └── scoring.py            # Linguistic scoring via stopwords
├── network/
│   ├── server.py             # TCP server (message receiver)
│   ├── client.py             # TCP client (message sender)
│   └── interceptor.py        # Passive network sniffer
└── data/
    └── intercepted.txt       # Captured ciphertext
```

## How It Works

### 1. Network Simulation

Run the components in separate terminals:

```bash
# Terminal 1 — start the server
python -m network.server

# Terminal 2 — start the interceptor
python -m network.interceptor

# Terminal 3 — send the encrypted message
python -m network.client
```

The client encrypts the message with a key of `7` and sends it over TCP. The interceptor captures and saves the ciphertext to `data/intercepted.txt`.

### 2. Cryptanalysis

Run the cracker against the intercepted file:

```bash
python -m bin.crack_caesar --input data/intercepted.txt --top 5
```

Two attack methods are applied:

**Bruteforce + Linguistic Scoring** — all 25 possible keys are tried, and each candidate is scored by counting English stopwords (`the`, `and`, `is`, etc.). The top candidates are ranked and displayed.

**Frequency Analysis** — the most frequent letter in the ciphertext is assumed to correspond to `e` (the most common letter in English). The key is derived from that assumption.

## Example

Plaintext sent by client:
```
this message is secret and must be protected
```

Ciphertext intercepted (key = 7):
```
aopz tlzzhnl pz zljyla huk tbza il wyvaljalk
```

Expected cracker output:
```
[Bruteforce + linguistic scoring]
k=7 score=4 → this message is secret and must be protected
...

[Frequency attack]
k=7 → this message is secret and must be protected
```

## Requirements

- Python 3.10+
- No external dependencies (standard library only)

## Key Takeaway

A Caesar cipher provides no real security. With only 25 possible keys, it is trivially broken by bruteforce. Frequency analysis can crack it with a single statistical observation. This project illustrates why modern systems rely on cryptographically strong algorithms rather than classical substitution ciphers.
