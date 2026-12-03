# CryptoBox — Makhloufi & Bezzazi (Master 2 Bioinformatique)

Outil de chiffrement, déchiffrement, cryptanalyse et vérification d'intégrité développé à la main en **Python 3** (sans bibliothèque de cryptographie externe, uniquement `hashlib` pour SHA-256), accompagné d'une interface Web interactive et d'un menu en ligne de commande.

---

## Comment lancer l'outil

### 1. Interface Web (recommandée)
```bash
python cryptobox.py --web
# ou directement :
python web_server.py
```
Le serveur local démarre sur `http://localhost:8000` et ouvre automatiquement votre navigateur. Il est également possible d'ouvrir directement le fichier `web/index.html` dans un navigateur.

### 2. Menu en ligne de commande
```bash
python cryptobox.py
```
Permet d'utiliser chaque chiffrement, la force brute César, le casseur de Vigenère, le module RSA jouet (clés, chiffrement, déchiffrement, cassage) et le module SHA-256 (texte, fichier, comparaison, force brute 4 lettres) depuis le terminal.

### 3. Résolution des challenges et tests unitaires
```bash
python solve_all.py
python -m unittest test_cryptobox.py -v
```

---

## Captures d'écran

### Accueil de la plateforme Web
![Accueil CryptoBox](screenshots/01_accueil.png)

### Déchiffrement en chaîne (Transposition, Substitution, César)
![Pipeline de déchiffrement](screenshots/02_pipeline.png)

### Casseur automatique de Vigenère
![Casseur de Vigenère](screenshots/03_casseur_vigenere.png)

### Simulateur des chiffrements classiques
![Simulateur CryptoBox](screenshots/04_workbench.png)

### RSA jouet : fabrication de clés, chiffrement et factorisation
![RSA jouet](screenshots/05_rsa_jouet.png)

### Empreintes SHA-256 : hachage, comparaison de fichiers et force brute
![Empreintes SHA-256](screenshots/06_sha256.png)

---

## Comment sont codés et comment fonctionnent les algorithmes

### 1. Chiffre de César et force brute
Sur un texte en majuscules `A` à `Z` sans espaces ni accents (`A = 0`, `B = 1`, ..., `Z = 25`) :
- **Chiffrement** : $C = (M + k) \pmod{26}$
- **Déchiffrement** : $M = (C - k) \pmod{26}$
- **Force brute** : le programme teste les 25 décalages possibles ($k = 1$ à $25$) pour retrouver le message lisible.

### 2. Chiffre par substitution
La clé est un alphabet de 26 lettres distinctes. `A` est remplacé par la 1re lettre de la clé, `B` par la 2e, etc. Pour déchiffrer, on applique la correspondance inverse.

### 3. Transposition par colonnes
On écrit le message ligne par ligne sous le mot-clé (en complétant la dernière ligne avec des `X`), on ordonne les colonnes selon l'ordre alphabétique des lettres du mot-clé, puis on lit chaque colonne de haut en bas. Pour déchiffrer, on reconstruit le tableau et on relit ligne par ligne.

### 4. Chiffre de Vigenère
Chaque lettre est représentée par sa position dans l'alphabet (`A = 0`, ..., `Z = 25`) :
- **Chiffrement** :
  $$C_i = (M_i + K_j) \pmod{26}$$
- **Déchiffrement** :
  $$M_i = (C_i - K_j) \pmod{26}$$

Conventions appliquées :
- Tout le texte est mis en majuscules, les accents sont retirés (`é` $\to$ `E`) et les ligatures sont transformées (`œ` $\to$ `OE`, `æ` $\to$ `AE`).
- Les espaces, chiffres et ponctuations sont recopiés tels quels.
- La clé n'avance que sur les lettres de `A` à `Z`.

### 5. Casseur automatique de Vigenère
- **Longueur $L$ connue** : on garde uniquement les lettres `A` à `Z`, on les répartit en $L$ colonnes (`1, 1+L, 1+2L...`, `2, 2+L...`, etc.). Dans chaque colonne, la lettre la plus fréquente correspond au `E` français chiffré. Le décalage vaut $(\text{lettre la plus fréquente} - E) \pmod{26}$, ce qui donne chaque lettre de la clé.
- **Longueur $L$ inconnue ($L = 2$ à $10$)** : on teste chaque longueur de `2` à `10` et on mesure la proportion de mots français courants (`LE`, `LA`, `DE`, `ET`, `EST`, `DANS`, etc.). Le programme retient la plus petite longueur dépassant le seuil de 18 % et atteignant au moins 80 % du meilleur score obtenu.

---

### 6. RSA jouet (`cryptobox/rsa_jouet.py`)

Tout le module RSA est codé **à la main**, sans bibliothèque RSA ni fonction `pow(m, e, n)` :

