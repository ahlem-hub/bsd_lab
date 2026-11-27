# Chiffrement de Cesar
# convention du TP : C = (M + k) mod 26, lettres majuscules A-Z

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def decaler(lettre, k):
    # on passe la lettre en nombre (A=0 ... Z=25), on decale, on revient en lettre
    n = ord(lettre) - ord('A')
    n = (n + k) % 26
    return chr(n + ord('A'))


def chiffrer(message, k):
    resultat = ""
    for c in message:
        if c in ALPHABET:
            resultat += decaler(c, k)
        else:
            # normalement il n'y a que des lettres mais on garde le reste au cas ou
            resultat += c
    return resultat


def dechiffrer(message, k):
    # dechiffrer = chiffrer avec -k
    return chiffrer(message, -k)


def force_brute(message):
    # on teste les 25 cles possibles (k=0 ne sert a rien)
    resultats = []
    for k in range(1, 26):
        resultats.append((k, dechiffrer(message, k)))
    return resultats
