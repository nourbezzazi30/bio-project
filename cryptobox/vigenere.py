from .utils import clean_for_tp1, format_for_vigenere

def chiffrer_vigenere(message: str, cle: str) -> str:
    """
    Chiffre un message avec le chiffre de Vigenère selon les conventions du TP 2 :
    - Tout en majuscules, accents retirés (ex: 'Clé à l\'école' -> 'CLE A L\'ECOLE').
    - Espaces, chiffres et ponctuation sont recopiés tels quels.
    - La clé n'avance que sur les lettres : sur un espace, virgule, chiffre, etc.,
      on ne consomme pas de lettre de clé.
    """
    msg = format_for_vigenere(message)
    cle_propre = clean_for_tp1(cle)
    if not cle_propre:
        raise ValueError("La clé de Vigenère doit contenir au moins une lettre alphabétique.")
    
    k_len = len(cle_propre)
    key_idx = 0
    resultat = []
    
    for c in msg:
        if 'A' <= c <= 'Z':
            shift = ord(cle_propre[key_idx % k_len]) - ord('A')
            enc = chr((ord(c) - ord('A') + shift) % 26 + ord('A'))
            resultat.append(enc)
            key_idx += 1
        else:
            resultat.append(c)
            
    return "".join(resultat)

def dechiffrer_vigenere(message: str, cle: str) -> str:
    """
    Déchiffre un message avec le chiffre de Vigenère selon les conventions du TP 2 :
    - Espaces, chiffres et ponctuation sont recopiés tels quels.
    - La clé n'avance que sur les lettres alphabétiques.
    """
    msg = format_for_vigenere(message)
    cle_propre = clean_for_tp1(cle)
    if not cle_propre:
        raise ValueError("La clé de Vigenère doit contenir au moins une lettre alphabétique.")
    
    k_len = len(cle_propre)
    key_idx = 0
    resultat = []
    
    for c in msg:
        if 'A' <= c <= 'Z':
            shift = ord(cle_propre[key_idx % k_len]) - ord('A')
            dec = chr((ord(c) - ord('A') - shift) % 26 + ord('A'))
            resultat.append(dec)
            key_idx += 1
        else:
            resultat.append(c)
            
    return "".join(resultat)
