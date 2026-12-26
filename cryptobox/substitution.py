from .utils import clean_for_tp1

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def valider_cle_substitution(cle: str) -> str:
    """Vérifie que la clé contient bien les 26 lettres de l'alphabet une seule fois."""
    cle_propre = clean_for_tp1(cle)
    if len(cle_propre) != 26:
        raise ValueError(f"La clé de substitution doit contenir exactement 26 lettres (actuellement {len(cle_propre)}).")
    # set() enlève les doublons : s'il n'y a plus 26 éléments, une lettre apparaît deux fois
    if len(set(cle_propre)) != 26:
        raise ValueError("La clé de substitution ne doit pas contenir de lettres en double.")
    return cle_propre


def chiffrer_substitution(message: str, cle: str) -> str:
    """Remplace A par la 1re lettre de la clé, B par la 2e, etc."""
    message_propre = clean_for_tp1(message)
    cle_propre = valider_cle_substitution(cle)

    table_chiffrement = {ALPHABET[i]: cle_propre[i] for i in range(26)}
    return "".join(table_chiffrement[c] for c in message_propre)


def dechiffrer_substitution(message: str, cle: str) -> str:
    """Fait le chemin inverse : chaque lettre de la clé redevient sa lettre de l'alphabet."""
    message_propre = clean_for_tp1(message)
    cle_propre = valider_cle_substitution(cle)

    # On inverse simplement le dictionnaire de chiffrement
    table_dechiffrement = {cle_propre[i]: ALPHABET[i] for i in range(26)}
    return "".join(table_dechiffrement[c] for c in message_propre)
