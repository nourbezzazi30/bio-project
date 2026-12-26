from .utils import clean_for_tp1, format_for_vigenere


def chiffrer_vigenere(message: str, cle: str) -> str:
    """
    Chiffre avec Vigenère : Ci = (Mi + Kj) mod 26.
    Les accents sont retirés, œ -> OE / æ -> AE, la ponctuation et les espaces
    ne bougent pas et ne font pas avancer la clé.
    """
    msg = format_for_vigenere(message)
    cle_propre = clean_for_tp1(cle)
    if not cle_propre:
        raise ValueError("La clé de Vigenère doit contenir au moins une lettre alphabétique.")

    k_len = len(cle_propre)
    # Compteur séparé de la boucle : il n'avance QUE quand on tombe sur une lettre A..Z
    key_idx = 0
    resultat = []

    for c in msg:
        if 'A' <= c <= 'Z':
            shift = ord(cle_propre[key_idx % k_len]) - ord('A')
            enc = chr((ord(c) - ord('A') + shift) % 26 + ord('A'))
            resultat.append(enc)
            key_idx += 1
        else:
            # Espace, chiffre, apostrophe, virgule... on recopie tel quel sans consommer la clé
            resultat.append(c)

    return "".join(resultat)


def dechiffrer_vigenere(message: str, cle: str) -> str:
    """Déchiffre avec Vigenère : Mi = (Ci - Kj) mod 26 (mêmes règles que le chiffrement)."""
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
