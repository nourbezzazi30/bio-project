import hashlib
import itertools
import os
import string
from typing import Optional, Tuple


def sha256_texte(texte: str) -> str:
    """Calcule l'empreinte SHA-256 (64 caractères hexa) d'un texte encodé en UTF-8."""
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def sha256_octets(donnees: bytes) -> str:
    """Calcule l'empreinte SHA-256 à partir d'octets bruts."""
    return hashlib.sha256(donnees).hexdigest()


def sha256_fichier(chemin_fichier: str) -> str:
    """Calcule l'empreinte SHA-256 d'un fichier en le lisant par blocs de 64 Ko."""
    # Message simple demandé par la prof si le fichier n'existe pas
    if not os.path.isfile(chemin_fichier):
        raise FileNotFoundError(f"Fichier introuvable : '{chemin_fichier}'.")
    h = hashlib.sha256()
    # On lit par morceaux de 64 Ko pour pouvoir hacher même un gros fichier sans saturer la RAM
    with open(chemin_fichier, "rb") as f:
        while True:
            bloc = f.read(65536)
            if not bloc:
                break
            h.update(bloc)
    return h.hexdigest()


def comparer_fichiers(chemin_1: str, chemin_2: str) -> Tuple[bool, str, str]:
    """Compare deux fichiers grâce à leur empreinte SHA-256 (identiques ou modifiés)."""
    h1 = sha256_fichier(chemin_1)
    h2 = sha256_fichier(chemin_2)
    return h1 == h2, h1, h2


def retrouver_mot_de_passe_4_lettres(empreinte_cible: str) -> Optional[str]:
    """
    Teste toutes les combinaisons de AAAA à ZZZZ (26^4 = 456 976) et renvoie
    celle qui donne la même empreinte SHA-256. Nécessaire car SHA-256 est à sens unique.
    """
    cible = empreinte_cible.strip().lower()
    if len(cible) != 64:
        raise ValueError("Une empreinte SHA-256 hexadécimale doit contenir 64 caractères.")

    for lettres in itertools.product(string.ascii_uppercase, repeat=4):
        candidat = "".join(lettres)
        if hashlib.sha256(candidat.encode("ascii")).hexdigest() == cible:
            return candidat
    return None
