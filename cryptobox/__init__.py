"""
Package cryptobox
Implémentation pédagogique complète des briques cryptographiques :
- César (chiffrement, déchiffrement, force brute)
- Substitution monoalphabétique
- Transposition par colonnes
- Vigenère (chiffrement, déchiffrement avec respect des conventions)
- Casseur de Vigenère (analyse fréquentielle L connu, et recherche automatique L inconnu)
- RSA jouet codé à la main (sans pow ni bibliothèque RSA) + factorisation
- Empreintes SHA-256 (texte, fichier, comparaison de fichiers, force brute 4 lettres)
"""

from .cesar import chiffrer_cesar, dechiffrer_cesar, brute_force_cesar
from .substitution import chiffrer_substitution, dechiffrer_substitution
from .transposition import chiffrer_transposition, dechiffrer_transposition
from .vigenere import chiffrer_vigenere, dechiffrer_vigenere
from .casseur import casser_vigenere_longueur_connue, casser_vigenere_longueur_inconnue
from .rsa_jouet import (
    est_premier,
    puissance_mod,
    fabriquer_cles,
    chiffrer_nombre_rsa,
    dechiffrer_nombre_rsa,
    chiffrer_mot_rsa,
    dechiffrer_mot_rsa,
    casser_rsa,
    casser_et_dechiffrer_rsa,
)
from .sha256_utils import (
    sha256_texte,
    sha256_octets,
    sha256_fichier,
    comparer_fichiers,
    retrouver_mot_de_passe_4_lettres,
)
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
    "est_premier",
    "puissance_mod",
    "fabriquer_cles",
    "chiffrer_nombre_rsa",
    "dechiffrer_nombre_rsa",
    "chiffrer_mot_rsa",
    "dechiffrer_mot_rsa",
    "casser_rsa",
    "casser_et_dechiffrer_rsa",
    "sha256_texte",
    "sha256_octets",
    "sha256_fichier",
    "comparer_fichiers",
    "retrouver_mot_de_passe_4_lettres",
    "clean_for_tp1",
    "format_for_vigenere",
    "remove_accents",
]
