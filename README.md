# BSD lab - CryptoBox

M2 Bioinformatique — Bio et Sécurisation des Données.

Rendus de groupe (binôme 44 : Ahlem Boudaoud).

CryptoBox est notre outil de chiffrement, codé en Python sans bibliothèque de
cryptographie. Il est complété à chaque séance.

## Lancer l'outil

Il faut juste Python 3 (rien à installer).

```bash
python3 main.py
```

Un menu s'affiche dans le terminal, on choisit l'algo puis l'opération.

Lancer les tests (exemples du sujet) :

```bash
python3 -m tests.test_tp1
python3 -m tests.test_tp2
```

Lancer les challenges :

```bash
python3 -m challenges.tp1_challenge
python3 -m challenges.tp2_challenge
```

## TP1 - brique 1

| Fichier | Contenu |
|---|---|
| `cryptobox/cesar.py` | César : chiffrer, déchiffrer, force brute sur les 25 clés |
| `cryptobox/substitution.py` | Substitution avec une clé de 26 lettres |
| `cryptobox/transposition.py` | Transposition par colonnes avec un mot-clé |
| `challenges/tp1_challenge.py` | Résolution du message à trois couches |

### César
Chaque lettre est transformée en nombre (A=0 … Z=25), on fait `(M + k) mod 26`
puis on revient en lettre. Pour déchiffrer on fait la même chose avec `-k`.
La force brute essaie k = 1 à 25 et affiche tout, on repère à l'œil le texte lisible.

### Substitution
La clé est un alphabet : A → 1re lettre de la clé, B → 2e, etc.
Pour déchiffrer on cherche la position de la lettre chiffrée dans la clé, et on
prend la lettre de l'alphabet à cette position. On vérifie que la clé contient
bien les 26 lettres une seule fois.

### Transposition par colonnes
On écrit le message en lignes sous le mot-clé (on complète avec des X), puis on
lit les colonnes dans l'ordre alphabétique des lettres du mot-clé
(`ordre_colonnes`). Pour déchiffrer on fait l'inverse : on remplit la grille
colonne par colonne dans cet ordre, puis on relit ligne par ligne.

### Challenge TP1

```bash
python3 -m challenges.tp1_challenge
```

On retire la substitution, puis la transposition `CIDRE`, puis on lance la force
brute César : seul k = 23 donne un mot lisible, `PISTACHEAA`.

**Flag : `BSD{PISTACHE}`**

## TP2 - Vigenère

| Fichier | Contenu |
|---|---|
| `cryptobox/vigenere.py` | Vigenère : chiffrer et déchiffrer (partie A) |
| `cryptobox/casseur_vigenere.py` | Casseur automatique de Vigenère (partie B) |
| `challenges/tp2_challenge.py` | Résolution des 3 challenges (flag, casseur, bonus) |
| `challenges/data/casseur.txt` | Texte chiffré du challenge 2 (L = 9) |
| `challenges/data/bonus.txt` | Texte chiffré du bonus (L inconnue) |
| `tests/test_tp2.py` | Tests unitaires avec les exemples du sujet |

### Partie A — Chiffrement de Vigenère

Le chiffrement de Vigenère utilise un mot-clé au lieu d'un seul décalage.

**Conventions :**
- Tout en majuscules, accents retirés
- Espaces, chiffres et ponctuation sont recopiés tels quels
- La clé n'avance que sur les lettres : sur un espace ou une virgule, on ne consomme pas de lettre de clé

**Algorithme :**
1. On parcourt le message caractère par caractère
2. Si c'est une lettre : on la chiffre avec `(lettre + clé[j]) mod 26`, où `j` est la position dans la clé, puis `j` avance de 1
3. Si ce n'est pas une lettre : on la recopie telle quelle, `j` n'avance pas
4. Pour déchiffrer : même chose avec `(lettre - clé[j]) mod 26`

**Exemples du sujet :**
- Clé `CLE` : `ATTAQUE A L'AUBE` → `CEXCBYG L P'CFFG` ✓
- Clé `TP` : `LA CLE, 14H` → `EP VAX, 14W` ✓

### Partie B — Casseur de Vigenère

Le casseur reçoit un texte chiffré en français et la longueur L de la clé. Il retrouve la clé tout seul.

**Algorithme :**
1. **Garder les lettres** : on retire espaces, ponctuation, retours à la ligne — il ne reste que des lettres majuscules
2. **Découper en L colonnes** : les lettres en position 1, 1+L, 1+2L… vont dans la colonne 1 ; en position 2, 2+L… dans la colonne 2, etc.
3. **Lettre la plus fréquente** : dans chaque colonne, on compte les lettres. La plus fréquente est un E chiffré (car E est la lettre la plus courante en français)
4. **Trouver le décalage** : `décalage = (lettre_fréquente - E) mod 26`. La lettre de clé est la lettre de rang `décalage` (A=0, B=1…)
5. **Assembler la clé** : on concatène les L lettres trouvées

**Pour le bonus (longueur inconnue) :**

On utilise l'**indice de coïncidence (IC)** pour deviner la longueur :
- On teste L = 2 à 10
- Pour chaque L, on découpe le texte en L colonnes et on calcule l'IC moyen
- L'IC du français est ≈ 0.074, celui d'un texte aléatoire est ≈ 0.038
- La longueur L qui donne l'IC le plus proche de 0.074 est la bonne

### Challenge TP2

```bash
python3 -m challenges.tp2_challenge
```

**Étape 1 — Flag Vigenère :** on déchiffre `MVIUCYSC` avec la clé `ZXQCQWZZ`.

**Flag : `BSD{NYSSMCTD}`**

**Étape 2 — Flag casseur :** le casseur retrouve la clé du texte chiffré (L = 9).

**Flag : `BSD{YPAVABHFK}`**

**Bonus — Longueur inconnue :** l'IC moyen identifie L = 8 comme meilleure longueur, puis le casseur trouve la clé.

**Flag : `BSD{TGMHOJWA}`**

### Captures d'écran

Sortie du challenge TP2 :

```
flag Vigenere : NYSSMCTD
reponse       : BSD{NYSSMCTD}

cle trouvee (L = 9) : YPAVABHFK
debut du texte dechiffre :
AU SEIZIEME SIECLE, UN DIPLOMATE FRANCAIS A DECRIT UNE METHODE
QUI A RESISTE AUX CURIEUX PENDANT PRES DE TROIS CENTS ANS. SON
IDEE ETAIT DE CHANGER LE DECALAGE A CHAQUE LETTRE, EN SUIVANT UN
MOT SECRE
reponse : BSD{YPAVABHFK}

recherche de la longueur de cle :
  L =  2 : IC moyen = 0.0459
  L =  3 : IC moyen = 0.0419
  L =  4 : IC moyen = 0.0570
  L =  5 : IC moyen = 0.0418
  L =  6 : IC moyen = 0.0456
  L =  7 : IC moyen = 0.0421
  L =  8 : IC moyen = 0.0819
  L =  9 : IC moyen = 0.0420
  L = 10 : IC moyen = 0.0456
meilleure longueur : L = 8 (IC = 0.0819)

bonus : longueur = 8 - cle = TGMHOJWA
debut du texte dechiffre :
APPRENDRE A PROGRAMMER RESSEMBLE BEAUCOUP A L'APPRENTISSAGE
D'UNE LANGUE ETRANGERE. AU DEBUT, CHAQUE PHRASE DEMANDE UN
EFFORT ET LES ERREURS SONT NOMBREUSES. LE PROGRAMME REFUSE DE
FONCTIONNER POUR UN
reponse : BSD{TGMHOJWA}
```
