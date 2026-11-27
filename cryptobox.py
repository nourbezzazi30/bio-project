#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
                          PROJET CRYPTOBOX
                   TP 1 (Brique 1) & TP 2 (Brique 2)
                         Groupe / Binôme 34
=============================================================================
Outil cryptographique pédagogique autonome (sans bibliothèque externe).
Permet de chiffrer, déchiffrer, casser par force brute et analyser :
- César
- Substitution monoalphabétique
- Transposition par colonnes
- Vigenère (conventions TP2)
- Casseur automatique de Vigenère (longueur connue ou automatique 2 à 10)
- Interface Web moderne & API intégrée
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
  ____                  _         ____            
 / ___|_ __ _   _ _ __ | |_ ___  | __ )  _____  __
| |   | '__| | | | '_ \| __/ _ \ |  _ \ / _ \ \/ /
| |___| |  | |_| | |_) | || (_) || |_) | (_) >  < 
 \____|_|   \__, | .__/ \__\___/ |____/ \___/_/\_\
            |___/|_|                              
         Brique 1 & 2 · Binôme 34 (BSD)
==================================================
"""

def afficher_menu():
    print("\n" + "="*50)
    print("                    MENU PRINCIPAL")
    print("="*50)
    print(" [1] Chiffre de César (Chiffrer / Déchiffrer / Brute-force)")
    print(" [2] Chiffre par Substitution (Chiffrer / Déchiffrer)")
    print(" [3] Transposition par colonnes (Chiffrer / Déchiffrer)")
    print(" [4] Chiffre de Vigenère (Chiffrer / Déchiffrer)")
    print(" [5] Casseur de Vigenère (Longueur connue / Recherche 2-10)")
    print(" [6] Démonstration & Résolution complète des Challenges (Binôme 34)")
    print(" [7] Lancer l'Application Web Moderne (Navigateur)")
    print(" [0] Quitter")
    print("="*50)

def menu_cesar():
    print("\n--- CHIFFRE DE CÉSAR ---")
    print("1. Chiffrer")
    print("2. Déchiffrer")
    print("3. Force brute (25 clés)")
    choix = input("Votre choix : ").strip()
    if choix == "1":
        msg = input("Message : ")
        k = int(input("Décalage k (1-25) : "))
        res = chiffrer_cesar(msg, k)
        print(f"-> Résultat : {res}")
    elif choix == "2":
        msg = input("Message chiffré : ")
        k = int(input("Décalage k (1-25) : "))
        res = dechiffrer_cesar(msg, k)
        print(f"-> Résultat : {res}")
    elif choix == "3":
        msg = input("Message chiffré : ")
        cands = brute_force_cesar(msg)
        print("Résultats des 25 décalages :")
        for k, text in cands.items():
            print(f"  k = {k:2d} : {text}")

def menu_substitution():
    print("\n--- CHIFFRE PAR SUBSTITUTION ---")
    print("1. Chiffrer")
    print("2. Déchiffrer")
    choix = input("Votre choix : ").strip()
    msg = input("Message : ")
    cle = input("Clé (alphabet de 26 lettres) : ")
    try:
        if choix == "1":
            res = chiffrer_substitution(msg, cle)
            print(f"-> Résultat : {res}")
        elif choix == "2":
            res = dechiffrer_substitution(msg, cle)
            print(f"-> Résultat : {res}")
    except Exception as e:
        print(f"[ERREUR] {e}")

def menu_transposition():
    print("\n--- TRANSPOSITION PAR COLONNES ---")
    print("1. Chiffrer")
    print("2. Déchiffrer")
    choix = input("Votre choix : ").strip()
    msg = input("Message : ")
    mot_cle = input("Mot-clé : ")
    try:
        if choix == "1":
            res = chiffrer_transposition(msg, mot_cle)
            print(f"-> Résultat : {res}")
        elif choix == "2":
            res = dechiffrer_transposition(msg, mot_cle)
            print(f"-> Résultat : {res}")
    except Exception as e:
        print(f"[ERREUR] {e}")

def menu_vigenere():
    print("\n--- CHIFFRE DE VIGENÈRE ---")
    print("1. Chiffrer")
    print("2. Déchiffrer")
    choix = input("Votre choix : ").strip()
    msg = input("Message : ")
    cle = input("Clé : ")
    try:
        if choix == "1":
            res = chiffrer_vigenere(msg, cle)
            print(f"-> Résultat : {res}")
        elif choix == "2":
            res = dechiffrer_vigenere(msg, cle)
            print(f"-> Résultat : {res}")
    except Exception as e:
        print(f"[ERREUR] {e}")

def menu_casseur():
    print("\n--- CASSEUR DE VIGENÈRE ---")
    print("1. Longueur de clé L connue")
    print("2. Longueur inconnue (Test automatique L = 2 à 10)")
    choix = input("Votre choix : ").strip()
    msg = input("Texte chiffré : ")
    try:
        if choix == "1":
            L = int(input("Longueur L : "))
            cle, dec = casser_vigenere_longueur_connue(msg, L)
            print(f"\n[+] Clé retrouvée : {cle}")
            print(f"[+] Aperçu du texte déchiffré :\n{dec[:300]}...")
        elif choix == "2":
            L_opt, cle_opt, dec_opt, rapport = casser_vigenere_longueur_inconnue(msg, 2, 10)
            print("\nRapport d'analyse pour chaque longueur L (2 à 10) :")
            for L, (cand_key, score) in rapport.items():
                print(f"  L = {L:2d} | Clé = {cand_key:10s} | Score lisibilité = {score:.4f}")
            print(f"\n[+] Longueur retenue : L = {L_opt}")
            print(f"[+] Clé identifiée   : {cle_opt}")
            print(f"[+] Aperçu du texte déchiffré :\n{dec_opt[:300]}...")
    except Exception as e:
        print(f"[ERREUR] {e}")

def lancer_interactif():
    print(BANNER)
    while True:
        afficher_menu()
        choix = input("Entrez votre choix (0-7) : ").strip()
        if choix == "0":
            print("\nFermeture de CryptoBox. Au revoir !\n")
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
            print("Choix invalide, veuillez réessayer.")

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
            print("  Sans option : Lance le menu interactif terminal")
            print("  --web       : Démarre le serveur et ouvre l'interface Web moderne")
            print("  --solve     : Résout et affiche tous les challenges des TP 1 et TP 2")
            return
    lancer_interactif()

if __name__ == "__main__":
    main()
