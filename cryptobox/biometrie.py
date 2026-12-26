import os
import re
from typing import Any, Dict, List, Optional, Tuple
import cv2
import numpy as np

from .vigenere import dechiffrer_vigenere

EXTENSIONS_IMAGES = (".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff", ".webp")


def charger_image_gris(chemin: str) -> np.ndarray:
    """Charge une image en niveaux de gris (gère les accents/symboles dans le chemin sous Windows)."""
    if not os.path.isfile(chemin):
        raise FileNotFoundError(f"Fichier introuvable : '{chemin}'.")
    # Astuce Windows : cv2.imread échoue si le chemin contient '·' ou des accents,
    # donc on lit les octets avec numpy puis on décode avec OpenCV
    donnees = np.fromfile(chemin, dtype=np.uint8)
    img = cv2.imdecode(donnees, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise ValueError(f"Impossible de lire l'image '{chemin}'.")
    return img


def sauvegarder_image(chemin: str, img: np.ndarray) -> None:
    """Enregistre une image en gérant aussi les chemins Unicode sous Windows."""
    ext = os.path.splitext(chemin)[1] or ".png"
    ok, buf = cv2.imencode(ext, img)
    if not ok:
        raise ValueError(f"Impossible d'encoder l'image '{chemin}'.")
    buf.tofile(chemin)


def decoder_image_octets_gris(donnees: bytes) -> np.ndarray:
    """Décode une image envoyée en octets (utile pour l'upload depuis le navigateur)."""
    arr = np.frombuffer(donnees, dtype=np.uint8)
    img = cv2.imdecode(arr, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise ValueError("Impossible de décoder l'image fournie.")
    return img


def analyser_correspondance(
    trace: np.ndarray, empreinte: np.ndarray
) -> Tuple[float, int, Tuple[int, int], Tuple[int, int]]:
    """
    Compare une trace partielle à une empreinte complète (méthode du TP 4).
    Renvoie (meilleur_score, meilleur_angle, position_en_echelle_reduite, taille_centre).
    """
    # Réduction à 50 % pour aller plus vite tout en gardant les crêtes lisibles
    t = cv2.resize(trace, None, fx=0.5, fy=0.5)
    e = cv2.resize(empreinte, None, fx=0.5, fy=0.5)
    h, w = t.shape

    meilleur = -1.0
    meilleur_angle = 0
    meilleur_loc = (0, 0)
    centre_h = (3 * h // 4) - (h // 4)
    centre_w = (3 * w // 4) - (w // 4)

    # matchTemplate plante si la zone recherchée est plus grande que l'empreinte
    if e.shape[0] < centre_h or e.shape[1] < centre_w:
        return -1.0, 0, (0, 0), (centre_w, centre_h)

    # On teste la trace tournée de -60° à +60° par pas de 3°
    for angle in range(-60, 61, 3):
        M = cv2.getRotationMatrix2D((w / 2, h / 2), angle, 1)
        r = cv2.warpAffine(t, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
        # On ne garde que le centre : le fond gris de la clé USB fausserait le score
        centre = r[h // 4 : 3 * h // 4, w // 4 : 3 * w // 4]
        res = cv2.matchTemplate(e, centre, cv2.TM_CCOEFF_NORMED)
        _, max_val, _, max_loc = cv2.minMaxLoc(res)
        if max_val > meilleur:
            meilleur = float(max_val)
            meilleur_angle = angle
            meilleur_loc = (int(max_loc[0]), int(max_loc[1]))

    return meilleur, meilleur_angle, meilleur_loc, (centre_w, centre_h)


def score_empreinte(trace: np.ndarray, empreinte: np.ndarray) -> float:
    """Raccourci qui renvoie seulement le meilleur score de similarité."""
    meilleur, _, _, _ = analyser_correspondance(trace, empreinte)
    return meilleur


def extraire_cle_depuis_nom(nom_fichier: str) -> str:
    """Récupère la clé en fin de nom de fichier (ex: 'Team35_ORCHIDEE.png' -> 'ORCHIDEE')."""
    base = os.path.splitext(os.path.basename(nom_fichier))[0]
    morceaux = [m for m in re.split(r"[_\-\s·]+", base) if m]
    if not morceaux:
        return base.upper()
    return morceaux[-1].upper()


def annoter_empreinte(
    empreinte_gris: np.ndarray,
    score: float,
    angle: int,
    loc_reduit: Tuple[int, int],
    taille_centre_reduit: Tuple[int, int],
    label: str = "ZONE DETECTEE",
) -> np.ndarray:
    """Encadre sur l'empreinte du coupable la zone où la trace a été retrouvée."""
    vis = cv2.cvtColor(empreinte_gris, cv2.COLOR_GRAY2BGR)
    # On multiplie par 2 pour revenir aux coordonnées de l'image de départ (avant resize 0.5)
    x = loc_reduit[0] * 2
    y = loc_reduit[1] * 2
    cw = taille_centre_reduit[0] * 2
    ch = taille_centre_reduit[1] * 2

    cv2.rectangle(vis, (x, y), (x + cw, y + ch), (0, 220, 120), 3)
    texte = f"{label} | score={score:.3f} | angle={angle} deg"
    y_txt = max(24, y - 10)
    cv2.rectangle(vis, (x, y_txt - 18), (min(vis.shape[1], x + 310), y_txt + 6), (10, 20, 35), -1)
    cv2.putText(
        vis,
        texte,
        (x + 4, y_txt),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (0, 240, 255),
        1,
        cv2.LINE_AA,
    )
    return vis


def comparer_dossier_suspects(
    chemin_trace: str,
    dossier_suspects: str,
    seuil: float = 0.60,
    cles_personnalisees: Optional[Dict[str, str]] = None,
) -> Dict[str, Any]:
    """Compare une trace à toutes les images d'un dossier et trie les scores du plus grand au plus petit."""
    if not os.path.isdir(dossier_suspects):
        raise FileNotFoundError(f"Dossier de suspects introuvable : '{dossier_suspects}'.")

    trace = charger_image_gris(chemin_trace)
    fichiers = sorted(
        f for f in os.listdir(dossier_suspects) if f.lower().endswith(EXTENSIONS_IMAGES)
    )
    if not fichiers:
        raise ValueError(f"Aucune image d'empreinte trouvée dans '{dossier_suspects}'.")

    resultats: List[Dict[str, Any]] = []
    for nom in fichiers:
        chemin = os.path.join(dossier_suspects, nom)
        emp = charger_image_gris(chemin)
        sc, angle, loc, taille = analyser_correspondance(trace, emp)
        cle = (
            cles_personnalisees.get(nom)
            if cles_personnalisees and nom in cles_personnalisees
            else extraire_cle_depuis_nom(nom)
        )
        resultats.append(
            {
                "fichier": nom,
                "chemin": chemin,
                "cle": cle,
                "score": sc,
                "angle": angle,
                "loc_reduit": loc,
                "taille_centre_reduit": taille,
                "est_coupable": sc > seuil,
            }
        )

    resultats.sort(key=lambda x: x["score"], reverse=True)
    meilleur = resultats[0]
    coupable_trouve = meilleur["score"] > seuil

    return {
        "seuil": seuil,
        "nb_suspects": len(resultats),
        "resultats": resultats,
        "meilleur": meilleur,
        "coupable_trouve": coupable_trouve,
    }


def extraire_code_phrase(texte_clair: str) -> str:
    """Cherche le mot qui suit 'LE CODE EST ...' dans la phrase déchiffrée."""
    match = re.search(r"LE\s+CODE\s+EST\s+([A-Z0-9]+)", texte_clair.upper())
    if match:
        return match.group(1)
    return ""


def mener_enquete_tp4(
    chemin_trace: str,
    dossier_suspects: str,
    message_chiffre: str,
    seuil: float = 0.60,
    sortie_annotation: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Enchaîne la comparaison des empreintes, l'annotation éventuelle du coupable
    et le déchiffrement Vigenère si un score dépasse le seuil (sinon 'INCONNU').
    """
    analyse = comparer_dossier_suspects(chemin_trace, dossier_suspects, seuil=seuil)
    meilleur = analyse["meilleur"]

    if analyse["coupable_trouve"]:
        texte_clair = dechiffrer_vigenere(message_chiffre, meilleur["cle"])
        code = extraire_code_phrase(texte_clair)
        if sortie_annotation:
            emp = charger_image_gris(meilleur["chemin"])
            ann = annoter_empreinte(
                emp,
                meilleur["score"],
                meilleur["angle"],
                meilleur["loc_reduit"],
                meilleur["taille_centre_reduit"],
                label=f"{meilleur['cle']}",
            )
            sauvegarder_image(sortie_annotation, ann)
        analyse["message_dechiffre"] = texte_clair
        analyse["code"] = code
        analyse["reponse_finale"] = code or texte_clair
    else:
        # Aucun suspect au-dessus du seuil -> piège du faux doigt
        analyse["message_dechiffre"] = None
        analyse["code"] = "INCONNU"
        analyse["reponse_finale"] = "INCONNU"

    return analyse
