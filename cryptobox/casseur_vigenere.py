# Casseur de Vigenere
#
# on recoit un texte chiffre (en francais, assez long) et la longueur L de la cle
# on retrouve la cle tout seul :
#   1) garder seulement les lettres
#   2) decouper en L colonnes
#   3) dans chaque colonne, la lettre la plus frequente est un E chiffre
#   4) decalage = cette lettre - E  =>  lettre de cle

from cryptobox import vigenere

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def garder_lettres(texte):
    # ne garde que les lettres en majuscules
    resultat = ""
    for c in texte:
        if c.upper() in ALPHABET:
            resultat += c.upper()
    return resultat


def decouper_colonnes(lettres, L):
    # lettres 1, 1+L, 1+2L... dans la colonne 1 ; lettres 2, 2+L... dans la colonne 2, etc.
    colonnes = []
    for col in range(L):
        colonne = ""
        for i in range(col, len(lettres), L):
            colonne += lettres[i]
        colonnes.append(colonne)
    return colonnes


def lettre_plus_frequente(colonne):
    # compte chaque lettre et renvoie la plus frequente
    compteur = {}
    for c in colonne:
        if c in compteur:
            compteur[c] += 1
        else:
            compteur[c] = 1
    # on cherche le max
    meilleure = ""
    meilleur_score = 0
    for lettre, score in compteur.items():
        if score > meilleur_score:
            meilleur_score = score
            meilleure = lettre
    return meilleure


def casser(texte, L):
    # etape 1 : garder seulement les lettres
    lettres = garder_lettres(texte)

    # etape 2 : decouper en L colonnes
    colonnes = decouper_colonnes(lettres, L)

    # etape 3 & 4 : pour chaque colonne, trouver la lettre de cle
    cle = ""
    for colonne in colonnes:
        plus_freq = lettre_plus_frequente(colonne)
        # c'est un E chiffre => decalage = plus_freq - E
        decalage = (ord(plus_freq) - ord('E')) % 26
        lettre_cle = chr(decalage + ord('A'))
        cle += lettre_cle
    return cle


def indice_coincidence(texte):
    # IC = somme( ni * (ni-1) ) / ( N * (N-1) )
    # pour du francais, IC ~ 0.074 ; pour du texte aleatoire, IC ~ 0.038
    lettres = garder_lettres(texte)
    N = len(lettres)
    if N <= 1:
        return 0.0
    compteur = {}
    for c in lettres:
        if c in compteur:
            compteur[c] += 1
        else:
            compteur[c] = 1
    somme = 0
    for n in compteur.values():
        somme += n * (n - 1)
    return somme / (N * (N - 1))


def ic_moyen(texte, L):
    # on decoupe en L colonnes et on fait la moyenne des IC
    lettres = garder_lettres(texte)
    colonnes = decouper_colonnes(lettres, L)
    total = 0.0
    for col in colonnes:
        total += indice_coincidence(col)
    return total / L


def casser_longueur_inconnue(texte, L_min=2, L_max=10):
    # on teste chaque longueur de cle de L_min a L_max
    # la bonne longueur est celle dont l'IC moyen est le plus proche du francais (~0.074)
    # on prend la plus petite longueur qui donne un texte lisible (IC > 0.06)

    IC_FRANCAIS = 0.074
    meilleur_L = 2
    meilleur_ic = 0.0

    print("recherche de la longueur de cle :")
    for L in range(L_min, L_max + 1):
        ic = ic_moyen(texte, L)
        print(f"  L = {L:2d} : IC moyen = {ic:.4f}")
        if ic > meilleur_ic:
            meilleur_ic = ic
            meilleur_L = L

    print(f"meilleure longueur : L = {meilleur_L} (IC = {meilleur_ic:.4f})")

    cle = casser(texte, meilleur_L)
    clair = vigenere.dechiffrer(texte, cle)
    return meilleur_L, cle, clair
