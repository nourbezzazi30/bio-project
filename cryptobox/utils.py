import unicodedata

def remove_accents(text: str) -> str:
    """
    Retire les accents et décompose les ligatures (œ -> oe, æ -> ae)
    tout en conservant les caractères de base.
    Exemples:
      'Clé à l\\'école' -> 'Cle a l\\'ecole'
      'Cœur' -> 'Coeur'
    """
    replacements = {
        "œ": "oe",
        "Œ": "OE",
        "æ": "ae",
        "Æ": "AE",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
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
    - Tout en majuscules, accents retirés et ligatures développées
      (ex: 'Clé à cœur' -> 'CLE A COEUR')
    - Espaces, chiffres et ponctuation sont recopiés tels quels.
    """
    return remove_accents(text).upper()
