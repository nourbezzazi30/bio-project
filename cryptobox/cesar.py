from typing import Dict, List
from .utils import clean_for_tp1

def chiffrer_cesar(message: str, k: int) -> str:
    """
    Chiffre un message avec le chiffre de César : C = (M + k) mod 26.
    Convention : lettres majuscules A à Z uniquement, sans espaces ni accents.
    """
    message_propre = clean_for_tp1(message)
    k = k % 26
    resultat = []
    for c in message_propre:
        val = (ord(c) - ord('A') + k) % 26
        resultat.append(chr(ord('A') + val))
    return "".join(resultat)

def dechiffrer_cesar(message: str, k: int) -> str:
    """
    Déchiffre un message chiffré par César avec la clé k : M = (C - k) mod 26.
    """
    message_propre = clean_for_tp1(message)
    k = k % 26
    resultat = []
    for c in message_propre:
        val = (ord(c) - ord('A') - k) % 26
        resultat.append(chr(ord('A') + val))
    return "".join(resultat)

def brute_force_cesar(message: str) -> Dict[int, str]:
    """
    Force brute sur César : teste les 25 clés possibles (1 à 25)
    et renvoie un dictionnaire {k: message_dechiffre}.
    """
    message_propre = clean_for_tp1(message)
    candidats = {}
    for k in range(1, 26):
        candidats[k] = dechiffrer_cesar(message_propre, k)
    return candidats
