#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
cryptobox.py - Point d'entrée du projet CryptoBox (Bezzazi & Makhloufi).
Permet de lancer :
- le menu interactif dans le terminal (sans argument)
- l'interface Web locale (--web)
- le script de résolution des challenges (--solve)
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
    fabriquer_cles,
    chiffrer_nombre_rsa,
    dechiffrer_nombre_rsa,
    chiffrer_mot_rsa,
    dechiffrer_mot_rsa,
    casser_et_dechiffrer_rsa,
    sha256_texte,
    sha256_fichier,
    comparer_fichiers,
    retrouver_mot_de_passe_4_lettres,
    mener_enquete_tp4,
)

BANNER = r"""
   ______                  __        ____             
  / ____/______  ______  / /_____  / __ )____  _  __
 / /   / ___/ / / / __ \/ __/ __ \/ __  / __ \| |/_/
/ /___/ /  / /_/ / /_/ / /_/ /_/ / /_/ / /_/ />  <  
\____/_/   \__, / .___/\__/\____/_____/\____/_/|_|  
          /____/_/                                  
============================================================
 BEZZAZI & MAKHLOUFI — CryptoBox
============================================================
"""

# Affiche le menu principal du terminal
def afficher_menu():
    print("\n" + "="*62)
    print("              BEZZAZI & MAKHLOUFI — CRYPTOBOX")
    print("="*62)
    print(" [1] Chiffre de César & Force brute (25 clés)")
    print(" [2] Substitution monoalphabétique")
    print(" [3] Transposition par colonnes")
    print(" [4] Chiffre de Vigenère")
    print(" [5] Casseur automatique de Vigenère")
    print(" [6] RSA jouet (Clés, Chiffrer/Déchiffrer, Casser RSA)")
    print(" [7] Empreintes SHA-256 (Texte, Fichier, Comparaison, Force brute)")
    print(" [8] Biométrie · Comparaison d'empreintes & Enquête")
    print(" [9] Résolution complète des challenges")
    print(" [10] Lancer la plateforme Web (Navigateur)")
    print(" [0] Quitter")
    print("="*62)

# Sous-menu César : chiffrer, déchiffrer ou tester les 25 décalages possibles
def menu_cesar():
    print("\n--- CHIFFRE DE CÉSAR ---")
    print("1. Chiffrer")
    print("2. Déchiffrer")
    print("3. Force brute (25 clés)")
    choix = input("Choix : ").strip()
    if choix == "1":
        msg = input("Message : ")
        k = int(input("Décalage k (1-25) : "))
        print(f"-> Résultat : {chiffrer_cesar(msg, k)}")
    elif choix == "2":
        msg = input("Message chiffré : ")
        k = int(input("Décalage k (1-25) : "))
        print(f"-> Résultat : {dechiffrer_cesar(msg, k)}")
    elif choix == "3":
        msg = input("Message chiffré : ")
        for k, text in brute_force_cesar(msg).items():
            print(f"  k = {k:2d} : {text}")

# Sous-menu Substitution (clé de 26 lettres sans doublon)
def menu_substitution():
    print("\n--- SUBSTITUTION MONOALPHABÉTIQUE ---")
    print("1. Chiffrer")
    print("2. Déchiffrer")
    choix = input("Choix : ").strip()
    msg = input("Message : ")
    cle = input("Clé (26 lettres) : ")
    try:
        res = chiffrer_substitution(msg, cle) if choix == "1" else dechiffrer_substitution(msg, cle)
        print(f"-> Résultat : {res}")
    except Exception as e:
        print(f"[ERREUR] {e}")

# Sous-menu Transposition par colonnes (complète avec des X si besoin)
def menu_transposition():
    print("\n--- TRANSPOSITION PAR COLONNES ---")
    print("1. Chiffrer")
    print("2. Déchiffrer")
    choix = input("Choix : ").strip()
    msg = input("Message : ")
    mot_cle = input("Mot-clé : ")
    try:
        res = chiffrer_transposition(msg, mot_cle) if choix == "1" else dechiffrer_transposition(msg, mot_cle)
        print(f"-> Résultat : {res}")
    except Exception as e:
        print(f"[ERREUR] {e}")

