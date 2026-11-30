# tests avec les exemples donnes dans le sujet du TP2
# lancer avec : python3 -m tests.test_tp2

from cryptobox import vigenere, casseur_vigenere


def test_vigenere_chiffrer():
    # exemple 1 du sujet : cle CLE, ATTAQUE A L'AUBE -> CEXCBYG L P'CFFG
    assert vigenere.chiffrer("ATTAQUE A L'AUBE", "CLE") == "CEXCBYG L P'CFFG"
    # exemple 2 du sujet : cle TP, LA CLE, 14H -> EP VAX, 14W
    assert vigenere.chiffrer("LA CLE, 14H", "TP") == "EP VAX, 14W"


def test_vigenere_dechiffrer():
    # on dechiffre ce qu'on vient de chiffrer
    assert vigenere.dechiffrer("CEXCBYG L P'CFFG", "CLE") == "ATTAQUE A L'AUBE"
    assert vigenere.dechiffrer("EP VAX, 14W", "TP") == "LA CLE, 14H"


def test_vigenere_roundtrip():
    # chiffrer puis dechiffrer doit redonner le texte original
    msg = "BONJOUR LE MONDE, IL FAIT 25 DEGRES !"
    cle = "SECRET"
    assert vigenere.dechiffrer(vigenere.chiffrer(msg, cle), cle) == msg


def test_casseur_garder_lettres():
    assert casseur_vigenere.garder_lettres("AB, CD! 12 EF") == "ABCDEF"


def test_casseur_decouper_colonnes():
    cols = casseur_vigenere.decouper_colonnes("ABCDEFGHI", 3)
    assert cols == ["ADG", "BEH", "CFI"]


def test_casseur_lettre_plus_frequente():
    assert casseur_vigenere.lettre_plus_frequente("AABBBCC") == "B"


if __name__ == "__main__":
    test_vigenere_chiffrer()
    test_vigenere_dechiffrer()
    test_vigenere_roundtrip()
    test_casseur_garder_lettres()
    test_casseur_decouper_colonnes()
    test_casseur_lettre_plus_frequente()
    print("TP2 : tous les tests passent")
