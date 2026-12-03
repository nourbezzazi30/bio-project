import hashlib
import itertools
import string
from typing import Optional, Tuple


def sha256_texte(texte: str) -> str:
    """Calcule l'empreinte SHA-256 (hexadécimale) d'une chaîne de texte UTF-8."""
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def sha256_octets(donnees: bytes) -> str:
    """Calcule l'empreinte SHA-256 (hexadécimale) d'un bloc d'octets."""
    return hashlib.sha256(donnees).hexdigest()


def sha256_fichier(chemin_fichier: str) -> str:
    """Calcule l'empreinte SHA-256 (hexadécimale) d'un fichier par lecture par blocs."""
    h = hashlib.sha256()
    with open(chemin_fichier, "rb") as f:
        while True:
            bloc = f.read(65536)
            if not bloc:
                break
            h.update(bloc)
    return h.hexdigest()


def comparer_fichiers(chemin_1: str, chemin_2: str) -> Tuple[bool, str, str]:
    """
    Compare deux fichiers via leurs empreintes SHA-256.
    Renvoie (identiques, empreinte_1, empreinte_2).
    """
    h1 = sha256_fichier(chemin_1)
    h2 = sha256_fichier(chemin_2)
    return h1 == h2, h1, h2


def retrouver_mot_de_passe_4_lettres(empreinte_cible: str) -> Optional[str]:
    """
    Teste tous les mots de passe de 4 lettres majuscules (AAAA, AAAB, ..., ZZZZ)
    et renvoie celui dont l'empreinte SHA-256 correspond à empreinte_cible.
    """
    cible = empreinte_cible.strip().lower()
    if len(cible) != 64:
        raise ValueError("Une empreinte SHA-256 hexadécimale doit contenir 64 caractères.")

    for lettres in itertools.product(string.ascii_uppercase, repeat=4):
        candidat = "".join(lettres)
        if hashlib.sha256(candidat.encode("ascii")).hexdigest() == cible:
            return candidat
    return None
