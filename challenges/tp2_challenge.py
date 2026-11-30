# Challenge TP2 - Vigenere (binome 44)
# lancer depuis la racine du depot : python3 -m challenges.tp2_challenge
#
# 3 questions independantes :
#   1) flag Vigenere : dechiffrer un court message avec la cle donnee (partie A)
#   2) flag casseur  : retrouver la cle (L = 9) d'un long texte (partie B)
#   3) bonus         : meme chose sans connaitre L (on teste L = 2 a 10)

import os

from cryptobox import vigenere, casseur_vigenere

# les deux longs textes chiffres sont colles dans challenges/data/
DATA = os.path.join(os.path.dirname(__file__), "data")


def lire(nom):
    with open(os.path.join(DATA, nom), encoding="utf-8") as f:
        return f.read()


# ---------- 1) flag Vigenere ----------
MESSAGE = "MVIUCYSC"
CLE = "ZXQCQWZZ"

clair = vigenere.dechiffrer(MESSAGE, CLE)
print("flag Vigenere :", clair)
print("reponse       : BSD{" + clair + "}")

# ---------- 2) flag casseur ----------
L = 9

try:
    texte = lire("casseur.txt")

    cle = casseur_vigenere.casser(texte, L)
    print()
    print("cle trouvee (L = 9) :", cle)

    # verification : le texte doit etre lisible
    print("debut du texte dechiffre :")
    print(vigenere.dechiffrer(texte, cle)[:200])
    print("reponse : BSD{" + cle + "}")
except FileNotFoundError:
    print()
    print("colle le texte chiffre dans challenges/data/casseur.txt")

# ---------- 3) bonus : longueur inconnue ----------
try:
    texte_bonus = lire("bonus.txt")

    L_trouve, cle_bonus, clair_bonus = casseur_vigenere.casser_longueur_inconnue(texte_bonus)
    print()
    print("bonus : longueur =", L_trouve, "- cle =", cle_bonus)
    print("debut du texte dechiffre :")
    print(clair_bonus[:200])
    print("reponse : BSD{" + cle_bonus + "}")
except FileNotFoundError:
    print()
    print("colle le texte chiffre dans challenges/data/bonus.txt")