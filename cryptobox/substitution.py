from .utils import clean_for_tp1

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def valider_cle_substitution(cle: str) -> str:
    cle_propre = clean_for_tp1(cle)
    if len(cle_propre) != 26:
        raise ValueError(f"La clé de substitution doit contenir exactement 26 lettres (actuellement {len(cle_propre)}).")
    if len(set(cle_propre)) != 26:
        raise ValueError("La clé de substitution ne doit pas contenir de lettres en double.")
    return cle_propre

def chiffrer_substitution(message: str, cle: str) -> str:
    """
    Chiffre un message par substitution monoalphabétique.
    A est remplacé par la 1re lettre de la clé, B par la 2e, etc.
    """
    message_propre = clean_for_tp1(message)
    cle_propre = valider_cle_substitution(cle)
    
    table_chiffrement = {ALPHABET[i]: cle_propre[i] for i in range(26)}
    return "".join(table_chiffrement[c] for c in message_propre)

def dechiffrer_substitution(message: str, cle: str) -> str:
    """
    Déchiffre un message chiffré par substitution monoalphabétique avec la clé fournie.
    """
    message_propre = clean_for_tp1(message)
    cle_propre = valider_cle_substitution(cle)
    
    table_dechiffrement = {cle_propre[i]: ALPHABET[i] for i in range(26)}
    return "".join(table_dechiffrement[c] for c in message_propre)
