# Challenge TP1 - message a trois couches (binome 44)
# lancer depuis la racine du depot : python3 -m challenges.tp1_challenge
#
# ordre de chiffrement : 1) Cesar (k inconnu)  2) Transposition CIDRE  3) Substitution
# donc pour dechiffrer : substitution -> transposition -> cesar (force brute)

from cryptobox import cesar, substitution, transposition

MESSAGE = "ZTQEPPLIYP"
CLE_SUBST = "DEASILKBGFMOZWVQYHURNXJPCT"
MOT_CLE = "CIDRE"

etape1 = substitution.dechiffrer(MESSAGE, CLE_SUBST)
print("apres substitution :", etape1)

etape2 = transposition.dechiffrer(etape1, MOT_CLE)
print("apres transposition :", etape2)

print("force brute cesar :")
for k, texte in cesar.force_brute(etape2):
    print(f"  k = {k:2d} : {texte}")

# en regardant la liste, le seul texte lisible est pour k = 23 : PISTACHEAA
# (les AA a la fin = les X de remplissage de la transposition passes dans cesar)
k = 23
clair = cesar.dechiffrer(etape2, k)
print()
print("k =", k, "->", clair)
print("flag : BSD{" + clair[:8] + "}")
