# Transposition par colonnes avec un mot-cle
#
# chiffrement :
#   - on ecrit le message en lignes sous le mot-cle (largeur = longueur du mot-cle)
#   - la derniere ligne est completee avec des X
#   - on numerote les colonnes dans l'ordre alphabetique des lettres du mot-cle
#   - on lit chaque colonne de haut en bas dans cet ordre


def ordre_colonnes(mot_cle):
    # renvoie la liste des indices de colonnes dans l'ordre de lecture
    # ex : PORTE -> E(4) O(1) P(0) R(2) T(3) -> [4, 1, 0, 2, 3]
    # si une lettre apparait 2 fois on prend celle de gauche en premier
    indices = list(range(len(mot_cle)))
    indices.sort(key=lambda i: (mot_cle[i], i))
    return indices


def chiffrer(message, mot_cle):
    mot_cle = mot_cle.upper()
    nb_col = len(mot_cle)
    if nb_col == 0:
        raise ValueError("le mot-cle ne doit pas etre vide")

    # completer avec des X
    while len(message) % nb_col != 0:
        message += "X"

    # decoupage en lignes
    lignes = []
    for i in range(0, len(message), nb_col):
        lignes.append(message[i:i + nb_col])

    resultat = ""
    for col in ordre_colonnes(mot_cle):
        for ligne in lignes:
            resultat += ligne[col]
    return resultat


def dechiffrer(message, mot_cle):
    mot_cle = mot_cle.upper()
    nb_col = len(mot_cle)
    if nb_col == 0:
        raise ValueError("le mot-cle ne doit pas etre vide")
    nb_lignes = len(message) // nb_col
    if len(message) % nb_col != 0:
        raise ValueError("la longueur du message doit etre un multiple de la longueur du mot-cle")

    # on remplit la grille colonne par colonne, dans l'ordre du mot-cle
    grille = [[""] * nb_col for _ in range(nb_lignes)]
    pos = 0
    for col in ordre_colonnes(mot_cle):
        for ligne in range(nb_lignes):
            grille[ligne][col] = message[pos]
            pos += 1

    # puis on relit ligne par ligne
    resultat = ""
    for ligne in grille:
        resultat += "".join(ligne)
    # remarque : les X de remplissage restent a la fin (on ne sait pas s'ils
    # faisaient partie du message ou pas)
    return resultat
