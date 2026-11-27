# CryptoBox - menu principal
# lancer avec : python3 main.py

from cryptobox import cesar, substitution, transposition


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


def main():
    while True:
        print()
        print("===== CryptoBox =====")
        print("1. Cesar")
        print("2. Substitution")
        print("3. Transposition par colonnes")
        print("0. Quitter")
        choix = input("> ")
        if choix == "1":
            menu_cesar()
        elif choix == "2":
            menu_substitution()
        elif choix == "3":
            menu_transposition()
        elif choix == "0":
            break
        else:
            print("choix invalide")


if __name__ == "__main__":
    main()
