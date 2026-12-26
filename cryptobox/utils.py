import unicodedata


def remove_accents(text: str) -> str:
    """
    Enlève les accents et remplace œ/æ par oe/ae.
    Exemple : 'Cœur à l\\'école' -> 'Coeur a l\\'ecole'
    """
    # On remplace d'abord œ et æ à la main, parce que unicodedata.normalize('NFD')
    # ne les sépare pas en deux lettres toutes seules (ça faussait la clé de Vigenère)
    replacements = {
        "œ": "oe",
        "Œ": "OE",
        "æ": "ae",
        "Æ": "AE",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)

    # NFD sépare la lettre de son accent (ex: 'é' -> 'e' + accent)
    nfkd = unicodedata.normalize('NFD', text)
    # 'Mn' correspond aux accents/marques combinées, qu'on ignore ici
    return "".join(c for c in nfkd if unicodedata.category(c) != 'Mn')


def clean_for_tp1(text: str) -> str:
    """Garde seulement les lettres majuscules A..Z (sans espaces, accents ni ponctuation)."""
    text_no_accents = remove_accents(text).upper()
    return "".join(c for c in text_no_accents if 'A' <= c <= 'Z')


def format_for_vigenere(text: str) -> str:
    """
    Prépare un texte pour Vigenère : majuscules sans accents, œ -> OE, æ -> AE,
    mais on garde les espaces, chiffres et ponctuations tels quels.
    """
    return remove_accents(text).upper()
