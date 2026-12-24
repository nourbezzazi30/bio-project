#!/usr/bin/env python3
"""
enquete.py - Comparaison d'empreintes digitales (TP Enquête BSD)
Usage :
    python enquete.py trace.png dossier_empreintes/
"""

import cv2
import os
import sys
import glob

def score(trace, empreinte):
    """Calcule le meilleur score de corrélation entre la trace et une empreinte."""
    t = cv2.resize(trace, None, fx=0.5, fy=0.5)
    e = cv2.resize(empreinte, None, fx=0.5, fy=0.5)
    h, w = t.shape
    meilleur = -1.0

    for angle in range(-60, 61, 3):
        M = cv2.getRotationMatrix2D((w / 2, h / 2), angle, 1)
        r = cv2.warpAffine(t, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
        centre = r[h // 4 : 3 * h // 4, w // 4 : 3 * w // 4]
        res = cv2.matchTemplate(e, centre, cv2.TM_CCOEFF_NORMED)
        meilleur = max(meilleur, float(res.max()))

    return meilleur


def main():
    if len(sys.argv) != 3:
        print("Usage : python enquete.py <trace.png> <dossier_empreintes/>")
        sys.exit(1)

    trace_path = sys.argv[1]
    dossier = sys.argv[2]

    # Chargement de la trace
    trace = cv2.imread(trace_path, 0)
    if trace is None:
        print(f"Erreur : impossible de lire la trace '{trace_path}'")
        sys.exit(1)

    # Récupération de toutes les empreintes
    patterns = ["*.png", "*.jpg", "*.jpeg", "*.PNG", "*.JPG"]
    fichiers = []
    for p in patterns:
        fichiers.extend(glob.glob(os.path.join(dossier, p)))
        fichiers.extend(glob.glob(os.path.join(dossier, "**", p), recursive=True))

    fichiers = sorted(set(fichiers))

    if not fichiers:
        print(f"Aucune empreinte trouvée dans '{dossier}'")
        sys.exit(1)

    print(f"{'Score':>7}  {'Clé':<15}  Fichier")
    print("-" * 50)

    resultats = []
    for f in fichiers:
        emp = cv2.imread(f, 0)
        if emp is None:
            continue
        s = score(trace, emp)
        nom = os.path.splitext(os.path.basename(f))[0]
        resultats.append((s, nom, f))
        print(f"{s:7.3f}  {nom:<15}  {os.path.basename(f)}")

    # Tri décroissant
    resultats.sort(reverse=True, key=lambda x: x[0])

    print("\n" + "=" * 50)
    print("TOP 10 :")
    for s, nom, _ in resultats[:10]:
        print(f"  {s:.3f}  →  {nom}")

    meilleur_score = resultats[0][0] if resultats else 0
    seuil = 0.60

    print("\n" + "=" * 50)
    if meilleur_score > seuil:
        coupable = resultats[0][1]
        print(f"Coupable trouvé : {coupable} (score = {meilleur_score:.3f})")
        print(f"→ Utilise la clé « {coupable} » pour déchiffrer le message Vigenère.")
    else:
        print(f"Aucun score > {seuil} : réponse = INCONNU")


if __name__ == "__main__":
    main()
