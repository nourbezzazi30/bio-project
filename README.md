# CryptoBox Core // Cryptographic Operations & Cryptanalysis Platform

> **Enterprise Cryptographic Suite (v2.4)**  
> Autonomous, dependency-free cryptosystem suite and automated cryptanalysis engine implementing classical and cascaded multi-layer primitives, frequency distribution profiling, and blind periodicity estimation.

---

## 🏛️ System Overview

**CryptoBox Core** is an enterprise-grade cryptographic analysis engine designed to inspect, execute, and break classical cryptosystems through rigorous mathematical and statistical methods. It requires zero third-party packages, running strictly on the Python standard runtime (`unicodedata`, `collections`, `sys`, `unittest`, `http.server`).

The platform provides dual operational interfaces:
1. **Interactive Web Operations Console** (`localhost:8000`): A high-density dark operational workstation featuring live pipeline tracing, period resonance spectrum visualizations, and real-time execution telemetry.
2. **CLI Operations Console**: A command-line terminal environment for batch processing, automated scripting, and regression testing.

---

## ⚙️ Architecture & Repository Structure

```text
BIOMETRIE/
├── cryptobox/                  # Core Cryptographic Library
│   ├── __init__.py             # Package exports & public API
│   ├── cesar.py                # Shift cipher & exhaustive keyspace exhaustion
│   ├── substitution.py         # Bijective monoalphabetic permutation mapping
│   ├── transposition.py        # Columnar grid transposition & rectangular matrix
│   ├── vigenere.py             # Polyalphabetic stream with Unicode NFKD & delimiter preservation
│   ├── casseur.py              # Statistical frequency resonance & spectral periodicity scanner
│   └── utils.py                # Canonical Unicode decomposition and token sanitization
├── web/                        # High-Density Web Console
│   └── index.html              # Monochromatic workstation UI (HTML5, CSS3, ES6)
├── web_server.py               # Embedded REST engine & local HTTP microservice
├── cryptobox.py                # Primary operations CLI & web console launcher
├── solve_all.py                # Automated multi-case extraction & telemetry script
├── test_cryptobox.py           # Automated test vectors and regression suite
└── README.md                   # Technical system documentation
```

---

## 🚀 Deployment & Operations

### 1. Launching the Web Operations Console (Recommended)
```bash
python cryptobox.py --web
# or directly:
python web_server.py
```
*Initializes the local HTTP server on port 8000 and automatically opens the browser console.*

### 2. Launching the CLI Operations Console
```bash
python cryptobox.py
```

### 3. Automated Decryption Pipeline & Token Extraction
To execute all cascaded pipeline stages and extract all active tokens:
```bash
python solve_all.py
# or via flag:
python cryptobox.py --solve
```

### 4. Regression & Test Vector Validation
```bash
python -m unittest test_cryptobox.py -v
```

---

## 🔬 Core Algorithms & Specifications

### 1. Shift Cipher (Caesar) & Exhaustive Keyspace Search
- **Mathematical Specification**:
  $$C_i = (M_i + k) \pmod{26}$$
  $$M_i = (C_i - k) \pmod{26}$$
  where $A=0, \dots, Z=25$.
- **Exhaustive Derivation**: Iterates across the complete shift space $k \in [1, 25]$.

### 2. Monoalphabetic Substitution Permutation
- **Specification**: A bijective permutation map $\sigma: \Sigma \to \Sigma$ defined over $|\Sigma| = 26$.
- **Inversion**: Constructs reciprocal mapping $\sigma^{-1}$ ensuring strict injectivity and surjectivity.

### 3. Columnar Transposition Matrix
- **Matrix Formulation**: Plaintext $M$ is written horizontally across a matrix of width $K = |\text{key}|$. Trailing voids are padded with standard delimiter character `'X'`.
- **Column Order**: Columns are read vertically according to the lexicographic permutation order of the keyword characters (stable sorting preserves left-to-right precedence for identical characters).
- **Matrix Inversion**: Dimensions $R = N / K$ are computed from ciphertext length $N$. Blocks of length $R$ are mapped back to their canonical column indices, and the grid is read horizontally.

### 4. Polyalphabetic Stream Cipher (Vigenère)
- **Token Preservation**: Spaces, punctuation marks, digits, and control characters remain untouched.
- **Selective Vector Shift**: Key pointer advances strictly upon encountering alphabetic characters.
- **Unicode Normalization**: Accented graphemes are normalized through Unicode Canonical Decomposition (NFKD) and mapped to basic Latin characters before processing.

### 5. Autonomous Cryptanalysis & Heuristics
- **Statistical Frequency Resonance**: Given period $L$, the ciphertext stream is partitioned into $L$ decoupled sub-streams. For each sub-stream $j$, the argmax frequency character $C_{\max}$ is mapped to the standard language frequency peak `'E'` ($17.1\%$):
  $$k_j = (C_{\max} - 'E') \pmod{26}$$
- **Spectral Periodicity Scanner ($L \in [2, 10]$)**: For unknown periods, the engine scans $L \in [2, 10]$ and evaluates each candidate plaintext against a French linguistic vocabulary profile ($\approx 30$ high-frequency grammatical markers). The optimal period is defined as the minimal $L$ producing a linguistic resonance score above the acceptance threshold ($> 8\%$).

---

## 🎯 Case Analysis & Token Extraction

| Case Identifier | Scenario Description | Parameters / Cryptosystem | Plaintext / State | Extracted Token |
| :--- | :--- | :--- | :--- | :--- |
| **Case Intercept 01** | Multi-Layer Cascaded Intercept | Transposition (`PLUIE`) &rarr; Substitution (`QVPO...`) &rarr; Shift ($k=10$) | `VAGABONDKK` | **`BSD{VAGABOND}`** |
| **Case Intercept 02** | Polyalphabetic Stream Decryption | Vigenère (Known Key: `SFMYUHWKCP`) | `SVOZHZJV` | **`BSD{SVOZHZJV}`** |
| **Case Intercept 03** | Autonomous Frequency Key Recovery | Known Period $L=6$ &rarr; Frequency argmax | Plaintext French Text | **`BSD{TAPGNW}`** |
| **Case Intercept 04** | Blind Periodicity Spectral Recovery | Unknown Period &rarr; Optimal Resonance $L=8$ | Plaintext French Text | **`BSD{PCFQEGAD}`** |

---

## 🧪 Verification Matrix & Regression Suite

All cryptosystems and extraction modules are verified through automated unit tests in `test_cryptobox.py`:
```text
test_cesar_exemple_sujet (test_cryptobox.TestCryptoBox) ... ok
test_substitution_exemple_sujet (test_cryptobox.TestCryptoBox) ... ok
test_tp1_challenge_binome_34 (test_cryptobox.TestCryptoBox) ... ok
test_tp2_challenge_1_vigenere (test_cryptobox.TestCryptoBox) ... ok
test_tp2_challenge_2_casseur (test_cryptobox.TestCryptoBox) ... ok
test_tp2_challenge_3_bonus (test_cryptobox.TestCryptoBox) ... ok
test_transposition_exemple_sujet (test_cryptobox.TestCryptoBox) ... ok
test_vigenere_exemples_sujet (test_cryptobox.TestCryptoBox) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.019s

OK
```
