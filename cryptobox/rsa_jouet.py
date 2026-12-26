from typing import List, Tuple, Union
from .utils import clean_for_tp1


def est_premier(nombre: int) -> bool:
    """Teste simplement si un entier >= 2 est un nombre premier."""
    if nombre < 2:
        return False
    if nombre == 2:
        return True
    if nombre % 2 == 0:
        return False
    # Il suffit de tester les diviseurs impairs jusqu'à racine(nombre)
    diviseur = 3
    while diviseur * diviseur <= nombre:
        if nombre % diviseur == 0:
            return False
        diviseur += 2
    return True


def puissance_mod(m: int, e: int, n: int) -> int:
    """
    Calcule (m^e) mod n à la main (pas de pow(m, e, n) comme demandé).
    On fait modulo n à chaque tour pour éviter de manipuler des nombres énormes.
    """
    if n <= 0:
        raise ValueError("Le module n doit être strictement positif.")
    if e < 0:
        raise ValueError("L'exposant doit être positif ou nul.")

    r = 1 % n
    m_mod = m % n
    for _ in range(e):
        r = (r * m_mod) % n
    return r


def fabriquer_cles(p: int, q: int, e: int) -> Tuple[int, int, int]:
    """
    Crée la paire de clés RSA à partir de p, q et e :
    n = p * q, phi = (p - 1) * (q - 1), puis cherche d tel que (e * d) mod phi = 1.
    """
    if not est_premier(p) or not est_premier(q):
        raise ValueError("p et q doivent être des nombres premiers.")
    if p == q:
        raise ValueError("p et q doivent être distincts.")

    n = p * q
    phi = (p - 1) * (q - 1)

    if e <= 1:
        raise ValueError("L'exposant e doit être strictement supérieur à 1.")

    # Vérifie que e et phi n'ont aucun diviseur commun (sinon d n'existe pas)
    for diviseur in range(2, e + 1):
        if e % diviseur == 0 and phi % diviseur == 0:
            raise ValueError(
                f"e = {e} et φ = {phi} ont un diviseur commun ({diviseur}). Choisissez un autre e."
            )

    # Recherche simple de l'inverse modulaire d : 1, 2, 3... (suffisant pour un RSA jouet)
    d = 1
    while (e * d) % phi != 1:
        d += 1

    return n, phi, d


def chiffrer_nombre_rsa(m: int, e: int, n: int) -> int:
    """Chiffre un entier m (entre 0 et n-1) avec la clé publique (n, e)."""
    if m < 0 or m >= n:
        raise ValueError(f"Le nombre à chiffrer ({m}) doit être compris entre 0 et {n - 1}.")
    return puissance_mod(m, e, n)


def dechiffrer_nombre_rsa(c: int, d: int, n: int) -> int:
    """Déchiffre un entier c (entre 0 et n-1) avec la clé privée (n, d)."""
    if c < 0 or c >= n:
        raise ValueError(f"Le nombre à déchiffrer ({c}) doit être compris entre 0 et {n - 1}.")
    return puissance_mod(c, d, n)


def chiffrer_mot_rsa(mot: str, e: int, n: int) -> List[int]:
    """Chiffre un mot lettre par lettre (A=0 ... Z=25). Il faut n > 25."""
    if n <= 25:
        raise ValueError(f"n = {n} est trop petit pour chiffrer des lettres (il faut n > 25).")

    mot_propre = clean_for_tp1(mot)
    if not mot_propre:
        raise ValueError("Le mot à chiffrer doit contenir au moins une lettre A-Z.")

    return [puissance_mod(ord(c) - ord('A'), e, n) for c in mot_propre]


def _parser_liste_nombres(chiffres: Union[List[int], str]) -> List[int]:
    """Transforme une chaîne ('1 2 27' ou '1,2,27') ou une liste en liste d'entiers."""
    if isinstance(chiffres, str):
        morceaux = chiffres.replace(",", " ").split()
        if not morceaux:
            raise ValueError("Aucun nombre chiffré fourni.")
        return [int(x) for x in morceaux]
    return [int(x) for x in chiffres]


def dechiffrer_mot_rsa(chiffres: Union[List[int], str], d: int, n: int) -> str:
    """Déchiffre une suite de nombres (un nombre par lettre, A=0 ... Z=25)."""
    if n <= 25:
        raise ValueError(f"n = {n} est trop petit pour déchiffrer des lettres (il faut n > 25).")

    liste_c = _parser_liste_nombres(chiffres)
    if not liste_c:
        raise ValueError("La liste des nombres chiffrés est vide.")

    lettres = []
    for c in liste_c:
        m = dechiffrer_nombre_rsa(c, d, n)
        if m < 0 or m > 25:
            raise ValueError(
                f"Valeur déchiffrée {m} hors de l'intervalle 0..25 (A..Z). Vérifiez la clé."
            )
        lettres.append(chr(ord('A') + m))
    return "".join(lettres)


def casser_rsa(n: int, e: int) -> Tuple[int, int, int, int]:
    """
    Casse un petit RSA à partir de la clé publique (n, e) :
    essaie les diviseurs de n (2, 3, 4...) pour retrouver p et q, puis recalcule phi et d.
    """
    if n < 4:
        raise ValueError("n doit être au moins égal à 4.")

    # Comme n est petit ici, le premier diviseur trouvé donne p
    p_trouve = None
    for diviseur in range(2, n):
        if n % diviseur == 0:
            p_trouve = diviseur
            break

    if p_trouve is None:
        raise ValueError(f"Impossible de factoriser n = {n} (nombre premier).")

    q_trouve = n // p_trouve
    # On réutilise fabriquer_cles pour vérifier e et retrouver d
    _, phi, d = fabriquer_cles(p_trouve, q_trouve, e)
    return p_trouve, q_trouve, phi, d


def casser_et_dechiffrer_rsa(
    chiffres: Union[List[int], str], n: int, e: int
) -> Tuple[int, int, int, int, str]:
    """Factorise n, retrouve la clé privée d puis déchiffre le mot."""
    p, q, phi, d = casser_rsa(n, e)
    mot = dechiffrer_mot_rsa(chiffres, d, n)
    return p, q, phi, d, mot
