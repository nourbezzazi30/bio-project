# CryptoBox — Makhloufi & Bezzazi (Master 2 Bioinformatique)

Outil de chiffrement, déchiffrement et cryptanalyse développé à la main en **Python 3** (sans aucune bibliothèque de cryptographie externe), accompagné d'une interface Web interactive et d'un menu en ligne de commande.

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
Permet d'utiliser chaque chiffrement, la force brute César, le casseur de Vigenère et le pipeline de déchiffrement directement depuis le terminal.

### 3. Résolution directe des messages et tests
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

### Casseur automatique de Vigenère (détection des fréquences et de la longueur)
![Casseur de Vigenère](screenshots/03_casseur_vigenere.png)

### Simulateur interactif des 4 chiffrements
![Simulateur CryptoBox](screenshots/04_workbench.png)

---

## Comment fonctionnent les algorithmes

### 1. Chiffre de César et force brute
Chaque lettre est convertie en un nombre entre `0` et `25` (`A = 0`, `B = 1`, ..., `Z = 25`), sur un texte composé uniquement de majuscules `A` à `Z` sans espaces ni accents :
- **Chiffrement** : $C = (M + k) \pmod{26}$
- **Déchiffrement** : $M = (C - k) \pmod{26}$
- **Force brute** : le programme teste les 25 décalages possibles ($k = 1$ à $25$) et affiche tous les résultats pour identifier le texte lisible.

### 2. Chiffre par substitution
La clé est un alphabet mélangé de 26 lettres distinctes. `A` est remplacé par la 1re lettre de la clé, `B` par la 2e, et ainsi de suite. Pour déchiffrer, on applique la correspondance inverse.

### 3. Transposition par colonnes
1. On écrit le message ligne par ligne sous le mot-clé choisi (si la dernière ligne est incomplète, on la complète avec des `X`).
2. On classe les colonnes selon l'ordre alphabétique des lettres du mot-clé.
3. On lit chaque colonne de haut en bas dans cet ordre pour former le message chiffré.
Pour déchiffrer, on découpe le texte chiffré en autant de blocs que de lettres dans le mot-clé, on replace chaque colonne à sa position d'origine, puis on relit ligne par ligne.

---

### 4. Chiffre de Vigenère

#### Formule mathématique
On associe chaque lettre à sa position dans l'alphabet (`A = 0`, `B = 1`, ..., `Z = 25`) :
- **Chiffrement** :
  $$C_i = (M_i + K_j) \pmod{26}$$
- **Déchiffrement** :
  $$M_i = (C_i - K_j) \pmod{26}$$

où $M_i$ est le rang de la lettre du message clair, $K_j$ est le rang de la lettre courante de la clé (qui se répète en boucle sur la longueur de la clé), et $C_i$ est le rang de la lettre chiffrée.

#### Règles appliquées sur le texte
- Tout le message est converti en majuscules.
- Les accents sont retirés (`é` devient `E`, `à` devient `A`) et les ligatures sont transformées (`œ` devient `OE`, `æ` devient `AE`) pour que chaque lettre soit bien chiffrée sans décaler la clé pour le reste du message.
- Les espaces, chiffres et signes de ponctuation sont recopiés tels quels.
- **La clé n'avance que sur les lettres** : sur un espace, une apostrophe, une virgule ou un chiffre, on ne consomme pas de lettre de la clé.

---

### 5. Casseur automatique de Vigenère

#### Cas 1 : La longueur $L$ de la clé est connue
1. On ne garde que les lettres `A` à `Z` du texte chiffré (on ignore les espaces, retours à la ligne et ponctuations).
2. On découpe les lettres en $L$ colonnes : les lettres `1, 1+L, 1+2L...` vont dans la colonne 1, les lettres `2, 2+L, 2+2L...` dans la colonne 2, etc. Ainsi, toutes les lettres d'une même colonne ont été chiffrées avec la même lettre de clé (comme un simple César).
3. En français, la lettre la plus fréquente est le `E`. Dans chaque colonne, on repère donc la lettre qui apparaît le plus souvent : c'est un `E` chiffré.
4. On calcule le décalage :
   $$\text{décalage} = (\text{lettre la plus fréquente} - E) \pmod{26}$$
   Ce décalage donne directement le rang de la lettre de la clé (`0 = A`, `1 = B`, etc.).
5. On assemble les $L$ lettres obtenues pour former la clé, puis on déchiffre le texte complet pour vérifier qu'il est lisible.

#### Cas 2 : La longueur $L$ est inconnue ($L = 2$ à $10$)
1. Pour chaque longueur possible $L$ de `2` à `10`, le programme utilise la méthode ci-dessus pour trouver une clé candidate et déchiffrer le texte.
2. Pour savoir si le texte obtenu est du vrai français, il compte la proportion de mots français très courants (`LE`, `LA`, `LES`, `DE`, `DES`, `DU`, `UN`, `UNE`, `ET`, `EST`, `DANS`, `POUR`, etc.) parmi les mots du texte déchiffré.
3. Un texte chiffré avec une clé de 8 lettres peut parfois produire quelques mots par hasard si on essaie $L = 4$ (autour de 10 % à 13 %). C'est pourquoi le programme exige un **seuil minimal de 18 % de mots courants**, et vérifie que le score atteint au moins **80 % du meilleur score observé**. Il choisit ensuite la plus petite longueur $L$ qui satisfait ces deux conditions.

---

## Structure du projet

```text
BIOMETRIE/
├── cryptobox/                  # Modules Python codés à la main
│   ├── __init__.py
│   ├── utils.py                # Retrait des accents, transformation œ -> OE, æ -> AE
│   ├── cesar.py                # Chiffre de César et force brute (25 clés)
│   ├── substitution.py         # Chiffre par substitution monoalphabétique
│   ├── transposition.py        # Transposition par colonnes
│   ├── vigenere.py             # Chiffrement et déchiffrement de Vigenère
│   └── casseur.py              # Casseur automatique (L connu et L inconnu)
├── web/
│   └── index.html              # Interface Web interactive
├── screenshots/                # Captures d'écran de l'application
├── web_server.py               # Serveur HTTP local (bibliothèque standard Python)
├── cryptobox.py                # Point d'entrée principal (terminal et lanceur Web)
├── solve_all.py                # Script de résolution des challenges
├── test_cryptobox.py           # Tests unitaires automatisés
└── README.md                   # Documentation du projet
```

---

## Résultats obtenus (Groupe / Binôme 34)

| Épreuve | Méthode / Paramètre | Résultat / Flag |
| :--- | :--- | :--- |
| **TP 1 · Message 3 couches** | Transposition `PLUIE` $\to$ Substitution $\to$ César ($k = 10$) | `BSD{VAGABOND}` |
| **TP 2 · Challenge 1 (Vigenère)** | Déchiffrement avec clé `SFMYUHWKCP` | `BSD{SVOZHZJV}` |
| **TP 2 · Challenge 2 (Casseur)** | Analyse fréquentielle avec $L = 6$ | `BSD{TAPGNW}` |
| **TP 2 · Bonus (L inconnue)** | Détection automatique ($L = 8$, 32,6 % de mots courants) | `PCFQEGAD` (`BSD{PCFQEGAD}`) |