# Sous-menu Vigenère (garde espaces/chiffres/ponctuation et gère œ -> OE)
def menu_vigenere():
    print("\n--- CHIFFRE DE VIGENÈRE ---")
    print("1. Chiffrer")
    print("2. Déchiffrer")
    choix = input("Choix : ").strip()
    msg = input("Message : ")
    cle = input("Clé : ")
    try:
        res = chiffrer_vigenere(msg, cle) if choix == "1" else dechiffrer_vigenere(msg, cle)
        print(f"-> Résultat : {res}")
    except Exception as e:
        print(f"[ERREUR] {e}")

# Sous-menu casseur automatique de Vigenère (L connu ou cherché entre 2 et 10)
def menu_casseur():
    print("\n--- CASSEUR DE VIGENÈRE ---")
    print("1. Longueur de clé L connue")
    print("2. Longueur inconnue (L = 2 à 10)")
    choix = input("Choix : ").strip()
    msg = input("Texte chiffré : ")
    try:
        if choix == "1":
            L = int(input("Longueur L : "))
            cle, dec = casser_vigenere_longueur_connue(msg, L)
            print(f"\n[+] Clé retrouvée : {cle}")
            print(f"[+] Aperçu du texte déchiffré :\n{dec[:300]}...")
        elif choix == "2":
            L_opt, cle_opt, dec_opt, rapport = casser_vigenere_longueur_inconnue(msg, 2, 10)
            print("\nScore de lisibilité par longueur :")
            for L, (cand_key, score) in rapport.items():
                print(f"  L = {L:2d} | Clé = {cand_key:10s} | Mots courants = {score*100:.1f}%")
            print(f"\n[+] Longueur retenue : L = {L_opt}")
            print(f"[+] Clé identifiée   : {cle_opt}")
            print(f"[+] Aperçu du texte déchiffré :\n{dec_opt[:300]}...")
    except Exception as e:
        print(f"[ERREUR] {e}")

# Sous-menu RSA jouet (tout est calculé à la main, sans pow())
def menu_rsa():
    print("\n--- RSA JOUET (CODÉ À LA MAIN) ---")
    print("1. Fabriquer les clés (p, q, e)")
    print("2. Chiffrer un nombre")
    print("3. Déchiffrer un nombre")
    print("4. Chiffrer un mot (A=0 .. Z=25)")
    print("5. Déchiffrer une suite de nombres -> mot")
    print("6. Casser RSA (trouver p, q, d à partir de n, e et déchiffrer)")
    choix = input("Choix : ").strip()
    try:
        if choix == "1":
            p = int(input("p : "))
            q = int(input("q : "))
            e = int(input("e : "))
            n, phi, d = fabriquer_cles(p, q, e)
            print(f"-> n = {n}, φ = {phi}, d = {d}")
            print(f"-> Clé publique : (n={n}, e={e}) | Clé privée : (n={n}, d={d})")
        elif choix == "2":
            m = int(input("Nombre m : "))
            e = int(input("e : "))
            n = int(input("n : "))
            print(f"-> Chiffré : {chiffrer_nombre_rsa(m, e, n)}")
        elif choix == "3":
            c = int(input("Nombre chiffré c : "))
            d = int(input("d : "))
            n = int(input("n : "))
            print(f"-> Déchiffré : {dechiffrer_nombre_rsa(c, d, n)}")
        elif choix == "4":
            mot = input("Mot : ")
            e = int(input("e : "))
            n = int(input("n : "))
            res = chiffrer_mot_rsa(mot, e, n)
            print(f"-> Nombres chiffrés : {' '.join(str(x) for x in res)}")
        elif choix == "5":
            nums = input("Suite de nombres (séparés par des espaces) : ")
            d = int(input("d : "))
            n = int(input("n : "))
            print(f"-> Mot déchiffré : {dechiffrer_mot_rsa(nums, d, n)}")
        elif choix == "6":
            nums = input("Suite de nombres (séparés par des espaces) : ")
            n = int(input("n (public) : "))
            e = int(input("e (public) : "))
            p, q, phi, d, mot = casser_et_dechiffrer_rsa(nums, n, e)
            print(f"-> Facteurs : p = {p}, q = {q}, φ = {phi}, d = {d}")
            print(f"-> Mot déchiffré : {mot}")
    except Exception as ex:
        print(f"[ERREUR] {ex}")

