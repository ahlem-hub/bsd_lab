# Challenge TP4 - L'interro a fuite (team 44)
# lancer depuis la racine du depot : python3 -m challenges.tp4_challenge
#
# etapes :
#   1) comparer la trace avec toutes les empreintes du dossier des suspects
#   2) si un score depasse 0.60 -> coupable : sa cle dechiffre le message (Vigenere)
#   3) sinon personne n'a ce doigt -> reponse INCONNU
#
# dossier des suspects : challenges/data/empreintes/  (fichiers team42_SEQUOIA.png ...)
# ajouter ici les empreintes obtenues sur Discord / le fichier de police de l'enseignant

import os
import re

from cryptobox import empreintes, vigenere

DATA = os.path.join(os.path.dirname(__file__), "data")
TRACE = os.path.join(DATA, "trace.png")
SUSPECTS = os.path.join(DATA, "empreintes")
SORTIE_ANNOTEE = os.path.join(DATA, "coupable_annote.png")

SEUIL = 0.60

# message vole (les retours a la ligne ne sont pas des lettres)
MESSAGE = """VW UAK XKKEL AK VFNA VJ IHLZWTAK. IFEN DT
YNAOP, AA T'R R ZWK SK VCO. HW RUWV OOL
QKMKONSKK."""


def extraire_code(phrase):
    # la phrase se termine par "LE CODE EST ..." -> on garde ce qui suit
    m = re.search(r"LE CODE EST\s+(.+?)\s*\.?\s*$", phrase.replace("\n", " "))
    if m:
        return m.group(1).strip(" .")
    return None


# la trace doit etre le fichier original (300 x 300), pas une capture d'ecran :
# le score ne corrige pas l'echelle, une trace reduite donne INCONNU meme pour le vrai coupable
if empreintes.charger_gris(TRACE).shape != (300, 300):
    raise SystemExit("trace.png n'est pas l'image originale 300 x 300 : la retelecharger")

# ---------- 1) comparaison des scores ----------
resultats = empreintes.comparer(TRACE, SUSPECTS)

print("tableau des scores (seuil = %.2f) :" % SEUIL)
print(f"  {'team':<10} {'cle':<10} {'score':>7}  {'angle':>5}")
for r in resultats:
    marque = "  <-- coupable" if r["score"] > SEUIL else ""
    print(f"  {r['team']:<10} {r['cle']:<10} {r['score']:7.4f}  {r['angle']:5d}{marque}")

# ---------- 2) coupable ou INCONNU ----------
print()
if resultats and resultats[0]["score"] > SEUIL:
    coupable = resultats[0]
    # piege du faux jumeau : le 2e score doit etre nettement plus bas
    if len(resultats) > 1:
        ecart = coupable["score"] - resultats[1]["score"]
        print(f"ecart avec le 2e meilleur score (faux jumeau ?) : {ecart:.4f}")

    print(f"coupable : {coupable['team']} - cle {coupable['cle']} (score {coupable['score']:.4f})")

    clair = vigenere.dechiffrer(MESSAGE, coupable["cle"])
    print("message dechiffre :")
    print(clair)

    code = extraire_code(clair)
    print()
    print("code :", code)
    print("reponse : BSD{" + str(code) + "}")

    # bonus : empreinte du coupable annotee
    trace = empreintes.charger_gris(TRACE)
    emp = empreintes.charger_gris(coupable["chemin"])
    empreintes.annoter(trace, emp, coupable["angle"], coupable["pos"], SORTIE_ANNOTEE)
    print("empreinte annotee :", SORTIE_ANNOTEE)
else:
    meilleur = resultats[0]["score"] if resultats else 0.0
    print(f"aucun score > {SEUIL} (meilleur = {meilleur:.4f}) : personne n'a ce doigt")
    print("(si des empreintes manquent, ajoute celles des autres teams / du fichier de police)")
    print("reponse : INCONNU")
