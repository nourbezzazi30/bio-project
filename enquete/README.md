# TP Enquête – L'interro a fuité (Team 34)

Analyse biométrique réalisée en binôme (**Bezzazi & Makhloufi**) pour retrouver à quelle équipe appartient la trace relevée sur la clé USB (`trace_team34.png`) parmi les **49 empreintes officielles** du fichier de police (`suspects/`, équipes `1` à `52` hors `6`, `12` et `16` absentes du fichier).

---

## Comment lancer le script

```bash
# Utilise automatiquement enquete/trace_team34.png et enquete/suspects/
python enquete/enquete.py

# Ou avec n'importe quelle autre trace / dossier :
python enquete/enquete.py trace.png dossier_empreintes/ --seuil 0.60 --message "MESSAGE CHIFFRE"
```

Le script affiche le classement complet trié par score décroissant. Si le meilleur score dépasse **`0,60`**, il extrait la clé associée au fichier et déchiffre le message Vigenère avec notre module `cryptobox/vigenere.py`. Sinon, il renvoie **`INCONNU`**.

---

## Méthode de comparaison et seuil utilisé

1. **Niveaux de gris et réduction** : les deux images sont lues en niveaux de gris (via `np.fromfile` + `cv2.imdecode` pour éviter le bug d'OpenCV sur les chemins avec accents ou `·` sous Windows) puis réduites à 50 % (`fx=0.5, fy=0.5`).
2. **Test des rotations** : comme la trace relevée peut être inclinée, on la tourne de **`-60°` à `+60°`** par pas de **`3°`**.
3. **Découpe du centre** : on ne garde que la zone centrale (`r[h//4 : 3*h//4, w//4 : 3*w//4]`) pour ne pas prendre en compte le fond gris de la clé USB qui fausserait la comparaison.
4. **Corrélation normalisée** : on compare ce centre à toute la surface de l'empreinte suspecte avec `cv2.matchTemplate(e, centre, cv2.TM_CCOEFF_NORMED)`, qui renvoie un score entre `-1` (opposé) et `1` (identique). On conserve le meilleur score et l'angle correspondant.
5. **Seuil de décision utilisé : `0,60`**
   - `score > 0,60` → coupable identifié, déchiffrement Vigenère avec sa clé.
   - `score <= 0,60` → personne ne correspond (`INCONNU`).

---

## Tableau complet des 49 scores (seuil = `0,60`)

Résultats obtenus en exécutant `python enquete/enquete.py` sur les **49 empreintes officielles** (`enquete/suspects/`) :

| Rang | Fichier | Clé | Score | Angle | Verdict (seuil = `0,60`) |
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
| 11 | `Team37_CHENE.png` | `CHENE` | `0.3008` | `+18°` | Non (`<= 0,60`) |
| 12 | `Team22_PECHER.png` | `PECHER` | `0.2916` | `+30°` | Non (`<= 0,60`) |
| 13 | `Team23_CERISIER.png` | `CERISIER` | `0.2906` | `+42°` | Non (`<= 0,60`) |
| 14 | `Team31_MIMOSA.png` | `MIMOSA` | `0.2905` | `+45°` | Non (`<= 0,60`) |
| 15 | `Team15_MUSCADE.png` | `MUSCADE` | `0.2901` | `+51°` | Non (`<= 0,60`) |
| 16 | `Team44_EBENE.png` | `EBENE` | `0.2810` | `+6°` | Non (`<= 0,60`) |
| 17 | `Team13_GINGEMBRE.png` | `GINGEMBRE` | `0.2805` | `+54°` | Non (`<= 0,60`) |
| 18 | `Team50_CORIANDRE.png` | `CORIANDRE` | `0.2797` | `+57°` | Non (`<= 0,60`) |
| 19 | `Team11_FIGUIER.png` | `FIGUIER` | `0.2786` | `+33°` | Non (`<= 0,60`) |
| 20 | `Team01_CITRON.png` | `CITRON` | `0.2780` | `+48°` | Non (`<= 0,60`) |
| 21 | `Team09_CANNELLE.png` | `CANNELLE` | `0.2776` | `+60°` | Non (`<= 0,60`) |
| 22 | `Team47_HETRE.png` | `HETRE` | `0.2765` | `+18°` | Non (`<= 0,60`) |
| 23 | `Team30_JASMIN.png` | `JASMIN` | `0.2759` | `+36°` | Non (`<= 0,60`) |
| 24 | `Team46_FUSAIN.png` | `FUSAIN` | `0.2754` | `+54°` | Non (`<= 0,60`) |
| 25 | `Team41_CYPRES.png` | `CYPRES` | `0.2751` | `+42°` | Non (`<= 0,60`) |
| 26 | `Team20_POIVRIER.png` | `POIVRIER` | `0.2749` | `+42°` | Non (`<= 0,60`) |
| 27 | `Team27_COTON.png` | `COTON` | `0.2737` | `+51°` | Non (`<= 0,60`) |
| 28 | `Team03_TAMARIN.png` | `TAMARIN` | `0.2731` | `+57°` | Non (`<= 0,60`) |
| 29 | `Team10_LAVANDE.png` | `LAVANDE` | `0.2729` | `+57°` | Non (`<= 0,60`) |
| 30 | `Team48_TILLEUL.png` | `TILLEUL` | `0.2728` | `+48°` | Non (`<= 0,60`) |
| 31 | `Team25_FRAMBOISE.png` | `FRAMBOISE` | `0.2722` | `+57°` | Non (`<= 0,60`) |
| 32 | `Team02_SAFRAN.png` | `SAFRAN` | `0.2714` | `+51°` | Non (`<= 0,60`) |
| 33 | `Team17_ROMARIN.png` | `ROMARIN` | `0.2708` | `+33°` | Non (`<= 0,60`) |
| 34 | `Team45_MELEZE.png` | `MELEZE` | `0.2674` | `+18°` | Non (`<= 0,60`) |
| 35 | `Team36_SAPIN.png` | `SAPIN` | `0.2658` | `+48°` | Non (`<= 0,60`) |
| 36 | `Team49_PIMENT.png` | `PIMENT` | `0.2615` | `+45°` | Non (`<= 0,60`) |
| 37 | `Team04_OLIVIER.png` | `OLIVIER` | `0.2598` | `-54°` | Non (`<= 0,60`) |
| 38 | `Team28_BAMBOU.png` | `BAMBOU` | `0.2590` | `+57°` | Non (`<= 0,60`) |
| 39 | `Team14_VANILLE.png` | `VANILLE` | `0.2590` | `-18°` | Non (`<= 0,60`) |
| 40 | `Team21_AMANDE.png` | `AMANDE` | `0.2586` | `+51°` | Non (`<= 0,60`) |
| 41 | `Team26_MYRTILLE.png` | `MYRTILLE` | `0.2563` | `-51°` | Non (`<= 0,60`) |
| 42 | `Team29_LILAS.png` | `LILAS` | `0.2547` | `+48°` | Non (`<= 0,60`) |
| 43 | `Team24_NOYER.png` | `NOYER` | `0.2490` | `+48°` | Non (`<= 0,60`) |
| 44 | `Team33_TULIPE.png` | `TULIPE` | `0.2469` | `+60°` | Non (`<= 0,60`) |
| 45 | `Team19_ORANGER.png` | `ORANGER` | `0.2468` | `+60°` | Non (`<= 0,60`) |
| 46 | `Team34_GLYCINE.png` | `GLYCINE` | `0.2403` | `+36°` | Non (`<= 0,60`) |
| 47 | `Team32_PIVOINE.png` | `PIVOINE` | `0.2384` | `+60°` | Non (`<= 0,60`) |
| 48 | `Team07_NOISETTE.png` | `NOISETTE` | `0.2234` | `+48°` | Non (`<= 0,60`) |
| 49 | `Team40_PEUPLIER.png` | `PEUPLIER` | `0.2171` | `-42°` | Non (`<= 0,60`) |

---

## Piège rencontré : le **faux doigt**

L'énoncé décrit deux pièges possibles :
- le **faux jumeau** : une empreinte proche qui a un score moyen, pendant qu'une autre (le vrai coupable) dépasse `0,60` ;
- le **faux doigt** : la trace n'appartient à **aucune** personne de la promotion, donc aucun score ne dépasse `0,60`.

Ici, nous sommes dans le cas du **faux doigt** :
- Le meilleur score est **`0.4075`** (`Team35_ORCHIDEE.png`, à `+57°`), ce qui est très loin du seuil de **`0,60`**. (En plus, `ORCHIDEE` fait partie de notre propre carnet de départ, or le sujet indique que le coupable n'est jamais dedans.)
- À l'œil nu, `ORCHIDEE` ressemble un peu à la trace car le motif général des stries paraît proche, mais la corrélation confirme que ce n'est pas le même doigt.

### Vérifications complémentaires effectuées
Pour être sûrs de ne pas rater un coupable à cause d'une rotation plus grande, d'un pas trop large ou d'un zoom différent, nous avons aussi testé :
- **Rotation complète sur 360°** (`-180°` à `+180°`, pas de `3°`) : score maximal **`0.4075`** (`ORCHIDEE`).
- **Pas fin de 1°** (`-60°` à `+60°`) : score maximal **`0.4080`** (`ORCHIDEE`).
- **Symétrie miroir** (trace retournée horizontalement, `-180°` à `+180°`) : score maximal **`0.3677`** (`SEQUOIA`).
- **Multi-échelles** (facteurs `0.75` à `1.25`, `-60°` à `+60°`, pas de `6°`) : score maximal **`0.3930`** (`PLATANE`).
- **Test des 49 clés en Vigenère** sur le message de l'énoncé : aucune ne fait apparaître la phrase attendue (`LE CODE EST ...`).

*(Note sur les images : avant d'utiliser le fichier officiel de police, nous avions remarqué des doublons et des noms inversés dans certains fichiers récupérés sur Discord. Tout le tableau ci-dessus a donc été calculé uniquement à partir des 49 empreintes officielles.)*

---

## Remarque sur l'annotation (bonus)

Comme la trace n'appartient à aucune des 49 empreintes (`INCONNU`), il n'existe **pas d'empreinte coupable à annoter** pour la Team 34. La fonction d'annotation (`annoter_empreinte`) est tout de même implémentée dans [`cryptobox/biometrie.py`](../cryptobox/biometrie.py) et intégrée à l'interface Web (`web/index.html`) afin d'encadrer automatiquement la zone reconnue dès qu'un score dépasse `0,60`.

---

## Conclusion

Aucun score ne dépasse le seuil de **`0,60`** sur les 49 empreintes officielles.

**Réponse : `INCONNU`**

*(Aucun déchiffrement Vigenère n'est possible avec les clés de la promotion.)*

## Fichiers du dossier
- `enquete.py` : script de comparaison d'empreintes (OpenCV) et déchiffrement Vigenère si coupable trouvé
- `trace_team34.png` : trace relevée sur la clé USB
- `suspects/` : les 49 empreintes officielles du fichier de police
- `README.md` : ce rapport complet