# Sous-menu SHA-256 : hachage texte/fichier, comparaison et force brute 4 lettres
def menu_sha256():
    print("\n--- EMPREINTES SHA-256 ---")
    print("1. Empreinte SHA-256 d'un texte")
    print("2. Empreinte SHA-256 d'un fichier")
    print("3. Comparer deux fichiers (identiques ou modifiés)")
    print("4. Retrouver un mot de passe de 4 lettres majuscules (AAAA..ZZZZ)")
    choix = input("Choix : ").strip()
    try:
        if choix == "1":
            txt = input("Texte : ")
            print(f"-> SHA-256 : {sha256_texte(txt)}")
        elif choix == "2":
            chemin = input("Chemin du fichier : ").strip()
            print(f"-> SHA-256 : {sha256_fichier(chemin)}")
        elif choix == "3":
            f1 = input("Chemin du 1er fichier : ").strip()
            f2 = input("Chemin du 2e fichier : ").strip()
            identiques, h1, h2 = comparer_fichiers(f1, f2)
            print(f"Fichier 1 : {h1}")
            print(f"Fichier 2 : {h2}")
            print("-> Verdict : FICHIERS IDENTIQUES" if identiques else "-> Verdict : FICHIERS MODIFIÉS")
        elif choix == "4":
            cible = input("Empreinte SHA-256 cible (64 hex) : ").strip()
            mdp = retrouver_mot_de_passe_4_lettres(cible)
            if mdp:
                print(f"-> Mot de passe retrouvé : {mdp}")
            else:
                print("-> Aucun mot de passe de 4 lettres majuscules ne correspond.")
    except FileNotFoundError as ex:
        print(ex)
    except Exception as ex:
        print(f"[ERREUR] {ex}")

# Sous-menu Biométrie (TP 4) : compare une trace avec un dossier d'empreintes
def menu_biometrie():
    print("\n--- BIOMÉTRIE : EMPREINTES DIGITALES & ENQUÊTE ---")
    chemin_trace = input("Chemin de l'image trace (ex: enquete/trace_team34.png) : ").strip()
    dossier = input("Dossier des suspects (ex: enquete/suspects) : ").strip()
    seuil_str = input("Seuil de similarité (Entrée pour 0.60) : ").strip()
    seuil = float(seuil_str) if seuil_str else 0.60
    msg = input("Message Vigenère à déchiffrer si coupable trouvé (optionnel) : ").strip()
    try:
        analyse = mener_enquete_tp4(chemin_trace, dossier, msg, seuil=seuil)
        print("\nScores calculés (ordre décroissant) :")
        for item in analyse["resultats"]:
            etat = "COUPABLE" if item["est_coupable"] else "non"
            print(f"  {item['fichier']:28s} | Clé: {item['cle']:10s} | Score: {item['score']:.4f} | {etat}")
        if analyse["coupable_trouve"]:
            m = analyse["meilleur"]
            print(f"\n[+] Coupable : {m['fichier']} (clé {m['cle']}, score {m['score']:.4f})")
            if msg:
                print(f"[+] Message déchiffré : {analyse['message_dechiffre']}")
        else:
            print("\n[-] Aucun score > seuil : INCONNU")
    except FileNotFoundError as ex:
        print(ex)
    except Exception as ex:
        print(f"[ERREUR] {ex}")

# Boucle principale du mode terminal
def lancer_interactif():
    print(BANNER)
    while True:
        afficher_menu()
        choix = input("Sélectionnez une option (0-10) : ").strip()
        if choix == "0":
            print("\nFermeture de CryptoBox (Bezzazi & Makhloufi).\n")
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
            menu_rsa()
        elif choix == "7":
            menu_sha256()
        elif choix == "8":
            menu_biometrie()
        elif choix == "9":
            import solve_all
            solve_all.resoudre_tout()
        elif choix == "10":
            import web_server
            web_server.demarrer_serveur_web()
        else:
            print("Choix invalide, veuillez réessayer.")

# On gère les options rapides (--web, --solve, --help) sinon on ouvre le menu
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
            print("  (sans option) : Menu interactif en ligne de commande")
            print("  --web         : Lance l'interface Web dans le navigateur")
            print("  --solve       : Résout tous les challenges dans le terminal")
            return
    lancer_interactif()

if __name__ == "__main__":
    main()
