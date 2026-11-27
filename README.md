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
