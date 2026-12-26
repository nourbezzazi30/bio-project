from typing import List, Tuple
from .utils import clean_for_tp1


def obtenir_ordre_colonnes(mot_cle: str) -> List[Tuple[str, int]]:
    """
    Trie les colonnes selon l'ordre alphabétique du mot-clé.
    Renvoie des paires (lettre, position_d_origine).
    """
    mot_cle_propre = clean_for_tp1(mot_cle)
    if not mot_cle_propre:
        raise ValueError("Le mot-clé de transposition ne peut pas être vide.")
    # Le tri Python est stable : si deux lettres sont identiques, elles gardent l'ordre gauche -> droite
    return sorted([(c, idx) for idx, c in enumerate(mot_cle_propre)], key=lambda x: x[0])


def chiffrer_transposition(message: str, mot_cle: str) -> str:
    """
    Écrit le message en lignes sous le mot-clé (en complétant par des X),
    trie les colonnes par ordre alphabétique, puis lit chaque colonne de haut en bas.
    """
    msg = clean_for_tp1(message)
    mot = clean_for_tp1(mot_cle)
    num_cols = len(mot)
    if num_cols == 0:
        raise ValueError("Le mot-clé ne peut pas être vide.")

    # On complète la dernière ligne avec des X pour que le tableau soit bien rectangulaire
    reste = len(msg) % num_cols
    if reste != 0:
        msg += "X" * (num_cols - reste)

    num_lignes = len(msg) // num_cols
    lignes = [msg[i * num_cols:(i + 1) * num_cols] for i in range(num_lignes)]

    ordre_cols = obtenir_ordre_colonnes(mot)

    # Lecture verticale de chaque colonne dans l'ordre alphabétique du mot-clé
    colonnes_chiffrees = []
    for _, orig_idx in ordre_cols:
        col_text = "".join(lignes[r][orig_idx] for r in range(num_lignes))
        colonnes_chiffrees.append(col_text)

    return "".join(colonnes_chiffrees)


def dechiffrer_transposition(message: str, mot_cle: str) -> str:
    """Reconstitue les colonnes dans l'ordre alphabétique puis relit le tableau ligne par ligne."""
    msg = clean_for_tp1(message)
    mot = clean_for_tp1(mot_cle)
    num_cols = len(mot)
    if num_cols == 0:
        raise ValueError("Le mot-clé ne peut pas être vide.")

    # Comme le chiffrement complète par des X, la longueur doit être un multiple du mot-clé
    if len(msg) % num_cols != 0:
        raise ValueError(
            f"La longueur du message chiffré ({len(msg)}) n'est pas un multiple de la taille du mot-clé ({num_cols})."
        )

    num_lignes = len(msg) // num_cols
    ordre_cols = obtenir_ordre_colonnes(mot)

    # On redécoupe le texte chiffré en tranches égales et on replace chaque colonne à son index d'origine
    colonnes = {}
    pos = 0
    for _, orig_idx in ordre_cols:
        colonnes[orig_idx] = msg[pos:pos + num_lignes]
        pos += num_lignes

    # On relit ensuite la grille horizontalement pour retrouver le message
    lignes = []
    for r in range(num_lignes):
        ligne = "".join(colonnes[c][r] for c in range(num_cols))
        lignes.append(ligne)

    return "".join(lignes)
