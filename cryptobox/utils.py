import unicodedata

def remove_accents(text: str) -> str:
    """
    Retire les accents d'une chaîne de caractères tout en conservant les caractères de base.
    Exemple: 'Clé à l\'école' -> 'Cle a l\'ecole'
    """
    nfkd = unicodedata.normalize('NFD', text)
    return "".join(c for c in nfkd if unicodedata.category(c) != 'Mn')

def clean_for_tp1(text: str) -> str:
    """
    Convention TP 1 : Lettres majuscules A à Z uniquement, sans espaces ni accents.
    """
    text_no_accents = remove_accents(text).upper()
    return "".join(c for c in text_no_accents if 'A' <= c <= 'Z')

def format_for_vigenere(text: str) -> str:
    """
    Convention TP 2 (Vigenère) :
    - Tout en majuscules, accents retirés (ex: 'Clé à l\'école' -> 'CLE A L\'ECOLE')
    - Espaces, chiffres et ponctuation sont recopiés tels quels.
    """
    return remove_accents(text).upper()