1. **Fabrication des clés** à partir de deux nombres premiers distincts $p$, $q$ et d'un exposant $e$ :
   - $n = p \times q$
   - $\varphi = (p - 1) \times (q - 1)$
   - **Vérification de $e$** : une boucle teste tous les entiers de `2` à `e` et vérifie qu'aucun ne divise à la fois $e$ et $\varphi$.
   - **Calcul de $d$** : une boucle essaie `d = 1, 2, 3...` jusqu'à ce que $(e \times d) \bmod \varphi = 1$.
2. **Puissance modulaire à la main (`puissance_mod(m, e, n)`)** :
   - On initialise `r = 1`, puis on répète `e` fois : `r = (r * m) % n`.
3. **Chiffrement et déchiffrement** :
   - Pour un nombre : $c = \text{puissance\_mod}(m, e, n)$ et $m = \text{puissance\_mod}(c, d, n)$.
   - Pour un mot (avec $n > 25$) : chaque lettre est convertie selon `A = 0, B = 1, ..., Z = 25` et chiffrée séparément en un nombre.
4. **Casser RSA (`casser_rsa(n, e)`)** :
   - Comme $n$ est petit, le programme essaie les diviseurs `2, 3, 4...` jusqu'à trouver un diviseur $p$ de $n$, calcule $q = n / p$, puis recalcule $\varphi = (p - 1) \times (q - 1)$ et retrouve la clé privée $d$ pour déchiffrer le message.

---

### 7. Empreintes SHA-256 (`cryptobox/sha256_utils.py`)

Ce module utilise la bibliothèque standard Python `hashlib` :
- **Empreinte d'un texte** : convertit la chaîne en octets UTF-8 et calcule son empreinte SHA-256 hexadécimale sur 64 caractères.
- **Empreinte d'un fichier** : lit le fichier en binaire par blocs de 64 Ko et met à jour le calcul SHA-256 (ce qui fonctionne aussi pour de gros fichiers).
- **Comparaison de deux fichiers** : calcule l'empreinte SHA-256 des deux fichiers ; si les deux empreintes sont identiques, les fichiers sont **identiques**, sinon au moins un des deux a été **modifié**.
- **Retrouver un mot de passe de 4 lettres majuscules** : génère toutes les combinaisons de `AAAA` à `ZZZZ` ($26^4 = 456\,976$ possibilités), calcule l'empreinte SHA-256 de chaque mot et s'arrête dès qu'une combinaison donne la même empreinte que celle recherchée.

---

## Structure du projet

```text
BIOMETRIE/
├── cryptobox/                  # Modules Python
│   ├── __init__.py
│   ├── utils.py                # Retrait des accents, transformation œ -> OE, æ -> AE
│   ├── cesar.py                # Chiffre de César et force brute (25 clés)
│   ├── substitution.py         # Chiffre par substitution monoalphabétique
│   ├── transposition.py        # Transposition par colonnes
│   ├── vigenere.py             # Chiffrement et déchiffrement de Vigenère
│   ├── casseur.py              # Casseur automatique de Vigenère (L connu et inconnu)
│   ├── rsa_jouet.py            # RSA jouet codé à la main (sans pow) et factorisation
│   └── sha256_utils.py         # Empreintes SHA-256 (texte, fichier, comparaison, force brute)
├── web/
│   └── index.html              # Interface Web interactive
├── screenshots/                # Captures d'écran de l'application
├── web_server.py               # Serveur HTTP local (bibliothèque standard Python)
├── cryptobox.py                # Menu terminal et lanceur de l'interface Web
├── solve_all.py                # Script de résolution des challenges
├── test_cryptobox.py           # Tests unitaires automatisés
└── README.md                   # Documentation du projet
```

---

## Résultats obtenus (Groupe / Binôme 34)

| Épreuve | Paramètre / Méthode | Résultat / Flag |
| :--- | :--- | :--- |
| **TP 1 · Message 3 couches** | Transposition `PLUIE` $\to$ Substitution $\to$ César ($k = 10$) | `BSD{VAGABOND}` |
| **TP 2 · Challenge 1 (Vigenère)** | Déchiffrement avec clé `SFMYUHWKCP` | `BSD{SVOZHZJV}` |
| **TP 2 · Challenge 2 (Casseur)** | Analyse fréquentielle avec $L = 6$ | `BSD{TAPGNW}` |
| **TP 2 · Bonus (L inconnue)** | Détection automatique ($L = 8$) | `PCFQEGAD` (`BSD{PCFQEGAD}`) |
| **TP 3 · Flag RSA** | Clé privée $n = 8299$, $d = 6641$ | `DIQHPWXO` (`BSD{DIQHPWXO}`) |
| **TP 3 · Flag casse RSA** | Factorisation $n = 7493 = 59 \times 127$, $e = 23$, $d = 1271$ | `RHFMCCWJ` (`BSD{RHFMCCWJ}`) |
| **TP 3 · Bonus SHA-256** | Force brute `AAAA` $\to$ `ZZZZ` | `XUNK` (`BSD{XUNK}`) |
