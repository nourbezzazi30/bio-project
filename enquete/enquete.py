#!/usr/bin/env python3
"""
enquete.py - Comparaison d'empreintes digitales (TP Enquête BSD - Team 34)

Exemples d'utilisation :
    python enquete/enquete.py
    python enquete/enquete.py enquete/trace_team34.png enquete/suspects/
    python enquete/enquete.py trace.png dossier_empreintes/ --message "MESSAGE CHIFFRE"
"""

import argparse
import glob
import os
import sys

# Permet d'importer nos modules communs depuis la racine du dépôt (évite de dupliquer le code)
RACINE_PROJET = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if RACINE_PROJET not in sys.path:
    sys.path.insert(0, RACINE_PROJET)

from cryptobox.biometrie import (
    analyser_correspondance,
    charger_image_gris,
    extraire_cle_depuis_nom,
    score_empreinte,
)
from cryptobox.vigenere import dechiffrer_vigenere

DOSSIER_SCRIPT = os.path.dirname(os.path.abspath(__file__))
TRACE_DEFAUT = os.path.join(DOSSIER_SCRIPT, "trace_team34.png")
DOSSIER_DEFAUT = os.path.join(DOSSIER_SCRIPT, "suspects")

MESSAGE_TEAM34 = (
    "FDBVVD QRGLLCI : JR KUHQ DSWTW UM QSVIHYI\n"
    "UYZPLZ. AZWBCV KZZJRH : YVCD W NKHG KCS. YT\n"
    "FVLP CFI DYBTAUPXA."
)


def extraire_cle(nom_fichier):
    """Raccourci vers extraire_cle_depuis_nom() dans cryptobox/biometrie.py."""
    return extraire_cle_depuis_nom(nom_fichier)


def score(trace, empreinte):
    """Raccourci vers score_empreinte() dans cryptobox/biometrie.py."""
    return score_empreinte(trace, empreinte)


def main():
    parser = argparse.ArgumentParser(description="Comparaison d'empreintes digitales (TP Enquête)")
    parser.add_argument("trace", nargs="?", default=TRACE_DEFAUT, help="Chemin vers la trace PNG/JPG")
    parser.add_argument("dossier", nargs="?", default=DOSSIER_DEFAUT, help="Dossier contenant les empreintes")
    parser.add_argument("--seuil", type=float, default=0.60, help="Seuil de décision (défaut : 0.60)")
    parser.add_argument("--message", default=MESSAGE_TEAM34, help="Message Vigenère à déchiffrer si coupable trouvé")
    args = parser.parse_args()

    # Chargement de la trace (compatible accents / '·' sous Windows)
    try:
        trace = charger_image_gris(args.trace)
    except (FileNotFoundError, ValueError) as ex:
        print(ex)
        sys.exit(1)

    if not os.path.isdir(args.dossier):
        print(f"Dossier introuvable : '{args.dossier}'.")
        sys.exit(1)

    # Récupération de toutes les empreintes du dossier (y compris sous-dossiers)
    patterns = ["*.png", "*.jpg", "*.jpeg", "*.PNG", "*.JPG"]
    fichiers = []
    for p in patterns:
        fichiers.extend(glob.glob(os.path.join(args.dossier, p)))
        fichiers.extend(glob.glob(os.path.join(args.dossier, "**", p), recursive=True))
    fichiers = sorted(set(fichiers))

    if not fichiers:
        print(f"Aucune empreinte trouvée dans '{args.dossier}'.")
        sys.exit(1)

    resultats = []
    for f in fichiers:
        try:
            emp = charger_image_gris(f)
        except (FileNotFoundError, ValueError):
            continue
        s, angle, _, _ = analyser_correspondance(trace, emp)
        cle = extraire_cle(f)
        resultats.append((s, angle, cle, os.path.basename(f)))

    if not resultats:
        print("Aucune image exploitable trouvée.")
        sys.exit(1)

    # Tri décroissant par score
    resultats.sort(reverse=True, key=lambda x: x[0])

    print(f"Analyse de {len(resultats)} empreinte(s) | Seuil : {args.seuil:.2f}")
    print("=" * 68)
    print(f"{'Rang':>4}  {'Score':>7}  {'Angle':>6}  {'Clé':<12}  Fichier")
    print("-" * 68)
    for rang, (s, angle, cle, nom_fichier) in enumerate(resultats, start=1):
        print(f"{rang:4d}  {s:7.4f}  {angle:+5d}°  {cle:<12}  {nom_fichier}")

    meilleur_score, meilleur_angle, meilleure_cle, meilleur_fichier = resultats[0]

    print("\n" + "=" * 68)
    # Si aucun score ne dépasse le seuil (0.60), piège du faux doigt -> INCONNU
    if meilleur_score > args.seuil:
        print(f"Coupable trouvé : {meilleur_fichier} (clé = {meilleure_cle}, score = {meilleur_score:.4f}, angle = {meilleur_angle:+d}°)")
        if args.message.strip():
            texte_clair = dechiffrer_vigenere(args.message, meilleure_cle)
            print(f"Message déchiffré :\n{texte_clair}")
    else:
        print(f"Meilleur score : {meilleur_score:.4f} ({meilleure_cle}, {meilleur_angle:+d}°)")
        print(f"Aucun score > {args.seuil:.2f} : piège du faux doigt -> réponse = INCONNU")


if __name__ == "__main__":
    main()
