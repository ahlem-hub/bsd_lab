# Chiffrement de Vigenere
# convention du TP :
#   - tout en majuscules, accents retires
#   - espaces, chiffres et ponctuation sont recopies tels quels
#   - la cle n'avance que sur les lettres (pas sur les espaces, virgules, etc.)

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def chiffrer(message, cle):
    cle = cle.upper()
    resultat = ""
    j = 0  # position dans la cle (n'avance que sur les lettres)
    for c in message:
        if c.upper() in ALPHABET:
            # decalage = rang de la lettre de cle (A=0, B=1, ...)
            k = ord(cle[j % len(cle)]) - ord('A')
            lettre = c.upper()
            n = (ord(lettre) - ord('A') + k) % 26
            resultat += chr(n + ord('A'))
            j += 1
        else:
            # on recopie tel quel et on ne consomme pas de lettre de cle
            resultat += c
    return resultat


def dechiffrer(message, cle):
    cle = cle.upper()
    resultat = ""
    j = 0  # position dans la cle
    for c in message:
        if c.upper() in ALPHABET:
            k = ord(cle[j % len(cle)]) - ord('A')
            lettre = c.upper()
            n = (ord(lettre) - ord('A') - k) % 26
            resultat += chr(n + ord('A'))
            j += 1
        else:
            resultat += c
    return resultat
