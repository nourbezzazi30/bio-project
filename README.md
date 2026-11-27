# CryptoBox · Brique 1 & Brique 2 (TP 1 & TP 2)

> **Projet Cryptographie & Sécurité** — Binôme / Groupe **34**  
> Outil cryptographique complet développé **intégralement à la main**, sans aucune bibliothèque externe de cryptographie.  
> Comprend une **Application Web Moderne** (interactive, réactive et visuelle) ainsi qu'une **CLI Terminal**.

---

## 📋 Table des Matières

1. [Vue d'ensemble](#-vue-densemble)
2. [L'Application Web Moderne](#-lapplication-web-moderne)
3. [Structure du Projet](#-structure-du-projet)
4. [Installation & Lancement](#-installation--lancement)
5. [Détail des Algorithmes & Conventions](#-détail-des-algorithmes--conventions)
   - [1. Chiffre de César & Force Brute](#1-chiffre-de-césar--force-brute-tp-1)
   - [2. Chiffre par Substitution Monoalphabétique](#2-chiffre-par-substitution-monoalphabétique-tp-1)
   - [3. Transposition par Colonnes](#3-transposition-par-colonnes-tp-1)
   - [4. Chiffre de Vigenère](#4-chiffre-de-vigenère-tp-2---partie-a)
   - [5. Casseur Automatique de Vigenère](#5-casseur-automatique-de-vigenère-tp-2---partie-b--bonus)
6. [Résolution des Challenges (Binôme 34)](#-résolution-des-challenges-binôme-34)
7. [Tableau Récapitulatif des Flags](#-tableau-récapitulatif-des-flags)
8. [Validation & Tests Unitaires](#-validation--tests-unitaires)

---

## 🌟 Vue d'ensemble

Le sujet précise :
> *« Le langage et l'interface (terminal, fenêtre, web) sont libres. Cet outil sera complété à chaque séance : soignez-le. »*
> *« Début de séance : 2 binômes tirés au sort présentent leur outil en partage d'écran. »*

CryptoBox offre le meilleur des deux mondes :
1. **Une Application Web Moderne & Réactive** : Idéale pour briller lors du tirage au sort en partage d'écran ! Interface sombre cyberpunk/slate, cartes glassmorphism, visualisations en direct, boutons 1-clic pour charger les exemples du sujet et résoudre tous les challenges.
2. **Une Interface CLI en Terminal** : Pour les puristes et les scripts d'évaluation automatique.
3. **Une API HTTP REST locale** : Connectée directement aux algorithmes Python `cryptobox`, sans aucune dépendance tierce (`http.server` intégré de la bibliothèque standard Python).

---

## 💻 L'Application Web Moderne

L'application web propose :
- 🏆 **Onglet Défis Binôme 34** : Timeline animée du déchiffrement des 3 couches du TP 1 (Transposition $\to$ Substitution $\to$ César $k=10$), résolution instantanée de l'Étape 1 (Vigenère), de l'Étape 2 (Casseur $L=6$) et du Bonus ($L=8$), avec cartes de flags et boutons de copie dans le presse-papier.
- 🏛️ **Onglet César** : Slider interactif pour $k \in [1, 25]$, chiffrement en direct et tableau complet de la force brute des 25 clés.
- 🔀 **Onglet Substitution** : Chiffrement/déchiffrement par permutation de 26 lettres.
- 📊 **Onglet Transposition** : Chiffrement/déchiffrement par colonnes avec gestion automatique du bourrage en `X` et ordonnancement selon le mot-clé.
- 🗝️ **Onglet Vigenère** : Respect strict des conventions (accents NFKD, casse, ponctuation et avance de clé uniquement sur les lettres).
- 🕵️ **Onglet Casseur** : Mode longueur connue $L$ et mode automatique $L \in [2, 10]$ avec graphique en barres de lisibilité linguistique en français.

---

## 📁 Structure du Projet

```text
BIOMETRIE/
├── cryptobox/                  # Package Python des algorithmes cryptographiques
│   ├── __init__.py             # Exports du package
│   ├── cesar.py                # Chiffrement, déchiffrement, force brute (25 clés)
│   ├── substitution.py         # Permutation de l'alphabet (26 lettres)
│   ├── transposition.py        # Transposition par colonnes (bourrage 'X', tri alphabétique)
│   ├── vigenere.py             # Vigenère avec conventions TP2 (NFKD, ponctuation, avance clé)
│   ├── casseur.py              # Analyse fréquentielle (L fixé et recherche auto 2 à 10)
│   └── utils.py                # Normalisation Unicode et filtrage
├── web/                        # Interface Web moderne
│   └── index.html              # Frontend responsive autonome (HTML5, CSS3 glassmorphism, JS)
├── web_server.py               # Serveur Web & API REST locale (sans dépendance externe)
├── cryptobox.py                # Interface principale (CLI terminal & lanceur Web)
├── solve_all.py                # Script autonome résolvant tous les challenges en 1 commande
├── test_cryptobox.py           # Suite complète de tests unitaires automatisés
├── .gitignore                  # Exclusion des caches
└── README.md                   # Documentation technique complète
```

---

## 🚀 Installation & Lancement

### Prérequis
- **Python 3.8+** (Aucune bibliothèque tierce à installer avec `pip` !).

### 1. Lancer l'Application Web Moderne (Recommandé pour la présentation)
```bash
python cryptobox.py --web
# ou directement :
python web_server.py
```
> Le serveur local démarre sur `http://localhost:8000` et **ouvre automatiquement votre navigateur par défaut**.

### 2. Lancer le Menu Terminal Interactif
```bash
python cryptobox.py
```
Permet d'utiliser l'outil directement dans le terminal (ou de taper `7` pour basculer vers l'interface web).

### 3. Résolution Directe en Ligne de Commande
Pour afficher immédiatement tous les flags et étapes :
```bash
python solve_all.py
# ou :
python cryptobox.py --solve
```

### 4. Lancer les Tests Unitaires
```bash
python -m unittest test_cryptobox.py -v
```

---

## 🔍 Détail des Algorithmes & Conventions

### 1. Chiffre de César & Force Brute (TP 1)
- **Mathématique** :
  $$\text{Chiffrement : } C_i = (M_i + k) \pmod{26}$$
  $$\text{Déchiffrement : } M_i = (C_i - k) \pmod{26}$$
  avec $A = 0, B = 1, \dots, Z = 25$.
- **Force brute** : La fonction `brute_force_cesar` teste exhaustivement les 25 valeurs possibles de décalage $k \in \{1, \dots, 25\}$.
- **Exemple du sujet** : `BONJOUR` avec $k = 3 \implies$ `ERQMRXU` (validé ✅).

### 2. Chiffre par Substitution Monoalphabétique (TP 1)
- **Principe** : La clé est un alphabet désordonné de 26 lettres distinctes.
  $A \mapsto \text{clé}[0]$, $B \mapsto \text{clé}[1]$, ..., $Z \mapsto \text{clé}[25]$.
- **Déchiffrement** : Construction de la table réciproque $\text{clé}[i] \mapsto \text{ALPHABET}[i]$.
- **Exemple du sujet** : `ATTAQUE` avec clé `QWERTYUIOPASDFGHJKLZXCVBNM` $\implies$ `QZZQJXT` (validé ✅).

### 3. Transposition par Colonnes (TP 1)
- **Chiffrement** :
  1. Le message épuré est disposé en lignes sous le mot-clé (de largeur $K$).
  2. Si la dernière ligne est incomplète, elle est complétée avec le caractère `'X'`.
  3. Les colonnes sont numérotées selon l'ordre alphabétique des lettres du mot-clé (tri stable pour préserver l'ordre gauche-droite en cas de doublons).
  4. Lecture colonne par colonne dans cet ordre.
- **Déchiffrement** : Découpage du texte chiffré en $K$ blocs de taille $R = N / K$, réassignation à leurs colonnes d'origine et lecture ligne par ligne.
- **Exemple du sujet** : `RENDEZVOUSAMIDI` avec mot-clé `PORTE` $\implies$ `ESIEVMRZANOIDUD` (validé ✅).

---

### 4. Chiffre de Vigenère (TP 2 - Partie A)
- **Conventions strictes respectées** :
  1. **Normalisation Unicode** : Les accents sont retirés via décomposition canonique NFKD (`unicodedata.normalize('NFD', ...)`), puis convertis en majuscules (ex: `Clé à l'école` $\to$ `CLE A L'ECOLE`).
  2. **Ponctuation, espaces et chiffres** : Recopiés tels quels sans modification.
  3. **Avance sélective de la clé** : L'index de la clé n'avance **que** lorsqu'un caractère alphabétique est chiffré/déchiffré.
- **Exemples du sujet** :
  - Clé `CLE` sur `ATTAQUE A L'AUBE` $\implies$ `CEXCBYG L P'CFFG` (validé ✅)
  - Clé `TP` sur `LA CLE, 14H` $\implies$ `EP VAX, 14W` (validé ✅)

---

### 5. Casseur Automatique de Vigenère (TP 2 - Partie B & Bonus)

#### A. Cas où la longueur $L$ est connue (Partie B)
1. Filtrage pour ne conserver que les lettres majuscules $A-Z$.
2. Découpage en $L$ colonnes indépendantes (lettres $0, L, 2L\dots$ dans la colonne 0 ; $1, 1+L\dots$ dans la colonne 1, etc.).
3. Dans chaque colonne, recherche de la lettre la plus fréquente $C_{\max}$ (représentant la lettre `'E'`).
4. Décalage = $(C_{\max} - 'E') \pmod{26}$. La lettre de clé est :
   $$K_j = \text{chr}(\text{ord}('A') + \text{décalage})$$
5. Assemblage des $L$ lettres pour former la clé et déchiffrement.

#### B. Cas où la longueur $L$ est inconnue (Bonus : $L \in [2, 10]$)
- Pour chaque longueur candidate $L \in \{2, 3, \dots, 10\}$, calcul de la clé candidate et évaluation de la proportion de mots grammaticaux français fréquents (`LE`, `LA`, `LES`, `DE`, `DU`, `DES`, `UN`, `UNE`, `ET`, `EST`, `EN`, `QUE`, `DANS`, `POUR`...).
- Pour $L = 8$, le score atteint **32.6%** de mots français valides (contre $\le 3\%$ pour les autres longueurs), confirmant la longueur $L=8$ et la clé `PCFQEGAD`.

---

## 🎯 Résolution des Challenges (Binôme 34)

### TP 1 · Le message à trois couches
- **Message intercepté** : `ZXCXCYREIF`
- **Déchiffrement (ordre inverse)** :
  1. Couche 3 (Transposition `PLUIE`) $\implies$ `RCICZEYFXX`
  2. Couche 2 (Substitution `QVPOARBTNLCZJFWKIMUHXDGYES`) $\implies$ `FKQKLYXNUU`
  3. Couche 1 (César, $k=10$) $\implies$ `VAGABONDKK`
- **Flag (8 premières lettres)** : **`BSD{VAGABOND}`**

### TP 2 · Étape 1 : Flag Vigenère
- **Message chiffré** : `KAAXBGFF` | **Clé** : `SFMYUHWKCP`
- **Texte clair** : `SVOZHZJV`
- **Flag** : **`BSD{SVOZHZJV}`** *(ou `SVOZHZJV`)*

### TP 2 · Étape 2 : Flag du Casseur ($L = 6$)
- **Texte chiffré** : Texte commençant par `EOGYDQ'NN DXQEGAIKHN...`
- **Clé retrouvée** : **`TAPGNW`**
- **Flag** : **`BSD{TAPGNW}`** *(ou `TAPGNW`)*

### TP 2 · Bonus : Longueur inconnue ($L \in [2, 10]$)
- **Texte chiffré** : Texte commençant par `EGSTETT GTU XYIILHH...`
- **Longueur identifiée** : $L = 8$
- **Clé retrouvée** : **`PCFQEGAD`**
- **Flag Bonus** : **`BSD{PCFQEGAD}`** *(ou `PCFQEGAD`)*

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

Exécution de la suite de tests :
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
