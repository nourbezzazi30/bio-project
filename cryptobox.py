#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
                          CRYPTOBOX CORE (v2.4)
           Enterprise Cryptographic Analysis & Operations Engine
=============================================================================
Suite cryptographique autonome et modulaire :
- Shift Cipher (Caesar) & Exhaustive Keyspace Search
- Monoalphabetic Permutation Engine
- Columnar Transposition Grid Matrix
- Polyalphabetic Stream Cipher (Vigenère with strict Unicode & token preservation)
- Autonomous Heuristic Cryptanalysis Lab (Periodicity & Frequency Profiling)
- Multi-Layer Cascaded Decryption Pipeline
- Enterprise Web Console & REST Engine
=============================================================================
"""

import sys
from cryptobox import (
    chiffrer_cesar,
    dechiffrer_cesar,
    brute_force_cesar,
    chiffrer_substitution,
    dechiffrer_substitution,
    chiffrer_transposition,
    dechiffrer_transposition,
    chiffrer_vigenere,
    dechiffrer_vigenere,
    casser_vigenere_longueur_connue,
    casser_vigenere_longueur_inconnue,
)

BANNER = r"""
   ______                  __        ____             
  / ____/______  ______  / /_____  / __ )____  _  __
 / /   / ___/ / / / __ \/ __/ __ \/ __  / __ \| |/_/
/ /___/ /  / /_/ / /_/ / /_/ /_/ / /_/ / /_/ />  <  
\____/_/   \__, / .___/\__/\____/_____/\____/_/|_|  
          /____/_/                                  
     CRYPTOBOX CORE // ENTERPRISE PLATFORM v2.4
====================================================
"""

def afficher_menu():
    print("\n" + "="*56)
    print("             CRYPTOBOX OPERATIONS CONSOLE")
    print("="*56)
    print(" [1] Shift Cipher (Caesar) & Keyspace Search")
    print(" [2] Monoalphabetic Substitution Permutation")
    print(" [3] Columnar Transposition Matrix Engine")
    print(" [4] Polyalphabetic Stream Engine (Vigenère)")
    print(" [5] Autonomous Cryptanalysis Lab (Periodicity & Frequencies)")
    print(" [6] Execute Multi-Stage Decryption Pipeline")
    print(" [7] Launch Web Platform Console (Browser)")
    print(" [0] Exit")
    print("="*56)

def menu_cesar():
    print("\n--- SHIFT CIPHER (CAESAR) ---")
    print("1. Encrypt")
    print("2. Decrypt")
    print("3. Exhaustive search (25 keys)")
    choix = input("Selection : ").strip()
    if choix == "1":
        msg = input("Input text : ")
        k = int(input("Shift parameter k (1-25) : "))
        res = chiffrer_cesar(msg, k)
        print(f"-> Output : {res}")
    elif choix == "2":
        msg = input("Ciphertext : ")
        k = int(input("Shift parameter k (1-25) : "))
        res = dechiffrer_cesar(msg, k)
        print(f"-> Output : {res}")
    elif choix == "3":
        msg = input("Ciphertext : ")
        cands = brute_force_cesar(msg)
        print("Keyspace evaluation matrix :")
        for k, text in cands.items():
            print(f"  k = {k:2d} : {text}")

def menu_substitution():
    print("\n--- MONOALPHABETIC SUBSTITUTION ---")
    print("1. Encrypt")
    print("2. Decrypt")
    choix = input("Selection : ").strip()
    msg = input("Input text : ")
    cle = input("26-letter substitution alphabet : ")
    try:
        if choix == "1":
            res = chiffrer_substitution(msg, cle)
            print(f"-> Output : {res}")
        elif choix == "2":
            res = dechiffrer_substitution(msg, cle)
            print(f"-> Output : {res}")
    except Exception as e:
        print(f"[ERROR] {e}")

def menu_transposition():
    print("\n--- COLUMNAR TRANSPOSITION MATRIX ---")
    print("1. Encrypt")
    print("2. Decrypt")
    choix = input("Selection : ").strip()
    msg = input("Input text : ")
    mot_cle = input("Keyword : ")
    try:
        if choix == "1":
            res = chiffrer_transposition(msg, mot_cle)
            print(f"-> Output : {res}")
        elif choix == "2":
            res = dechiffrer_transposition(msg, mot_cle)
            print(f"-> Output : {res}")
    except Exception as e:
        print(f"[ERROR] {e}")

def menu_vigenere():
    print("\n--- POLYALPHABETIC STREAM (VIGENÈRE) ---")
    print("1. Encrypt")
    print("2. Decrypt")
    choix = input("Selection : ").strip()
    msg = input("Input text : ")
    cle = input("Key : ")
    try:
        if choix == "1":
            res = chiffrer_vigenere(msg, cle)
            print(f"-> Output : {res}")
        elif choix == "2":
            res = dechiffrer_vigenere(msg, cle)
            print(f"-> Output : {res}")
    except Exception as e:
        print(f"[ERROR] {e}")

def menu_casseur():
    print("\n--- AUTONOMOUS CRYPTANALYSIS LAB ---")
    print("1. Fixed period mode (Known L)")
    print("2. Blind periodicity & frequency scanner (L = 2..10)")
    choix = input("Selection : ").strip()
    msg = input("Ciphertext stream : ")
    try:
        if choix == "1":
            L = int(input("Period length (L) : "))
            cle, dec = casser_vigenere_longueur_connue(msg, L)
            print(f"\n[+] Extracted Key : {cle}")
            print(f"[+] Decrypted text preview :\n{dec[:300]}...")
        elif choix == "2":
            L_opt, cle_opt, dec_opt, rapport = casser_vigenere_longueur_inconnue(msg, 2, 10)
            print("\nPeriodicity spectrum & lexical confidence score :")
            for L, (cand_key, score) in rapport.items():
                print(f"  L = {L:2d} | Key Candidate: {cand_key:10s} | Lexical score: {score:.4f}")
            print(f"\n[+] Optimal Period : L = {L_opt}")
            print(f"[+] Identified Key : {cle_opt}")
            print(f"[+] Decrypted text preview :\n{dec_opt[:300]}...")
    except Exception as e:
        print(f"[ERROR] {e}")

def lancer_interactif():
    print(BANNER)
    while True:
        afficher_menu()
        choix = input("Select an operation (0-7) : ").strip()
        if choix == "0":
            print("\nTerminating session. CryptoBox offline.\n")
            break
        elif choix == "1":
            menu_cesar()
        elif choix == "2":
            menu_substitution()
        elif choix == "3":
            menu_transposition()
        elif choix == "4":
            menu_vigenere()
        elif choix == "5":
            menu_casseur()
        elif choix == "6":
            import solve_all
            solve_all.resoudre_tout()
        elif choix == "7":
            import web_server
            web_server.demarrer_serveur_web()
        else:
            print("Invalid command. Please retry.")

def main():
    if len(sys.argv) > 1:
        if sys.argv[1] in ("--solve", "-s", "--solve-all", "solve"):
            import solve_all
            solve_all.resoudre_tout()
            return
        elif sys.argv[1] in ("--web", "-w", "web"):
            import web_server
            web_server.demarrer_serveur_web()
            return
        elif sys.argv[1] in ("--help", "-h"):
            print("Usage: python cryptobox.py [options]")
            print("  (no args)   : Interactive operations console")
            print("  --web       : Launch professional web workspace")
            print("  --solve     : Execute multi-stage pipeline and extract all keys/tokens")
            return
    lancer_interactif()

if __name__ == "__main__":
    main()
