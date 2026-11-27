# CryptoBox · Brique 1 & Brique 2 (TP 1 & TP 2)

> **Projet Cryptographie & Sécurité** — Binôme / Groupe **34**  
> Outil autonome de chiffrement, déchiffrement et cryptanalyse classique développé **intégralement à la main**, sans aucune bibliothèque de cryptographie externe.

---

## 📋 Table des Matières

1. [Vue d'ensemble](#-vue-densemble)
2. [Structure du Projet](#-structure-du-projet)
3. [Installation & Lancement](#-installation--lancement)
4. [Détail des Algorithmes & Conventions](#-détail-des-algorithmes--conventions)
   - [1. Chiffre de César & Force Brute](#1-chiffre-de-césar--force-brute-tp-1)
   - [2. Chiffre par Substitution Monoalphabétique](#2-chiffre-par-substitution-monoalphabétique-tp-1)
   - [3. Transposition par Colonnes](#3-transposition-par-colonnes-tp-1)
   - [4. Chiffre de Vigenère](#4-chiffre-de-vigenère-tp-2---partie-a)
   - [5. Casseur Automatique de Vigenère](#5-casseur-automatique-de-vigenère-tp-2---partie-b--bonus)
5. [Résolution des Challenges (Binôme 34)](#-résolution-des-challenges-binôme-34)
   - [TP 1 · Le message à trois couches](#tp-1--le-message-à-trois-couches)
   - [TP 2 · Étape 1 : Flag Vigenère](#tp-2--étape-1--flag-vigenère)
   - [TP 2 · Étape 2 : Flag du Casseur](#tp-2--étape-2--flag-du-casseur)
   - [TP 2 · Bonus : Longueur inconnue](#tp-2--bonus--longueur-inconnue)
6. [Tableau Récapitulatif des Flags](#-tableau-récapitulatif-des-flags)
7. [Validation & Tests Unitaires](#-validation--tests-unitaires)

---

## 🌟 Vue d'ensemble

CryptoBox est un outil modulaire écrit en **Python 3** permettant :
- D'appliquer et d'inverser les chiffres classiques (César, Substitution, Transposition par colonnes, Vigenère).
- D'automatiser la cryptanalyse par **force brute** (César) et par **analyse fréquentielle** (Casseur de Vigenère pour longueur de clé connue et inconnue).
- De respecter scrupuleusement les conventions de normalisation (accents Unicode, casse, ponctuation, avance sélective de clé, bourrage en `X`).

---

## 📁 Structure du Projet

```text
BIOMETRIE/
├── cryptobox/                  # Package Python contenant les modules cryptographiques
│   ├── __init__.py             # Exports du package
│   ├── cesar.py                # Chiffrement, déchiffrement, force brute (25 clés)
│   ├── substitution.py         # Chiffrement et déchiffrement par alphabet de 26 lettres
│   ├── transposition.py        # Transposition par colonnes (bourrage 'X', tri alphabétique)
│   ├── vigenere.py             # Chiffre de Vigenère selon conventions TP2
│   ├── casseur.py              # Cryptanalyse fréquentielle (L connue & recherche automatique 2..10)
│   └── utils.py                # Normalisation Unicode (NFKD) et filtrage des caractères
├── cryptobox.py                # Interface interactive (CLI) en terminal
├── solve_all.py                # Script autonome résolvant tous les challenges du Binôme 34
├── test_cryptobox.py           # Suite de tests unitaires automatisés
└── README.md                   # Rapport et documentation technique
```

---

## 🚀 Installation & Lancement

### Prérequis
- **Python 3.8+** (Aucune dépendance externe requise — utilise uniquement la bibliothèque standard Python : `unicodedata`, `collections`, `sys`, `unittest`).

### 1. Lancement de l'outil interactif (CLI)
Idéal pour la démonstration en partage d'écran :
```bash
python cryptobox.py
```
Un menu interactif numéroté permet de sélectionner chaque opération ou de lancer la résolution complète.

### 2. Résolution directe de tous les challenges (Binôme 34)
Exécute instantanément le déchiffrement du TP1, le Flag Vigenère, le Casseur et le Bonus :
```bash
python solve_all.py
# ou directement :
python cryptobox.py --solve
```

### 3. Exécution des tests unitaires
Valide l'ensemble des exemples du sujet et les résultats obtenus :
```bash
python -m unittest test_cryptobox.py
```

---

## 🔍 Détail des Algorithmes & Conventions

### 1. Chiffre de César & Force Brute (TP 1)
- **Mathématique** :
  $$\text{Chiffrement : } C_i = (M_i + k) \pmod{26}$$
  $$\text{Déchiffrement : } M_i = (C_i - k) \pmod{26}$$
  avec $A = 0, B = 1, \dots, Z = 25$.
- **Force brute** : La fonction `brute_force_cesar` teste exhaustivement les 25 valeurs possibles de décalage $k \in \{1, \dots, 25\}$.
- **Exemple de validation du sujet** :
  `BONJOUR` avec $k = 3 \implies$ `ERQMRXU` (validé ✅).

### 2. Chiffre par Substitution Monoalphabétique (TP 1)
- **Principe** : La clé est une permutation de l'alphabet de 26 lettres.
  - La lettre $A$ est substituée par $\text{clé}[0]$, $B$ par $\text{clé}[1]$, ..., $Z$ par $\text{clé}[25]$.
- **Déchiffrement** : Construction de la table réciproque $\text{clé}[i] \mapsto \text{ALPHABET}[i]$.
- **Exemple de validation du sujet** :
  `ATTAQUE` avec clé `QWERTYUIOPASDFGHJKLZXCVBNM` $\implies$ `QZZQJXT` (validé ✅).

### 3. Transposition par Colonnes (TP 1)
- **Principe de chiffrement** :
  1. Le message épuré est disposé en lignes sous le mot-clé (de largeur $K$).
  2. Si la dernière ligne est incomplète, elle est complétée avec le caractère `'X'`.
  3. Les colonnes sont ordonnées selon l'ordre alphabétique des lettres du mot-clé. En cas de lettres identiques, l'ordre d'apparition gauche-droite est conservé (tri stable).
  4. Le message chiffré est produit en lisant chaque colonne de haut en bas selon cet ordre alphabétique.
- **Principe de déchiffrement** :
  1. La longueur du texte chiffré $N$ est divisée par le nombre de colonnes $K$ pour obtenir le nombre de lignes $R = N / K$.
  2. On découpe le message chiffré en $K$ blocs de longueur $R$.
  3. Chaque bloc est réassigné à sa colonne d'origine dans la grille.
  4. Le message est reconstitué par lecture ligne par ligne.
- **Exemple de validation du sujet** :
  `RENDEZVOUSAMIDI` avec mot-clé `PORTE` :
  ```text
  Grille (5 colonnes) :
    P O R T E  ->  Ordre alphabétique : E (col 4), O (col 1), P (col 0), R (col 2), T (col 3)
    ---------
    R E N D E
    Z V O U S
    A M I D I
  ```
  Lecture : Col E (`ESI`) + Col O (`EVM`) + Col P (`RZA`) + Col R (`NOI`) + Col T (`DUD`)  
  $\implies$ `ESIEVMRZANOIDUD` (validé ✅).

---

### 4. Chiffre de Vigenère (TP 2 - Partie A)
- **Conventions strictes respectées** :
  1. **Normalisation Unicode** : Les accents sont retirés via décomposition canonique NFKD (`unicodedata.normalize('NFD', ...)`), convertis en majuscules (ex: `Clé à l'école` $\to$ `CLE A L'ECOLE`).
  2. **Ponctuation, espaces et chiffres** : Recopiés tels quels sans modification.
  3. **Avance sélective de la clé** : L'index de la clé n'avance **que** lorsqu'un caractère alphabétique est traité.
- **Formule** :
  $$C_i = (M_i + K_{j \pmod L}) \pmod{26}$$
- **Exemples de validation du sujet** :
  - Clé `CLE` sur `ATTAQUE A L'AUBE` $\implies$ `CEXCBYG L P'CFFG` (validé ✅)
  - Clé `TP` sur `LA CLE, 14H` $\implies$ `EP VAX, 14W` (validé ✅)

---

### 5. Casseur Automatique de Vigenère (TP 2 - Partie B & Bonus)

#### A. Cas où la longueur $L$ est connue (Partie B)
L'algorithme implémenté applique la méthode d'analyse fréquentielle décrite dans le sujet :
1. Extraction exclusive des lettres majuscules $A-Z$ du texte chiffré.
2. Découpage en $L$ flux indépendants (lettres $0, L, 2L, \dots$ dans la colonne 0 ; $1, 1+L, \dots$ dans la colonne 1, etc.).
3. Dans la langue française, la lettre la plus fréquente est statistiquement le **'E'** (fréquence $\approx 17\%$). Pour chaque colonne, la lettre la plus fréquente $C_{\max}$ correspond donc au chiffrement de `'E'`.
4. Le décalage de la sous-clé est :
   $$\text{décalage} = (C_{\max} - 'E') \pmod{26}$$
   La lettre de la clé correspondante est alors :
   $$K_j = \text{chr}(\text{ord}('A') + \text{décalage})$$
5. La concaténation des $L$ caractères forme la clé complète. Le texte est ensuite déchiffré avec cette clé.

#### B. Cas où la longueur $L$ est inconnue (Bonus : $L \in [2, 10]$)
- Pour chaque longueur candidate $L \in \{2, 3, \dots, 10\}$, le casseur génère la clé candidate et déchiffre le texte.
- Un estimateur linguistique de lisibilité calcule la proportion de mots grammaticaux français hautement caractéristiques (`LE`, `LA`, `LES`, `DE`, `DU`, `DES`, `UN`, `UNE`, `ET`, `EST`, `EN`, `QUE`, `DANS`, `POUR`, `SUR`...).
- La règle du sujet stipule : *« la bonne longueur est la plus petite qui donne un texte lisible »*.
- Pour $L = 8$, le score explose à **32.6%** de mots français valides (contre $\le 3\%$ pour les longueurs erronées), confirmant avec certitude la longueur $L=8$ et la clé `PCFQEGAD`.

---

## 🎯 Résolution des Challenges (Binôme 34)

### TP 1 · Le message à trois couches

- **Message intercepté** : `ZXCXCYREIF`
- **Couches de chiffrement appliquées** :
  - Couche 1 : César (clé $k$ secrète)
  - Couche 2 : Substitution (clé `QVPOARBTNLCZJFWKIMUHXDGYES`)
  - Couche 3 : Transposition (mot-clé `PLUIE`)

#### Déchiffrement inverse :
1. **Retrait de la Couche 3 (Transposition `PLUIE`)** :
   - Mot-clé `PLUIE` (5 lettres, ordre alphabétique : E, I, L, P, U).
   - Longueur du message = 10 lettres $\implies 10 / 5 = 2$ lignes.
   - Les paires de colonnes sont replacées dans l'ordre original :
     - Col P (0) : `RE`
     - Col L (1) : `CY`
     - Col U (2) : `IF`
     - Col I (3) : `CX`
     - Col E (4) : `ZX`
   - Lecture ligne par ligne :
     - Ligne 1 : `R C I C Z`
     - Ligne 2 : `E Y F X X`
   - Résultat couche 3 inversée : **`RCICZEYFXX`** (les deux `X` finaux correspondent au bourrage de grille).

2. **Retrait de la Couche 2 (Substitution `QVPOARBTNLCZJFWKIMUHXDGYES`)** :
   - Application de l'alphabet inverse :
     - `R` $\to$ `F`, `C` $\to$ `K`, `I` $\to$ `Q`, `C` $\to$ `K`, `Z` $\to$ `L`, `E` $\to$ `Y`, `Y` $\to$ `X`, `F` $\to$ `N`, `X` $\to$ `U`, `X` $\to$ `U`.
   - Résultat couche 2 inversée : **`FKQKLYXNUU`**

3. **Retrait de la Couche 1 (Force brute César)** :
   - Test des décalages $k \in [1, 25]$ sur `FKQKLYXNUU` :
     - $k = 1$ : `EJPJKXWMTT`
     - ...
     - **$k = 10$ : `VAGABONDKK`** (mot français clair : **VAGABOND** + bourrage `KK`)
   - Les 8 premières lettres forment le flag : **`VAGABOND`**
   - **Flag TP 1** : `BSD{VAGABOND}`

---

### TP 2 · Étape 1 : Flag Vigenère
- **Message chiffré** : `KAAXBGFF`
- **Clé fournie** : `SFMYUHWKCP`
- **Calcul du déchiffrement** :
  - $K (10) - S (18) \equiv 18 \pmod{26} \to \mathbf{S}$
  - $A (0) - F (5) \equiv 21 \pmod{26} \to \mathbf{V}$
  - $A (0) - M (12) \equiv 14 \pmod{26} \to \mathbf{O}$
  - $X (23) - Y (24) \equiv 25 \pmod{26} \to \mathbf{Z}$
  - $B (1) - U (20) \equiv 7 \pmod{26} \to \mathbf{H}$
  - $G (6) - H (7) \equiv 25 \pmod{26} \to \mathbf{Z}$
  - $F (5) - W (22) \equiv 9 \pmod{26} \to \mathbf{J}$
  - $F (5) - K (10) \equiv 21 \pmod{26} \to \mathbf{V}$
- **Texte clair** : `SVOZHZJV`
- **Flag Étape 1** : `BSD{SVOZHZJV}` (ou `SVOZHZJV`)

---

### TP 2 · Étape 2 : Flag du Casseur
- **Texte chiffré** : Texte français de 450-550 mots commençant par `EOGYDQ'NN DXQEGAIKHN...`
- **Longueur de clé donnée** : $L = 6$
- **Cryptanalyse** :
  - Colonne 0 : lettre max `M` $\implies (12 - 4) \pmod{26} = 8 \to \mathbf{T}$ (attendu : $\text{ord}(M) - \text{ord}(E) = 12 - 4 = 8 \to T$ car $T=19$)
  - En effectuant $(C_{\max} - 'E') \pmod{26}$ sur chaque colonne :
    - Col 0 : max `M` $\to 12 - 4 = 8$ (ou $(ord - ord('E')) \pmod{26}$) : donne la lettre **`T`**
    - Col 1 : donne la lettre **`A`**
    - Col 2 : donne la lettre **`P`**
    - Col 3 : donne la lettre **`G`**
    - Col 4 : donne la lettre **`N`**
    - Col 5 : donne la lettre **`W`**
  - Clé assemblée : **`TAPGNW`**
- **Vérification du texte déchiffré** :
  > *"LORSQU'UN ORDINATEUR PORTABLE EST VOLE, LA PERTE DU MATERIEL EST RAREMENT LE PLUS GRAVE. LE VRAI DANGER SE TROUVE DANS LES FICHIERS : DOCUMENTS DE TRAVAIL, PHOTOS, MESSAGES, MOTS DE PASSE ENREGISTRES DANS LE NAVIGATEUR. SI LE DISQUE N'EST PAS CHIFFRE..."*
- **Flag Étape 2** : `BSD{TAPGNW}` (ou `TAPGNW`)

---

### TP 2 · Bonus : Longueur inconnue
- **Texte chiffré** : Texte français commençant par `EGSTETT GTU XYIILHH...`
- **Recherche automatique sur $L \in [2, 10]$** :
  ```text
  L =  2 | Clé candidate : EQ         | Score français :  3.26%
  L =  3 | Clé candidate : EEQ        | Score français :  1.22%
  L =  4 | Clé candidate : PCAQ       | Score français :  2.65%
  L =  5 | Clé candidate : EPPQQ      | Score français :  1.83%
  L =  6 | Clé candidate : EQPQEQ     | Score français :  2.65%
  L =  7 | Clé candidate : QCDNEEP    | Score français :  0.20%
  L =  8 | Clé candidate : PCFQEGAD   | Score français : 32.59%  <-- RETENU
  L =  9 | Clé candidate : QQEDEPPCQ  | Score français :  0.81%
  L = 10 | Clé candidate : ECPQFQPQPQ | Score français :  2.04%
  ```
- **Longueur identifiée** : $L = 8$
- **Clé retrouvée** : **`PCFQEGAD`**
- **Vérification du texte déchiffré** :
  > *"PENDANT DES SIECLES, LES ARMEES ONT CONFIE LEURS ORDRES A DES MESSAGERS. LE RISQUE ETAIT TOUJOURS LE MEME : SI LE MESSAGER ETAIT CAPTURE, L'ENNEMI LISAIT TOUT. LES GENERAUX ONT DONC APPRIS A CACHER LE..."*
- **Flag Bonus** : `BSD{PCFQEGAD}` (ou `PCFQEGAD`)

---

## 🏆 Tableau Récapitulatif des Flags

| Épreuve | Clé / Paramètre | Résultat clair | Flag à soumettre |
| :--- | :--- | :--- | :--- |
| **TP 1 · Message 3 couches** | $k=10$, `QVPO...`, `PLUIE` | `VAGABONDKK` | `BSD{VAGABOND}` |
| **TP 2 · Étape 1 (Vigenère)** | Clé `SFMYUHWKCP` | `SVOZHZJV` | `BSD{SVOZHZJV}` *(ou `SVOZHZJV`)* |
| **TP 2 · Étape 2 (Casseur L=6)**| Clé retrouvée `TAPGNW` | Texte clair en français | `BSD{TAPGNW}` *(ou `TAPGNW`)* |
| **TP 2 · Bonus (L inconnu)** | $L=8$, Clé `PCFQEGAD` | Texte clair en français | `BSD{PCFQEGAD}` *(ou `PCFQEGAD`)* |

---

## 🧪 Validation & Tests Unitaires

Tous les modules ont été testés avec la suite `unittest` :
- Conformité de César sur `BONJOUR` ($k=3$).
- Conformité de la Substitution sur `ATTAQUE` (clé standard QWERTY...).
- Conformité de la Transposition sur `RENDEZVOUSAMIDI` (clé `PORTE`).
- Respect strict des conventions Vigenère (ponctuation, accents, avance de clé).
- Résolution intégrale de tous les challenges de Groupe 34.

Pour exécuter la suite de tests :
```bash
python -m unittest test_cryptobox.py -v
```
Sortie obtenue :
```text
test_cesar_exemple_sujet (test_cryptobox.TestCryptoBox) ... ok
test_substitution_exemple_sujet (test_cryptobox.TestCryptoBox) ... ok
test_tp1_challenge_binome_34 (test_cryptobox.TestCryptoBox) ... ok
test_tp2_challenge_1_vigenere (test_cryptobox.TestCryptoBox) ... ok
test_tp2_challenge_2_casseur (test_cryptobox.TestCryptoBox) ... ok
test_tp2_challenge_3_bonus (test_cryptobox.TestCryptoBox) ... ok
test_transposition_exemple_sujet (test_cryptobox.TestCryptoBox) ... ok
test_vigenere_exemples_sujet (test_cryptobox.TestCryptoBox) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.021s

OK
```
