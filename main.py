# CryptoBox - menu principal
# lancer avec : python3 main.py

from cryptobox import cesar, substitution, transposition, vigenere, casseur_vigenere


def nettoyer(texte):
    # TP1 : on ne garde que les lettres en majuscules (pas d'espaces, pas d'accents)
    texte = texte.upper()
    resultat = ""
    for c in texte:
        if "A" <= c <= "Z":
            resultat += c
    return resultat


def demander_texte():
    return nettoyer(input("Message : "))


def menu_cesar():
    print("1. Chiffrer")
    print("2. Dechiffrer")
    print("3. Force brute (25 cles)")
    choix = input("> ")
    msg = demander_texte()
    if choix == "1":
        k = int(input("Cle k : "))
        print("Resultat :", cesar.chiffrer(msg, k))
    elif choix == "2":
        k = int(input("Cle k : "))
        print("Resultat :", cesar.dechiffrer(msg, k))
    elif choix == "3":
        for k, texte in cesar.force_brute(msg):
            print(f"k = {k:2d} : {texte}")
    else:
        print("choix invalide")


def menu_substitution():
    print("1. Chiffrer")
    print("2. Dechiffrer")
    choix = input("> ")
    msg = demander_texte()
    cle = input("Cle (26 lettres) : ").strip().upper()
    try:
        if choix == "1":
            print("Resultat :", substitution.chiffrer(msg, cle))
        elif choix == "2":
            print("Resultat :", substitution.dechiffrer(msg, cle))
        else:
            print("choix invalide")
    except ValueError as e:
        print("Erreur :", e)


def menu_transposition():
    print("1. Chiffrer")
    print("2. Dechiffrer")
    choix = input("> ")
    msg = demander_texte()
    mot_cle = nettoyer(input("Mot-cle : "))
    try:
        if choix == "1":
            print("Resultat :", transposition.chiffrer(msg, mot_cle))
        elif choix == "2":
            print("Resultat :", transposition.dechiffrer(msg, mot_cle))
        else:
            print("choix invalide")
    except ValueError as e:
        print("Erreur :", e)


def menu_vigenere():
    print("1. Chiffrer")
    print("2. Dechiffrer")
    print("3. Casser (longueur connue)")
    print("4. Casser (longueur inconnue, L = 2 a 10)")
    choix = input("> ")
    if choix in ("1", "2"):
        msg = input("Message : ")
        cle = input("Cle : ").strip().upper()
        if choix == "1":
            print("Resultat :", vigenere.chiffrer(msg.upper(), cle))
        else:
            print("Resultat :", vigenere.dechiffrer(msg.upper(), cle))
    elif choix == "3":
        msg = input("Message chiffre : ")
        L = int(input("Longueur de la cle : "))
        cle = casseur_vigenere.casser(msg, L)
        print("Cle trouvee :", cle)
        print("Debut du texte dechiffre :")
        print(vigenere.dechiffrer(msg, cle)[:300])
    elif choix == "4":
        msg = input("Message chiffre : ")
        L, cle, clair = casseur_vigenere.casser_longueur_inconnue(msg)
        print("Longueur :", L, "- Cle :", cle)
        print("Debut du texte dechiffre :")
        print(clair[:300])
    else:
        print("choix invalide")


def main():
    while True:
        print()
        print("===== CryptoBox =====")
        print("1. Cesar")
        print("2. Substitution")
        print("3. Transposition par colonnes")
        print("4. Vigenere")
        print("0. Quitter")
        choix = input("> ")
        if choix == "1":
            menu_cesar()
        elif choix == "2":
            menu_substitution()
        elif choix == "3":
            menu_transposition()
        elif choix == "4":
            menu_vigenere()
        elif choix == "0":
            break
        else:
            print("choix invalide")


if __name__ == "__main__":
    main()
