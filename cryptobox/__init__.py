"""
Package cryptobox
Implémentation sans bibliothèque externe de cryptographie :
- César (chiffrement, déchiffrement, force brute)
- Substitution monoalphabétique
- Transposition par colonnes
- Vigenère (chiffrement, déchiffrement avec respect des conventions)
- Casseur de Vigenère (analyse fréquentielle L connu, et recherche automatique L inconnu)
"""

from .cesar import chiffrer_cesar, dechiffrer_cesar, brute_force_cesar
from .substitution import chiffrer_substitution, dechiffrer_substitution
from .transposition import chiffrer_transposition, dechiffrer_transposition
from .vigenere import chiffrer_vigenere, dechiffrer_vigenere
from .casseur import casser_vigenere_longueur_connue, casser_vigenere_longueur_inconnue
from .utils import clean_for_tp1, format_for_vigenere, remove_accents

__all__ = [
    "chiffrer_cesar",
    "dechiffrer_cesar",
    "brute_force_cesar",
    "chiffrer_substitution",
    "dechiffrer_substitution",
    "chiffrer_transposition",
    "dechiffrer_transposition",
    "chiffrer_vigenere",
    "dechiffrer_vigenere",
    "casser_vigenere_longueur_connue",
    "casser_vigenere_longueur_inconnue",
    "clean_for_tp1",
    "format_for_vigenere",
    "remove_accents",
]
