import unittest
from cryptobox import (
    chiffrer_cesar,
    dechiffrer_cesar,
    brute_force_cesar,
    chiffrer_substitution,
    dechiffrer_substitution,
    chiffrer_transposition,
    dechiffrer_transposition,
    chiffrer_vigenere,
    dechiffrer_vigenere,
    casser_vigenere_longueur_connue,
    casser_vigenere_longueur_inconnue,
)
from solve_all import TEXTE_CASSEUR_TP2, TEXTE_BONUS_TP2

class TestCryptoBox(unittest.TestCase):
    
    # -----------------------------
    # TESTS TP 1 : EXEMPLES DU SUJET
    # -----------------------------
    def test_cesar_exemple_sujet(self):
        # César, k = 3 : BONJOUR donne ERQMRXU
        enc = chiffrer_cesar("BONJOUR", 3)
        self.assertEqual(enc, "ERQMRXU")
        dec = dechiffrer_cesar("ERQMRXU", 3)
        self.assertEqual(dec, "BONJOUR")
        
        # Test force brute
        bf = brute_force_cesar("ERQMRXU")
        self.assertEqual(bf[3], "BONJOUR")
        self.assertEqual(len(bf), 25)

    def test_substitution_exemple_sujet(self):
        # Substitution, clé QWERTYUIOPASDFGHJKLZXCVBNM : ATTAQUE donne QZZQJXT
        cle = "QWERTYUIOPASDFGHJKLZXCVBNM"
        enc = chiffrer_substitution("ATTAQUE", cle)
        self.assertEqual(enc, "QZZQJXT")
        dec = dechiffrer_substitution("QZZQJXT", cle)
        self.assertEqual(dec, "ATTAQUE")

    def test_transposition_exemple_sujet(self):
        # Transposition, mot-clé PORTE : RENDEZVOUSAMIDI donne ESIEVMRZANOIDUD
        cle = "PORTE"
        enc = chiffrer_transposition("RENDEZVOUSAMIDI", cle)
        self.assertEqual(enc, "ESIEVMRZANOIDUD")
        dec = dechiffrer_transposition("ESIEVMRZANOIDUD", cle)
        self.assertEqual(dec, "RENDEZVOUSAMIDI")

    # -----------------------------
    # TESTS TP 1 : RESOLUTION BINOME 34
    # -----------------------------
    def test_tp1_challenge_binome_34(self):
        # Message intercepté : ZXCXCYREIF
        # Couche 1 : César k
        # Couche 2 : Substitution QVPOARBTNLCZJFWKIMUHXDGYES
        # Couche 3 : Transposition PLUIE
        # Déchiffrement : Couche 3 -> Couche 2 -> Couche 1
        msg = "ZXCXCYREIF"
        after_c3 = dechiffrer_transposition(msg, "PLUIE")
        self.assertEqual(after_c3, "RCICZEYFXX")
        
        after_c2 = dechiffrer_substitution(after_c3, "QVPOARBTNLCZJFWKIMUHXDGYES")
        self.assertEqual(after_c2, "FKQKLYXNUU")
        
        candidats_c1 = brute_force_cesar(after_c2)
        # Pour k = 10, on retrouve VAGABONDKK
        self.assertEqual(candidats_c1[10], "VAGABONDKK")
        flag = candidats_c1[10][:8]
        self.assertEqual(flag, "VAGABOND")

    # -----------------------------
    # TESTS TP 2 : EXEMPLES DU SUJET
    # -----------------------------
    def test_vigenere_exemples_sujet(self):
        # Clé CLE : ATTAQUE A L'AUBE donne CEXCBYG L P'CFFG
        enc1 = chiffrer_vigenere("ATTAQUE A L'AUBE", "CLE")
        self.assertEqual(enc1, "CEXCBYG L P'CFFG")
        dec1 = dechiffrer_vigenere("CEXCBYG L P'CFFG", "CLE")
        self.assertEqual(dec1, "ATTAQUE A L'AUBE")
        
        # Clé TP : LA CLE, 14H donne EP VAX, 14W
        enc2 = chiffrer_vigenere("LA CLE, 14H", "TP")
        self.assertEqual(enc2, "EP VAX, 14W")
        dec2 = dechiffrer_vigenere("EP VAX, 14W", "TP")
        self.assertEqual(dec2, "LA CLE, 14H")

    # -----------------------------
    # TESTS TP 2 : CHALLENGES GROUPE 34
    # -----------------------------
    def test_tp2_challenge_1_vigenere(self):
        # Flag Vigenère chiffré : KAAXBGFF avec clé SFMYUHWKCP
        flag = dechiffrer_vigenere("KAAXBGFF", "SFMYUHWKCP")
        self.assertEqual(flag, "SVOZHZJV")

    def test_tp2_challenge_2_casseur(self):
        cle, dec = casser_vigenere_longueur_connue(TEXTE_CASSEUR_TP2, 6)
        self.assertEqual(cle, "TAPGNW")
        self.assertTrue(dec.startswith("LORSQU'UN ORDINATEUR PORTABLE EST VOLE"))

    def test_tp2_challenge_3_bonus(self):
        meilleure_L, meilleure_cle, dec, _ = casser_vigenere_longueur_inconnue(TEXTE_BONUS_TP2, 2, 10)
        self.assertEqual(meilleure_L, 8)
        self.assertEqual(meilleure_cle, "PCFQEGAD")
        self.assertTrue(dec.startswith("PENDANT DES SIECLES, LES ARMEES ONT CONFIE LEURS ORDRES A DES MESSAGERS."))

    def test_vigenere_ligatures_oe_ae(self):
        # La ligature œ doit être transformée en OE pour ne pas fausser le décalage de la clé
        enc = chiffrer_vigenere("Le cœur à l'école, 14h!", "CLE")
        self.assertEqual(enc, "NP GQPYT L P'GNSNP, 14L!")
        dec = dechiffrer_vigenere(enc, "CLE")
        self.assertEqual(dec, "LE COEUR A L'ECOLE, 14H!")

    def test_casseur_longueur_inconnue_evite_faux_L4(self):
        # Sur un texte chiffré avec une clé de 8 lettres (même avec préfixes proches),
        # le programme ne doit pas choisir L=4 mais bien L=8.
        _, texte_clair = casser_vigenere_longueur_connue(TEXTE_BONUS_TP2, 8)
        for cle_8 in ("ABCDEFGH", "BONJOURA", "CRYPTOBX", "ABCDABCE"):
            chiffre = chiffrer_vigenere(texte_clair, cle_8)
            L_trouve, cle_trouvee, _, _ = casser_vigenere_longueur_inconnue(chiffre, 2, 10)
            self.assertEqual(L_trouve, 8, f"L={L_trouve} choisi à tort au lieu de 8 pour {cle_8}")
            self.assertEqual(cle_trouvee, cle_8)

if __name__ == '__main__':
    unittest.main()
