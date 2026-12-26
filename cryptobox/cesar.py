from typing import Dict
from .utils import clean_for_tp1


def chiffrer_cesar(message: str, k: int) -> str:
    """Chiffre en César : C = (M + k) mod 26, en lettres A..Z uniquement."""
    message_propre = clean_for_tp1(message)
    # Modulo 26 au cas où l'utilisateur tape un grand décalage ou un nombre négatif
    k = k % 26
    resultat = []
    for c in message_propre:
        # On ramène la lettre entre 0 et 25 (A=0 ... Z=25), on décale, puis on reconvertit en lettre
        val = (ord(c) - ord('A') + k) % 26
        resultat.append(chr(ord('A') + val))
    return "".join(resultat)


def dechiffrer_cesar(message: str, k: int) -> str:
    """Déchiffre un message César : M = (C - k) mod 26."""
    message_propre = clean_for_tp1(message)
    k = k % 26
    resultat = []
    for c in message_propre:
        val = (ord(c) - ord('A') - k) % 26
        resultat.append(chr(ord('A') + val))
    return "".join(resultat)


def brute_force_cesar(message: str) -> Dict[int, str]:
    """Teste les 25 clés possibles (k = 1 à 25) et renvoie {k: texte_dechiffre}."""
    message_propre = clean_for_tp1(message)
    candidats = {}
    # On commence à 1 (k = 0 ne change rien au message)
    for k in range(1, 26):
        candidats[k] = dechiffrer_cesar(message_propre, k)
    return candidats
