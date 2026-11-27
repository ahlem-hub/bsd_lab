# tests avec les exemples donnes dans le sujet du TP1
# lancer avec : python3 -m tests.test_tp1

from cryptobox import cesar, substitution, transposition


def test_cesar():
    assert cesar.chiffrer("BONJOUR", 3) == "ERQMRXU"
    assert cesar.dechiffrer("ERQMRXU", 3) == "BONJOUR"
    # la bonne cle doit etre dans la force brute
    assert (3, "BONJOUR") in cesar.force_brute("ERQMRXU")


def test_substitution():
    cle = "QWERTYUIOPASDFGHJKLZXCVBNM"
    assert substitution.chiffrer("ATTAQUE", cle) == "QZZQJXT"
    assert substitution.dechiffrer("QZZQJXT", cle) == "ATTAQUE"


def test_transposition():
    assert transposition.chiffrer("RENDEZVOUSAMIDI", "PORTE") == "ESIEVMRZANOIDUD"
    assert transposition.dechiffrer("ESIEVMRZANOIDUD", "PORTE") == "RENDEZVOUSAMIDI"
    # avec remplissage
    c = transposition.chiffrer("BONJOUR", "CLE")
    assert transposition.dechiffrer(c, "CLE").startswith("BONJOUR")


if __name__ == "__main__":
    test_cesar()
    test_substitution()
    test_transposition()
    print("TP1 : tous les tests passent")
