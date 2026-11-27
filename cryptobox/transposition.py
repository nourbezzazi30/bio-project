from typing import List, Tuple
from .utils import clean_for_tp1

def obtenir_ordre_colonnes(mot_cle: str) -> List[Tuple[str, int]]:
    """
    Détermine l'ordre des colonnes selon l'ordre alphabétique des lettres du mot-clé.
    Renvoie une liste de tuples (lettre, index_original) triée par lettre.
    En cas de lettres identiques dans le mot-clé, l'ordre d'origine de gauche à droite est conservé.
    """
    mot_cle_propre = clean_for_tp1(mot_cle)
    if not mot_cle_propre:
        raise ValueError("Le mot-clé de transposition ne peut pas être vide.")
    # Tri stable par la lettre
    return sorted([(c, idx) for idx, c in enumerate(mot_cle_propre)], key=lambda x: x[0])

def chiffrer_transposition(message: str, mot_cle: str) -> str:
    """
    Chiffre un message par transposition par colonnes :
    1. On écrit le message en lignes sous le mot-clé (la dernière ligne est complétée par des 'X').
    2. On numérote les colonnes dans l'ordre alphabétique des lettres du mot-clé.
    3. On lit chaque colonne de haut en bas, dans cet ordre.
    """
    msg = clean_for_tp1(message)
    mot = clean_for_tp1(mot_cle)
    num_cols = len(mot)
    if num_cols == 0:
        raise ValueError("Le mot-clé ne peut pas être vide.")
    
    # Remplissage par des X si nécessaire pour former un rectangle complet
    reste = len(msg) % num_cols
    if reste != 0:
        msg += "X" * (num_cols - reste)
    
    num_lignes = len(msg) // num_cols
    
    # Découpage en lignes
    lignes = [msg[i * num_cols:(i + 1) * num_cols] for i in range(num_lignes)]
    
    # Lecture des colonnes dans l'ordre alphabétique des lettres du mot-clé
    ordre_cols = obtenir_ordre_colonnes(mot)
    
    colonnes_chiffrees = []
    for _, orig_idx in ordre_cols:
        col_text = "".join(lignes[r][orig_idx] for r in range(num_lignes))
        colonnes_chiffrees.append(col_text)
        
    return "".join(colonnes_chiffrees)

def dechiffrer_transposition(message: str, mot_cle: str) -> str:
    """
    Déchiffre un message chiffré par transposition par colonnes :
    1. La longueur du message doit être un multiple de la longueur du mot-clé.
    2. On reconstitue chaque colonne selon l'ordre alphabétique du mot-clé.
    3. On lit la grille ligne par ligne.
    """
    msg = clean_for_tp1(message)
    mot = clean_for_tp1(mot_cle)
    num_cols = len(mot)
    if num_cols == 0:
        raise ValueError("Le mot-clé ne peut pas être vide.")
    
    if len(msg) % num_cols != 0:
        raise ValueError(
            f"La longueur du message chiffré ({len(msg)}) n'est pas un multiple de la taille du mot-clé ({num_cols})."
        )
        
    num_lignes = len(msg) // num_cols
    ordre_cols = obtenir_ordre_colonnes(mot)
    
    # Découper le texte chiffré en K colonnes de taille num_lignes
    colonnes = {}
    pos = 0
    for _, orig_idx in ordre_cols:
        colonnes[orig_idx] = msg[pos:pos + num_lignes]
        pos += num_lignes
        
    # Relecture ligne par ligne
    lignes = []
    for r in range(num_lignes):
        ligne = "".join(colonnes[c][r] for c in range(num_cols))
        lignes.append(ligne)
        
    return "".join(lignes)
