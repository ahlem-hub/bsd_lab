# Substitution mono-alphabetique
# la cle est un alphabet de 26 lettres : A -> 1ere lettre de la cle, B -> 2eme, etc.

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def cle_valide(cle):
    # 26 lettres, toutes differentes
    cle = cle.upper()
    if len(cle) != 26:
        return False
    for lettre in ALPHABET:
        if lettre not in cle:
            return False
    return True


def chiffrer(message, cle):
    cle = cle.upper()
    if not cle_valide(cle):
        raise ValueError("la cle doit contenir les 26 lettres une seule fois")
    resultat = ""
    for c in message:
        if c in ALPHABET:
            position = ALPHABET.index(c)
            resultat += cle[position]
        else:
            resultat += c
    return resultat


def dechiffrer(message, cle):
    cle = cle.upper()
    if not cle_valide(cle):
        raise ValueError("la cle doit contenir les 26 lettres une seule fois")
    resultat = ""
    for c in message:
        if c in cle:
            # on cherche ou est la lettre dans la cle -> ca donne la lettre claire
            position = cle.index(c)
            resultat += ALPHABET[position]
        else:
            resultat += c
    return resultat
