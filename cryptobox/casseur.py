from collections import Counter
from typing import Dict, Tuple
from .utils import clean_for_tp1
from .vigenere import dechiffrer_vigenere

# Mots français très fréquents pour l'évaluation de lisibilité
MOTS_FREQUENTS_FR = {
    "LE", "LA", "LES", "DE", "DES", "DU", "UN", "UNE", "ET", "EST",
    "EN", "QUE", "QUI", "DANS", "POUR", "PAS", "SUR", "CE", "CETTE",
    "PAR", "SON", "SA", "SES", "AVEC", "NE", "SE", "AU", "AUX"
}

# Seuil minimal de mots français courants pour considérer un texte comme lisible (18 %)
SEUIL_LISIBILITE = 0.18
# Ratio minimal par rapport au meilleur score (évite qu'un sous-multiple partiel comme L=4
# ne soit retenu à la place de L=8)
RATIO_MEILLEUR_SCORE = 0.80


def casser_vigenere_longueur_connue(texte_chiffre: str, L: int) -> Tuple[str, str]:
    """
    Casseur de Vigenère (longueur L connue) :
    1. Garder seulement les lettres du texte chiffré (retours à la ligne, espaces et ponctuation ne comptent pas).
    2. Découper en L colonnes : lettres 1, 1+L, 1+2L… dans la col 1, etc.
    3. Dans chaque colonne, trouver la lettre la plus fréquente : c'est un E chiffré.
    4. Décalage = cette lettre - E (si négatif, ajouter 26). La lettre de clé est de rang décalage (A=0, B=1...).
    5. Assembler les L lettres : c'est la clé.

    Renvoie (cle_trouvee, texte_dechiffre).
    """
    if L <= 0:
        raise ValueError("La longueur de la clé L doit être un entier strictement positif.")

    lettres = list(clean_for_tp1(texte_chiffre))
    if not lettres:
        raise ValueError("Le texte ne contient aucune lettre.")

    cle_lettres = []
    for col_idx in range(L):
        colonne = [lettres[i] for i in range(col_idx, len(lettres), L)]
        if not colonne:
            continue
        compteur = Counter(colonne)
        lettre_plus_freq, _ = compteur.most_common(1)[0]
        decalage = (ord(lettre_plus_freq) - ord('E')) % 26
        lettre_cle = chr(ord('A') + decalage)
        cle_lettres.append(lettre_cle)

    cle = "".join(cle_lettres)
    texte_dechiffre = dechiffrer_vigenere(texte_chiffre, cle)
    return cle, texte_dechiffre


def score_lisibilite_francais(texte: str) -> float:
    """
    Calcule la proportion de mots français très fréquents dans le texte déchiffré.
    """
    mots = "".join(c if ('A' <= c <= 'Z' or c == ' ') else ' ' for c in texte.upper()).split()
    if not mots:
        return 0.0
    nb_mots_communs = sum(1 for m in mots if m in MOTS_FREQUENTS_FR)
    return nb_mots_communs / len(mots)


def casser_vigenere_longueur_inconnue(
    texte_chiffre: str, min_l: int = 2, max_l: int = 10
) -> Tuple[int, str, str, Dict[int, Tuple[str, float]]]:
    """
    Casseur automatique de Vigenère (longueur inconnue) :
    Teste les longueurs L de min_l à max_l (par défaut 2 à 10).
    Retient la plus petite longueur produisant un texte lisible en français
    (score >= 18 % et >= 80 % du meilleur score observé).

    Renvoie (meilleure_longueur, meilleure_cle, texte_dechiffre, rapport_essais).
    """
    rapport: Dict[int, Tuple[str, float]] = {}
    essais = []
    meilleur_score = -1.0
    meilleure_L = min_l
    meilleure_cle = ""

    for L in range(min_l, max_l + 1):
        cle, dechiffre = casser_vigenere_longueur_connue(texte_chiffre, L)
        score = score_lisibilite_francais(dechiffre)
        rapport[L] = (cle, score)
        essais.append((L, cle, dechiffre, score))

        if score > meilleur_score:
            meilleur_score = score
            meilleure_L = L
            meilleure_cle = cle

    # La bonne longueur est la plus petite qui donne un texte vraiment lisible
    # (score >= SEUIL_LISIBILITE et proche du meilleur score pour écarter les sous-multiples partiels)
    seuil_effectif = max(SEUIL_LISIBILITE, RATIO_MEILLEUR_SCORE * meilleur_score)
    candidats_lisibles = [
        item for item in essais if item[3] >= seuil_effectif
    ]

    if candidats_lisibles:
        candidats_lisibles.sort(key=lambda x: x[0])
        choix_L, choix_cle, choix_dec, _ = candidats_lisibles[0]
        return choix_L, choix_cle, choix_dec, rapport

    texte_dec = dechiffrer_vigenere(texte_chiffre, meilleure_cle)
    return meilleure_L, meilleure_cle, texte_dec, rapport
