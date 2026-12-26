# CryptoBox — Bezzazi & Makhloufi

Projet de **cryptographie et biométrie** réalisé en binôme (**Bezzazi & Makhloufi**, Master 2 Bioinformatique) en **Python 3**.

L'objectif est de construire, brique par brique, un outil complet permettant de **chiffrer**, **déchiffrer**, **casser des chiffrements classiques**, **vérifier l'intégrité de fichiers** et **comparer des empreintes digitales**. Tous les algorithmes cryptographiques sont codés **à la main**, sans bibliothèque de cryptographie externe (seule la bibliothèque standard `hashlib` est utilisée pour SHA-256, et `opencv-python` / `numpy` pour la lecture et la comparaison d'images).

---

## Sommaire

1. [Installation et lancement](#installation-et-lancement)
2. [Captures d'écran](#captures-décran)
3. [Vue d'ensemble théorique : symétrique, asymétrique, hachage et biométrie](#vue-densemble-théorique)
4. [Brique 1 · Chiffrements classiques (César, Substitution, Transposition)](#brique-1--chiffrements-classiques)
5. [Brique 2 · Chiffre de Vigenère et casseur automatique](#brique-2--vigenère-et-casseur-automatique)
6. [Brique 3A · RSA jouet (clé publique, clé privée et sécurité)](#brique-3a--rsa-jouet)
7. [Brique 3B · Empreintes SHA-256 (sens unique et effet avalanche)](#brique-3b--empreintes-sha-256)
8. [Brique 4 · Biométrie : comparaison d'empreintes digitales (TP Enquête)](#brique-4--biométrie-et-enquête)
9. [Points corrigés au fil des retours](#points-corrigés-au-fil-des-retours)
10. [Structure du projet](#structure-du-projet)

---

## Installation et lancement

### Prérequis
- **Python 3.8+**
- Pour le module biométrie (`enquete/` et `cryptobox/biometrie.py`) :
  ```bash
  pip install opencv-python numpy
  ```
*(Toutes les autres briques fonctionnent uniquement avec la bibliothèque standard Python.)*

### 1. Interface Web (recommandée)
```bash
python cryptobox.py --web
# ou directement :
python web_server.py
```
Le serveur local démarre sur `http://localhost:8000` et ouvre automatiquement le navigateur. On peut aussi ouvrir `web/index.html` directement dans un navigateur : tous les modules texte, RSA et SHA-256 fonctionnent côté client en JavaScript. Seule la partie **Biométrie (OpenCV)** a besoin du serveur Python local.

### 2. Menu en ligne de commande
```bash
python cryptobox.py
```
Donne accès à tous les modules depuis le terminal : César (chiffrer, déchiffrer, force brute), Substitution, Transposition, Vigenère, Casseur de Vigenère, RSA jouet, SHA-256 et Biométrie. Si un chemin de fichier n'existe pas, le programme affiche un message simple : `Fichier introuvable : '...'`.

### 3. Script d'enquête biométrique (TP 4 · Team 34)
```bash
# Lance directement l'analyse sur enquete/trace_team34.png et les 49 empreintes officielles
python enquete/enquete.py

# Ou sur n'importe quelle autre trace et dossier de suspects :
python enquete/enquete.py chemin/trace.png chemin/dossier_suspects/ --seuil 0.60 --message "MESSAGE CHIFFRE"
```

### 4. Tests unitaires
```bash
python -m unittest test_cryptobox.py -v
```
Vérifie automatiquement les exemples de l'énoncé, les ligatures (`œ` → `OE`, `æ` → `AE`), la détection de longueur du casseur Vigenère, RSA jouet, SHA-256, les messages d'erreur de fichier introuvable et la cohérence entre `enquete/enquete.py` et `cryptobox/biometrie.py`.

---

## Captures d'écran

### Accueil de la plateforme Web
![Accueil CryptoBox](screenshots/01_accueil.png)

### Déchiffrement en chaîne (Transposition, Substitution, César)
![Pipeline de déchiffrement](screenshots/02_pipeline.png)

### Casseur automatique de Vigenère
![Casseur de Vigenère](screenshots/03_casseur_vigenere.png)

### Outils des chiffrements classiques
![Simulateur CryptoBox](screenshots/04_workbench.png)

### RSA jouet : fabrication de clés, chiffrement et factorisation
![RSA jouet](screenshots/05_rsa_jouet.png)

### Empreintes SHA-256 : hachage, comparaison de fichiers et force brute
![Empreintes SHA-256](screenshots/06_sha256.png)

### Biométrie : comparaison d'empreintes digitales (TP 4)
![Biométrie Empreintes](screenshots/07_biometrie.png)

---

## Vue d'ensemble théorique

Les quatre briques du projet couvrent **quatre grandes familles** de la sécurité informatique :

| Famille | Exemples dans CryptoBox | Peut-on revenir en arrière ? | Clé utilisée | Objectif principal |
| :--- | :--- | :--- | :--- | :--- |
| **Chiffrement symétrique** | César, Substitution, Transposition, Vigenère | Oui, avec la clé | **La même clé** pour chiffrer et déchiffrer | Cacher le contenu d'un message |
| **Chiffrement asymétrique** | RSA jouet | Oui, mais **seulement** avec la clé privée | **Une paire** : clé publique `(n, e)` + clé privée `(n, d)` | Cacher un message sans devoir partager la clé secrète à l'avance |
| **Fonction de hachage** | SHA-256 | **Non** (sens unique) | Aucune clé | Vérifier qu'un fichier n'a pas été modifié, stocker un mot de passe |
| **Biométrie** | Corrélation d'empreintes (OpenCV) | Sans objet (comparaison par score) | L'empreinte du doigt elle-même | Reconnaître une personne à partir d'une trace physique |

Une erreur fréquente est de confondre **chiffrer** et **hacher** :
- **Chiffrer** sert à **retrouver le message original** plus tard (avec une clé).
- **Hacher** produit une sorte d'**empreinte numérique fixe** qui ne permet **pas** de retrouver le texte d'origine.

---

## Brique 1 · Chiffrements classiques

Pour cette première brique, on travaille uniquement sur les **26 lettres majuscules `A` à `Z`**, sans espaces ni accents, en associant à chaque lettre son rang : `A = 0, B = 1, ..., Z = 25`.

### 1.1 Chiffre de César et force brute (`cryptobox/cesar.py`)

#### Principe et formules
On décale chaque lettre d'un nombre fixe `k` dans l'alphabet (en revenant au début après `Z` grâce au modulo 26) :
- **Chiffrement** : $C = (M + k) \bmod 26$
- **Déchiffrement** : $M = (C - k) \bmod 26$

*Exemple déroulé (`BONJOUR`, `k = 3`)* :
- `B(1) + 3 = 4 → E`, `O(14) + 3 = 17 → R`, `N(13) + 3 = 16 → Q`, `J(9) + 3 = 12 → M`, `O(14) + 3 = 17 → R`, `U(20) + 3 = 23 → X`, `R(17) + 3 = 20 → U`.
- Résultat : `BONJOUR` → **`ERQMRXU`**.

#### Théorie : pourquoi César n'est pas sûr
Il n'existe que **25 décalages possibles** (`k = 1` à `25`, puisque `k = 0` et `k = 26` laissent le texte intact). Un attaquant n'a donc aucune difficulté à tous les essayer (**force brute**) et à lire la seule ligne qui a un sens. De plus, chaque lettre est toujours remplacée par la même lettre : les fréquences du français ne sont pas cachées.

---

### 1.2 Chiffre par substitution monoalphabétique (`cryptobox/substitution.py`)

#### Principe
La clé est un alphabet complet de **26 lettres distinctes**. La 1re lettre remplace `A`, la 2e remplace `B`, etc. Pour déchiffrer, on lit la correspondance à l'envers.

*Exemple vérifié* : avec la clé `QWERTYUIOPASDFGHJKLZXCVBNM` (`A → Q`, `T → Z`, `U → X`, `E → T`), le mot `ATTAQUE` donne **`QZZQJXT`**.

#### Théorie : beaucoup plus de clés, mais toujours cassable
Le nombre de clés possibles vaut :
$$26! = 403\,291\,461\,126\,605\,635\,584\,000\,000 \approx 4 \times 10^{26}$$
La force brute est donc impossible. Pourtant, la substitution reste **vulnérable à l'analyse fréquentielle** sur un texte assez long : comme un `E` est toujours remplacé par la même lettre chiffrée, il suffit de repérer les lettres les plus fréquentes du texte chiffré pour reconstruire petit à petit la table de remplacement.

---

### 1.3 Transposition par colonnes (`cryptobox/transposition.py`)

#### Principe
Contrairement à César et à la substitution qui **changent les lettres** (*substitution*), la transposition **ne change pas les lettres mais seulement leur ordre** (*permutation*) :
1. On écrit le message en lignes sous le mot-clé. Si la dernière ligne n'est pas pleine, on complète avec des `X`.
2. On numérote les colonnes selon l'ordre alphabétique des lettres du mot-clé.
3. On lit chaque colonne de haut en bas dans cet ordre.

*Exemple déroulé (`RENDEZVOUSAMIDI`, mot-clé `PORTE`)* :

| P (3) | O (2) | R (4) | T (5) | E (1) |
| :---: | :---: | :---: | :---: | :---: |
| R | E | N | D | E |
| Z | V | O | U | S |
| A | M | I | D | I |

Ordre alphabétique : `E(1)` → `ESI`, `O(2)` → `EVM`, `P(3)` → `RZA`, `R(4)` → `NOI`, `T(5)` → `DUD`.  
En collant ces colonnes, on obtient **`ESIEVMRZANOIDUD`**.

Pour déchiffrer, on calcule la hauteur de chaque colonne (`longueur / nombre de colonnes`), on découpe le texte chiffré dans l'ordre alphabétique pour remplir le tableau colonne par colonne, puis on relit ligne par ligne.

#### Combiner plusieurs couches
Dans un chiffrement à plusieurs couches (par exemple **César → Substitution → Transposition**), chaque couche apporte une protection supplémentaire (mélanger les lettres puis mélanger leurs positions). Mais pour déchiffrer, il suffit de **retirer les couches dans l'ordre inverse** de celui où elles ont été posées : la dernière appliquée est toujours la première à retirer.

---

## Brique 2 · Vigenère et casseur automatique

### 2.1 Chiffrement et déchiffrement de Vigenère (`cryptobox/vigenere.py`)

#### Théorie : du monoalphabétique au polyalphabétique
Dans César, on utilise toujours le même décalage `k`. Dans **Vigenère**, on utilise une **clé** (un mot) que l'on répète sous le message : chaque lettre de la clé donne un décalage différent (`A = 0, B = 1, ..., Z = 25`). C'est un chiffrement **polyalphabétique** : une même lettre du texte clair (comme `E`) ne donne donc pas toujours la même lettre chiffrée, ce qui brouille les fréquences à première vue.

- **Chiffrement** : $C_i = (M_i + K_j) \bmod 26$
- **Déchiffrement** : $M_i = (C_i - K_j) \bmod 26$

#### Conventions respectées (`cryptobox/utils.py`)
1. Tout est mis en **majuscules** et les accents sont retirés (`é → E`, `à → A`, `ç → C`, etc.).
2. Les ligatures sont transformées **avant** le retrait des accents : **`œ → OE`** et **`æ → AE`**.
   - *Pourquoi c'est important ?* Si `œ` était ignoré au lieu d'être écrit `OE`, le mot « cœur » consommerait 0 lettre de clé au lieu de 2 (`O` et `E`), et **tout le reste du message serait décalé et illisible**.
3. Les espaces, chiffres et ponctuations sont **recopiés tels quels**.
4. L'indice `j` de la clé **n'avance que sur les lettres `A` à `Z`**.

*Exemple vérifié avec accents, ligature et ponctuation* :
- Texte original : `Le cœur à l'école, 14h!`
- Texte normalisé : `LE COEUR A L'ECOLE, 14H!`
- Clé : `CLE` (décalages `C=2, L=11, E=4`) → résultat : **`NP GQPYT L P'GNSNP, 14L!`**
- Autres exemples de référence : `CLE` sur `ATTAQUE A L'AUBE` → **`CEXCBYG L P'CFFG`** ; `TP` sur `LA CLE, 14H` → **`EP VAX, 14W`**.

---

### 2.2 Casseur automatique de Vigenère (`cryptobox/casseur.py`)

#### Pourquoi Vigenère se casse malgré tout
Dès qu'on connaît (ou qu'on devine) la longueur `L` de la clé, Vigenère redevient simplement **`L` chiffres de César séparés** : toutes les lettres placées à la même position dans la clé ont subi exactement le même décalage.

#### Étapes quand la longueur `L` est connue
1. On garde **uniquement les lettres `A` à `Z`** du texte chiffré (espaces, retours à la ligne et ponctuation ne comptent pas).
2. On découpe ces lettres en **`L` colonnes** :
   - colonne 1 : lettres `1, 1+L, 1+2L, ...`
   - colonne 2 : lettres `2, 2+L, 2+2L, ...`
   - ... jusqu'à la colonne `L`.
3. Dans chaque colonne, on cherche la **lettre la plus fréquente**. En français, sur un texte assez long, c'est presque toujours un **`E`** chiffré.
4. On en déduit le décalage :
   $$\text{décalage} = (\text{rang de la lettre la plus fréquente} - \text{rang de E}) \bmod 26$$
   *(Par exemple, si la lettre la plus fréquente est `H` de rang 7, alors `7 - 4 = 3`, donc la lettre de clé est `D`.)*
5. On assemble les `L` lettres obtenues pour reformer la clé, puis on déchiffre tout le texte avec notre module Vigenère pour vérifier qu'il est lisible.

#### Quand la longueur `L` est inconnue (`L = 2` à `10`)
- Le programme essaie toutes les longueurs `L` de `2` à `10`, obtient une clé candidate et déchiffre le texte pour chacune.
- Il mesure ensuite la **proportion de mots français courants** (`LE`, `LA`, `LES`, `DE`, `DES`, `ET`, `EST`, `DANS`, `POUR`, etc.) dans le texte obtenu.
- **Critère de choix** : au lieu d'un seuil trop bas (comme 8 %, qui faisait parfois choisir à tort `L = 4` sur une vraie clé de `8` lettres), le programme retient la **plus petite longueur** dont le score atteint :
  - **au moins 18 %** de mots français courants, **ET**
  - **au moins 80 % du meilleur score observé** sur `[2..10]`.
  Cela écarte les faux positifs partiels où seule une moitié des colonnes est correcte.

*Limite à connaître* : cette attaque fonctionne bien sur un texte français assez long (quelques centaines de mots). Sur un texte très court, la lettre `E` n'est pas forcément majoritaire dans chaque colonne et l'estimation devient incertaine.

---

## Brique 3A · RSA jouet

Module : [`cryptobox/rsa_jouet.py`](cryptobox/rsa_jouet.py) — **entièrement codé à la main**, sans bibliothèque RSA ni fonction `pow(m, e, n)`.

### Théorie : clé publique et clé privée
Avec un chiffrement symétrique (César, Vigenère), deux personnes doivent d'abord se mettre d'accord sur la même clé secrète — ce qui est compliqué à distance si quelqu'un écoute le réseau.

**RSA** résout ce problème grâce au **chiffrement asymétrique**, qui repose sur une **paire de clés** :
- **La clé publique `(n, e)`** : elle peut être donnée à **tout le monde** (on peut même l'afficher publiquement). Elle sert uniquement à **chiffrer** un message.
- **La clé privée `(n, d)`** : elle est gardée **secrète** par le destinataire et ne doit jamais être partagée. Elle est la seule à pouvoir **déchiffrer** ce qui a été chiffré avec la clé publique.

**Image simple (le cadenas)** : imaginez que vous distribuez des cadenas ouverts (`clé publique`). N'importe qui peut enfermer un mot dans une boîte et fermer le cadenas, mais une fois fermé, même la personne qui a fermé la boîte ne peut plus la rouvrir. Seul vous, qui possédez la clé (`clé privée`), pouvez l'ouvrir.

```text
Expéditeur                       Réseau (public)                      Destinataire
message m  --[chiffre avec (n, e)]-->  nombre c  --[déchiffre avec (n, d)]-->  message m
                                      (incompréhensible
                                       sans d)
```

### Comment les clés sont fabriquées et utilisées
1. On choisit deux nombres premiers distincts `p` et `q`, et un exposant public `e`.
2. On calcule :
   - $n = p \times q$ (le *module*, commun aux deux clés)
   - $\varphi = (p - 1) \times (q - 1)$ (l'indicateur d'Euler, gardé secret)
3. **Vérification de `e`** : aucun entier de `2` à `e` ne doit diviser à la fois `e` et `φ` (`e` et `φ` doivent être premiers entre eux). Sinon, l'exposant privé `d` n'existe pas.
4. **Calcul de `d`** : on teste `d = 1, 2, 3, ...` jusqu'à trouver $(e \times d) \bmod \varphi = 1$.
5. **Puissance modulaire à la main (`puissance_mod(m, e, n)`)** :
   - On initialise `r = 1`, puis on répète `e` fois : `r = (r * m) % n`.
   - Faire `% n` **à chaque tour de boucle** est essentiel : cela garde `r` toujours inférieur à `n` au lieu de calculer un nombre gigantesque comme $m^e$ qui saturerait vite la mémoire.
6. **Chiffrement et déchiffrement** :
   - Chiffrement : $c = m^e \bmod n$ (`puissance_mod(m, e, n)`)
   - Déchiffrement : $m = c^d \bmod n$ (`puissance_mod(c, d, n)`)
   - Pour un mot (il faut $n > 25$), chaque lettre (`A = 0, B = 1, ..., Z = 25`) est chiffrée séparément en un nombre.

### Exemple complet déroulé à la main
Prenons `p = 5`, `q = 11`, `e = 3` :
- $n = 5 \times 11 = 55$
- $\varphi = (5 - 1) \times (11 - 1) = 4 \times 10 = 40$
- `e = 3` : ni `2` ni `3` ne divisent à la fois `3` et `40`, donc `e` est valide.
- Recherche de `d` : on cherche $(3 \times d) \bmod 40 = 1$. Pour **`d = 27`**, on a $3 \times 27 = 81 = 2 \times 40 + 1$, donc $81 \bmod 40 = 1$.
- **Clé publique** : `(55, 3)`. **Clé privée** : `(55, 27)`.
- Chiffrer le nombre `9` : $9^3 \bmod 55 = 729 \bmod 55 =$ **`14`**. Déchiffrer `14` : $14^{27} \bmod 55 =$ **`9`**.
- Chiffrer le mot `BSD` (`B = 1, S = 18, D = 3`) :
  - `1³ mod 55 = 1`, `18³ mod 55 = 5832 mod 55 = 2`, `3³ mod 55 = 27` → **`1 2 27`**.

### Pourquoi RSA est sûr en pratique
La sécurité de RSA repose sur l'écart énorme entre deux calculs inverses :
- **Multiplier** deux très grands nombres premiers `p` et `q` (de plusieurs centaines de chiffres dans le vrai RSA, par exemple des clés de 2048 ou 4096 bits) pour obtenir $n = p \times q$ prend **moins d'une milliseconde**.
- **Factoriser `n`** (retrouver `p` et `q` en ne connaissant que `n` dans la clé publique) devient **extrêmement difficile** dès que `n` est très grand : aucun algorithme connu sur un ordinateur classique ne permet de le faire en un temps raisonnable.

Or, un attaquant qui ne connaît que `(n, e)` **ne peut pas calculer $\varphi = (p - 1)(q - 1)$ sans connaître `p` et `q`**, et **ne peut pas calculer la clé privée `d` sans connaître `φ`**.

### Pourquoi notre « RSA jouet » se casse facilement
Dans ce TP, deux choix pédagogiques rendent le système volontairement faible :
1. **`n` est très petit** (quelques milliers) : notre fonction `casser_rsa(n, e)` teste simplement les diviseurs `2, 3, 4, ...` de `n`, retrouve rapidement `p` et `q`, puis recalcule `φ` et `d`.
2. **Chaque lettre est chiffrée seule** : deux lettres identiques produisent toujours le même nombre chiffré (comme une substitution). En vrai RSA, on chiffre des blocs complets auxquels on ajoute un remplissage aléatoire (*padding*).

---

## Brique 3B · Empreintes SHA-256

Module : [`cryptobox/sha256_utils.py`](cryptobox/sha256_utils.py) — utilise la bibliothèque standard Python `hashlib`.

### Principe
SHA-256 est une **fonction de hachage cryptographique**. Quelle que soit la taille de l'entrée (un texte vide, un mot de 3 lettres ou un fichier de plusieurs gigaoctets), elle renvoie **toujours** une empreinte de taille fixe : **256 bits**, représentés par **64 caractères hexadécimaux** (`0–9` et `a–f`).

Exemples de référence :
- `""` (texte vide) → `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- `"abc"` → `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad`
- `"BSD"` → `49d9777da612e1f4e9269fa9f93ea324a66f9dcc7722ad812de124ef3f266d93`

### Propriété 1 : le sens unique (irréversibilité)
Calculer l'empreinte SHA-256 d'un texte est très rapide, mais il est **impossible de faire le calcul en sens inverse** : à partir des 64 caractères d'une empreinte, il n'existe aucune formule pour retrouver le message original. On parle de fonction **à sens unique** (comme un mixeur : facile d'obtenir le jus à partir des fruits, impossible de reconstruire les fruits à partir du jus).

**Conséquence pratique (force brute)** : pour retrouver un mot de passe à partir de son empreinte SHA-256, la seule méthode est de **deviner des candidats**, calculer leur empreinte et vérifier si elle correspond. C'est ce que fait notre fonction `retrouver_mot_de_passe_4_lettres()` en testant de `AAAA` à `ZZZZ` :

| Format du mot de passe | Nombre de combinaisons à tester |
| :--- | :--- |
| 4 lettres majuscules (`AAAA` → `ZZZZ`) | $26^4 = 456\,976$ (quelques instants sur un PC) |
| 8 lettres majuscules | $26^8 = 208\,827\,064\,576$ (plus de 200 milliards) |
| 12 caractères (majuscules, minuscules, chiffres) | $62^{12} \approx 3{,}2 \times 10^{21}$ (irréalisable par force brute simple) |

C'est pour cette raison qu'on stocke l'empreinte SHA-256 des mots de passe plutôt que le texte en clair — **à condition** que les mots de passe soient suffisamment longs et variés.

### Propriété 2 : l'effet avalanche
On appelle **effet avalanche** le fait qu'une modification minuscule en entrée (**un seul bit, une lettre, une majuscule ou un espace**) change complètement l'empreinte en sortie, sans aucun lien visible entre les deux empreintes (en moyenne, **environ la moitié des 256 bits** basculent).

*Exemple réel calculé avec Python (`"Bonjour"` vs `"bonjour"` — une seule lettre change de casse)* :
- `SHA-256("Bonjour")` = `9172e8eec99f144f72eca9a568759580edadb2cfd154857f07e657569493bc44`
- `SHA-256("bonjour")` = `2cb4b1431b84ec15d35ed83bb927e27e8967d75f4bcd9cc4b25c8d879ae23e18`
- **Différence mesurée** : **134 bits sur 256** sont différents (**52,3 %**) et **62 caractères hexadécimaux sur 64** ont changé.

**Résistance aux collisions** : en plus du sens unique et de l'effet avalanche, il est pratiquement impossible de fabriquer volontairement deux fichiers différents ayant la même empreinte SHA-256. C'est ce qui rend la comparaison de fichiers fiable : si deux fichiers donnent la même empreinte, ils sont **identiques** ; si elles diffèrent, au moins un octet a été **modifié**.

### Comment c'est codé chez nous
- **Texte** : encodé en UTF-8 puis passé à `hashlib.sha256(...)`.
- **Fichier** : ouvert en binaire (`"rb"`) et lu par **blocs de 64 Ko** (`65536` octets) pour éviter de charger un gros fichier entier en mémoire. Si le fichier n'existe pas, une erreur simple est renvoyée : `Fichier introuvable : '...'`.
- **Comparaison** : compare simplement les deux empreintes hexadécimales obtenues (`h1 == h2`).
- **Force brute 4 lettres** : parcourt toutes les combinaisons avec `itertools.product(string.ascii_uppercase, repeat=4)` jusqu'à trouver la correspondance.

---

## Brique 4 · Biométrie et enquête

Dossier : [`enquete/`](enquete/) · Module réutilisable : [`cryptobox/biometrie.py`](cryptobox/biometrie.py).

### Théorie : comment reconnaître une empreinte digitale
La **biométrie** consiste à identifier une personne à partir d'une caractéristique physique mesurable (empreinte digitale, iris, visage…). Les empreintes digitales présentent un motif unique de crêtes (traits sombres) et de sillons (espaces clairs).

Dans les systèmes professionnels, on repère des points particuliers appelés **minuties** (bifurcations, fins de crêtes). Dans ce TP, on utilise une méthode plus simple et directe : la **corrélation de motifs** (*template matching*) sur l'image elle-même, adaptée au cas où la trace relevée est **partielle, tournée, floue et incomplète**.

### Explication étape par étape de l'algorithme (`score(trace, empreinte)`)
1. **Chargement en niveaux de gris** : la couleur n'apporte aucune information utile sur des empreintes noir et blanc, seul le contraste entre crêtes et sillons compte. *(Sous Windows, nous passons par `np.fromfile` + `cv2.imdecode` car `cv2.imread` échoue quand un chemin contient des accents ou des symboles comme `·`.)*
2. **Réduction à 50 %** (`fx=0.5, fy=0.5`) : l'image contient 4 fois moins de pixels, ce qui accélère beaucoup la comparaison sur 49 suspects tout en conservant la forme générale des crêtes.
3. **Essai de rotations (`-60°` à `+60°`, pas de `3°`)** : la trace laissée sur la clé USB n'est pas forcément droite. Tester 41 orientations permet de retrouver la bonne inclinaison.
4. **Découpe du centre** (`r[h//4 : 3*h//4, w//4 : 3*w//4]`) : le bord de la trace contient du fond gris provenant de la surface de la clé USB. Si on le gardait, le score serait faussé par la couleur du fond plutôt que par les crêtes du doigt.
5. **Corrélation normalisée (`cv2.TM_CCOEFF_NORMED`)** : OpenCV fait glisser ce morceau central à toutes les positions possibles sur l'empreinte complète du suspect et calcule un score entre **`-1`** et **`+1`** :
   - proche de **`+1`** : les motifs sombres et clairs coïncident très bien ;
   - proche de **`0`** : aucune ressemblance particulière ;
   - proche de **`-1`** : motifs inversés.
   L'avantage de la version *normalisée* est qu'elle reste fiable même si une image est globalement un peu plus claire ou plus sombre que l'autre.
6. **Seuil de décision `0,60`** : en biométrie, aucun capteur réel ne donne un score parfait de `1,00` (à cause du flou, du bruit et des trous). On fixe donc un **seuil** :
   - Un seuil **trop bas** crée des **faux positifs** (accuser quelqu'un qui n'est pas le coupable).
   - Un seuil **trop haut** crée des **faux négatifs** (rater le vrai coupable).
   Dans l'énoncé, le seuil est fixé à **`0,60`** : au-dessus, le suspect est considéré comme coupable et sa clé sert à déchiffrer le message Vigenère ; sinon, personne ne correspond.

### Les deux pièges du TP
- **Le faux jumeau** : une empreinte qui ressemble beaucoup à la trace à l'œil nu (score moyen), mais une autre empreinte — le vrai coupable — obtient un score nettement supérieur à `0,60`.
- **Le faux doigt** : la trace n'appartient à **personne** de la promotion ; aucun score ne dépasse `0,60`, et la réponse attendue est **`INCONNU`**.

### Résultat pour la Team 34 (résumé)
Comparaison effectuée avec `python enquete/enquete.py` sur les **49 empreintes officielles** du fichier de police (`enquete/suspects/`, équipes `1` à `52` hors `6`, `12` et `16` absentes du fichier), avec le seuil **`0,60`** :

| Rang | Fichier | Clé | Score | Angle | Verdict |
| :---: | :--- | :--- | :---: | :---: | :--- |
| 1 | `Team35_ORCHIDEE.png` | `ORCHIDEE` | `0.4075` | `+57°` | Non (`<= 0,60`) |
| 2 | `Team18_BASILIC.png` | `BASILIC` | `0.3859` | `+57°` | Non (`<= 0,60`) |
| 3 | `Team52_ANIS.png` | `ANIS` | `0.3445` | `+54°` | Non (`<= 0,60`) |
| 4 | `Team08_PLATANE.png` | `PLATANE` | `0.3242` | `+54°` | Non (`<= 0,60`) |
| 5 | `Team05_MENTHE.png` | `MENTHE` | `0.3199` | `+42°` | Non (`<= 0,60`) |
| 6 | `Team51_CUMIN.png` | `CUMIN` | `0.3119` | `+54°` | Non (`<= 0,60`) |
| 7 | `Team43_ACACIA.png` | `ACACIA` | `0.3098` | `+39°` | Non (`<= 0,60`) |
| 8 | `Team42_SEQUOIA.png` | `SEQUOIA` | `0.3073` | `+36°` | Non (`<= 0,60`) |
| 9 | `Team38_ERABLE.png` | `ERABLE` | `0.3071` | `+12°` | Non (`<= 0,60`) |
| 10 | `Team39_BOULEAU.png` | `BOULEAU` | `0.3032` | `+39°` | Non (`<= 0,60`) |

- **Piège rencontré : le faux doigt** → réponse finale : **`INCONNU`**.
- **Vérifications complémentaires effectuées** : rotation complète `360°` (`0.4075`, `ORCHIDEE`), pas fin de `1°` (`0.4080`, `ORCHIDEE`), trace retournée en miroir sur `360°` (`0.3677`, `SEQUOIA`), multi-échelles `0.75–1.25` (`0.3930`, `PLATANE`), et test de déchiffrement Vigenère avec les 49 clés officielles (`0` phrase lisible).
- **Bonus (annotation)** : comme aucun coupable n'est présent dans la promo (`INCONNU`), il n'y a pas d'empreinte à annoter pour la Team 34. La fonction `annoter_empreinte()` reste disponible dans `cryptobox/biometrie.py` et s'affiche automatiquement dans l'interface Web lorsqu'un score dépasse `0,60`.
- Le **tableau complet des 49 scores** est disponible dans [`enquete/README.md`](enquete/README.md).

---

## Points corrigés au fil des retours

- **Ligature `œ` / `æ` dans Vigenère** : transformées en `OE` / `AE` avant le retrait des accents pour éviter de décaler la clé sur le reste d'un message contenant « cœur » ou des mots similaires.
- **Seuil du casseur de Vigenère (`L` inconnue)** : relevé de `8 %` à **`18 %`** (et au moins **`80 %`** du meilleur score) afin d'éviter qu'un sous-multiple (`L = 4`) soit choisi à la place d'une vraie clé de `8` lettres.
- **Théorie dans la documentation** : ajout des explications complètes sur la clé publique / privée et la sécurité de RSA, ainsi que sur le sens unique et l'effet avalanche de SHA-256 (avec un vrai exemple mesuré).
- **Interface Web propre** : aucun chiffre inventé, aucun flag écrit en clair dans `web/index.html`, et ajout de la section **Biométrie** reliée au dossier `enquete/`.
- **Erreurs simples et compatibilité Windows** : message `Fichier introuvable : '...'` en cas de chemin absent, et lecture/écriture Unicode des images pour OpenCV (`np.fromfile` + `cv2.imdecode` / `cv2.imencode`).
- **Organisation en binôme** : tout le TP 4 est regroupé dans le dossier unique `enquete/` à partir de la base poussée sur GitHub (`enquete/enquete.py` et `enquete/README.md`).

---

## Structure du projet

```text
BIOMETRIE/
├── cryptobox/                  # Modules Python réutilisables
│   ├── __init__.py
│   ├── utils.py                # Retrait des accents, œ -> OE, æ -> AE
│   ├── cesar.py                # César et force brute (25 clés)
│   ├── substitution.py         # Substitution monoalphabétique
│   ├── transposition.py        # Transposition par colonnes
│   ├── vigenere.py             # Chiffrement et déchiffrement de Vigenère
│   ├── casseur.py              # Casseur automatique de Vigenère (L connu et inconnu)
│   ├── rsa_jouet.py            # RSA jouet codé à la main (sans pow) et factorisation
│   ├── sha256_utils.py         # SHA-256 (texte, fichier, comparaison, force brute 4 lettres)
│   └── biometrie.py            # Comparaison d'empreintes, annotation et enquête (OpenCV)
├── enquete/                    # TP 4 · L'interro a fuité (Team 34)
│   ├── enquete.py              # Script CLI (réutilise cryptobox/biometrie.py, sans doublon)
│   ├── README.md               # Rapport complet : 49 scores, seuil, piège faux doigt
│   ├── trace_team34.png        # Trace relevée sur la clé USB
│   └── suspects/               # 49 empreintes officielles du fichier de police
├── web/
│   └── index.html              # Interface Web interactive (sans flags en clair)
├── screenshots/                # Captures d'écran de l'application
├── web_server.py               # Serveur HTTP local (bibliothèque standard Python)
├── cryptobox.py                # Menu terminal et lanceur Web
├── solve_all.py                # Scripts de résolution de test
├── test_cryptobox.py           # Tests unitaires (20 tests)
└── README.md                   # Documentation complète et théorique
```
