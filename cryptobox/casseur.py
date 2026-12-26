from collections import Counter
from typing import Dict, Tuple
from .utils import clean_for_tp1
from .vigenere import dechiffrer_vigenere

# Liste de petits mots très courants en français pour reconnaître un texte lisible
MOTS_FREQUENTS_FR = {
    "LE", "LA", "LES", "DE", "DES", "DU", "UN", "UNE", "ET", "EST",
    "EN", "QUE", "QUI", "DANS", "POUR", "PAS", "SUR", "CE", "CETTE",
    "PAR", "SON", "SA", "SES", "AVEC", "NE", "SE", "AU", "AUX"
}

# On a remonté ce seuil à 18 % après la remarque du prof (8 % était trop bas :
# sur une clé de 8 lettres, le programme choisissait parfois L = 4 par erreur)
SEUIL_LISIBILITE = 0.18
# En plus, on demande d'être proche du meilleur score (au moins 80 %) pour écarter les sous-multiples
RATIO_MEILLEUR_SCORE = 0.80


def casser_vigenere_longueur_connue(texte_chiffre: str, L: int) -> Tuple[str, str]:
    """
    Retrouve la clé de Vigenère quand sa longueur L est connue :
    on découpe en L colonnes, on prend la lettre la plus fréquente de chaque colonne
    et on suppose que c'est un 'E' chiffré.
    """
    if L <= 0:
        raise ValueError("La longueur de la clé L doit être un entier strictement positif.")

    # Les espaces et la ponctuation ne comptent pas pour la position dans la clé
    lettres = list(clean_for_tp1(texte_chiffre))
    if not lettres:
        raise ValueError("Le texte ne contient aucune lettre.")

    cle_lettres = []
    for col_idx in range(L):
        # Une colonne sur L a été chiffrée avec exactement la même lettre de clé
        colonne = [lettres[i] for i in range(col_idx, len(lettres), L)]
        if not colonne:
            continue
        compteur = Counter(colonne)
        lettre_plus_freq, _ = compteur.most_common(1)[0]
        # En français E est la lettre la plus fréquente : le décalage donne la lettre de clé
        decalage = (ord(lettre_plus_freq) - ord('E')) % 26
        lettre_cle = chr(ord('A') + decalage)
        cle_lettres.append(lettre_cle)

    cle = "".join(cle_lettres)
    texte_dechiffre = dechiffrer_vigenere(texte_chiffre, cle)
    return cle, texte_dechiffre


def score_lisibilite_francais(texte: str) -> float:
    """Renvoie la part de mots français courants (entre 0 et 1) dans un texte déchiffré."""
    mots = "".join(c if ('A' <= c <= 'Z' or c == ' ') else ' ' for c in texte.upper()).split()
    if not mots:
        return 0.0
    nb_mots_communs = sum(1 for m in mots if m in MOTS_FREQUENTS_FR)
    return nb_mots_communs / len(mots)


def casser_vigenere_longueur_inconnue(
    texte_chiffre: str, min_l: int = 2, max_l: int = 10
) -> Tuple[int, str, str, Dict[int, Tuple[str, float]]]:
    """
    Teste toutes les longueurs L de min_l à max_l (2 à 10 par défaut) et garde
    la plus petite qui donne un texte vraiment lisible en français.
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

    # On garde la plus petite longueur qui passe le seuil ET qui reste proche du meilleur score
    seuil_effectif = max(SEUIL_LISIBILITE, RATIO_MEILLEUR_SCORE * meilleur_score)
    candidats_lisibles = [
        item for item in essais if item[3] >= seuil_effectif
    ]

    if candidats_lisibles:
        candidats_lisibles.sort(key=lambda x: x[0])
        choix_L, choix_cle, choix_dec, _ = candidats_lisibles[0]
        return choix_L, choix_cle, choix_dec, rapport

    # Si aucun L ne passe le seuil (ex: texte trop court), on renvoie quand même le meilleur essai
    texte_dec = dechiffrer_vigenere(texte_chiffre, meilleure_cle)
    return meilleure_L, meilleure_cle, texte_dec, rapport
