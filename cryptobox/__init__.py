"""
Dossier cryptobox : regroupe tous nos modules du projet (Bezzazi & Makhloufi).
- TP 1 : César, Substitution, Transposition
- TP 2 : Vigenère et casseur automatique
- TP 3 : RSA jouet (codé à la main) et empreintes SHA-256
- TP 4 : Comparaison d'empreintes digitales avec OpenCV
"""

# On réexporte les fonctions principales ici pour simplifier les imports
# (ex: from cryptobox import chiffrer_cesar, fabriquer_cles, etc.)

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
from .biometrie import (
    charger_image_gris,
    decoder_image_octets_gris,
    analyser_correspondance,
    score_empreinte,
    extraire_cle_depuis_nom,
    annoter_empreinte,
    comparer_dossier_suspects,
    extraire_code_phrase,
    mener_enquete_tp4,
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
    "charger_image_gris",
    "decoder_image_octets_gris",
    "analyser_correspondance",
    "score_empreinte",
    "extraire_cle_depuis_nom",
    "annoter_empreinte",
    "comparer_dossier_suspects",
    "extraire_code_phrase",
    "mener_enquete_tp4",
    "clean_for_tp1",
    "format_for_vigenere",
    "remove_accents",
]
