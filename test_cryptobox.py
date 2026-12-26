import os
import tempfile
import unittest
import cv2
import numpy as np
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
    puissance_mod,
    fabriquer_cles,
    chiffrer_nombre_rsa,
    dechiffrer_nombre_rsa,
    chiffrer_mot_rsa,
    dechiffrer_mot_rsa,
    casser_rsa,
    casser_et_dechiffrer_rsa,
    sha256_texte,
    sha256_fichier,
    comparer_fichiers,
    retrouver_mot_de_passe_4_lettres,
    charger_image_gris,
    score_empreinte,
    comparer_dossier_suspects,
    mener_enquete_tp4,
    extraire_cle_depuis_nom,
)
from solve_all import TEXTE_CASSEUR_TP2, TEXTE_BONUS_TP2

class TestCryptoBox(unittest.TestCase):
    """Tests unitaires sur tous les modules (exemples de l'énoncé + cas pièges)."""
    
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

    # -----------------------------
    # TESTS TP 3 : RSA JOUET
    # -----------------------------
    def test_rsa_exemples_sujet(self):
        # Exemple 1 : p = 5, q = 11, e = 3 -> n = 55, phi = 40, d = 27
        n, phi, d = fabriquer_cles(5, 11, 3)
        self.assertEqual((n, phi, d), (55, 40, 27))
        self.assertEqual(chiffrer_nombre_rsa(9, 3, 55), 14)
        self.assertEqual(dechiffrer_nombre_rsa(14, 27, 55), 9)
        self.assertEqual(chiffrer_mot_rsa("BSD", 3, 55), [1, 2, 27])
        self.assertEqual(dechiffrer_mot_rsa([1, 2, 27], 27, 55), "BSD")

        # Exemple 2 : p = 61, q = 53, e = 17 -> n = 3233, d = 2753
        n2, phi2, d2 = fabriquer_cles(61, 53, 17)
        self.assertEqual((n2, phi2, d2), (3233, 3120, 2753))
        self.assertEqual(chiffrer_nombre_rsa(65, 17, 3233), 2790)
        self.assertEqual(dechiffrer_nombre_rsa(2790, 2753, 3233), 65)

    def test_rsa_validations(self):
        # e non premier avec phi (p=5, q=11 -> phi=40, e=4 invalide)
        with self.assertRaises(ValueError):
            fabriquer_cles(5, 11, 4)
        # n <= 25 interdit pour les mots (p=3, q=5 -> n=15)
        with self.assertRaises(ValueError):
            chiffrer_mot_rsa("A", 3, 15)

    def test_tp3_challenge_rsa_et_casse_rsa(self):
        # Flag RSA : n = 8299, d = 6641
        mot = dechiffrer_mot_rsa("7723 6747 1344 4423 3437 113 2293 4811", 6641, 8299)
        self.assertEqual(mot, "DIQHPWXO")

        # Flag casse RSA : n = 7493, e = 23
        p, q, phi, d, mot_casse = casser_et_dechiffrer_rsa(
            "62 2498 6071 7424 3941 3941 2131 4857", 7493, 23
        )
        self.assertEqual((p, q, phi, d), (59, 127, 7308, 1271))
        self.assertEqual(mot_casse, "RHFMCCWJ")

    # -----------------------------
    # TESTS TP 3 : EMPREINTES SHA-256
    # -----------------------------
    def test_sha256_exemples_sujet(self):
        self.assertEqual(
            sha256_texte("abc"),
            "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
        )
        self.assertEqual(
            sha256_texte(""),
            "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        )
        self.assertEqual(
            sha256_texte("BSD"),
            "49d9777da612e1f4e9269fa9f93ea324a66f9dcc7722ad812de124ef3f266d93",
        )

    def test_sha256_comparaison_fichiers(self):
        # On crée 3 fichiers temporaires (2 identiques, 1 modifié) pour tester l'effet avalanche
        with tempfile.TemporaryDirectory() as tmp:
            f1 = os.path.join(tmp, "a.txt")
            f2 = os.path.join(tmp, "b.txt")
            f3 = os.path.join(tmp, "c.txt")
            with open(f1, "w", encoding="utf-8") as f:
                f.write("contenu identique")
            with open(f2, "w", encoding="utf-8") as f:
                f.write("contenu identique")
            with open(f3, "w", encoding="utf-8") as f:
                f.write("contenu modifie")

            meme, h1, h2 = comparer_fichiers(f1, f2)
            self.assertTrue(meme)
            self.assertEqual(h1, h2)
            self.assertEqual(h1, sha256_fichier(f1))

            diff, _, h3 = comparer_fichiers(f1, f3)
            self.assertFalse(diff)
            self.assertNotEqual(h1, h3)

    def test_tp3_bonus_sha256_mot_de_passe(self):
        mdp = retrouver_mot_de_passe_4_lettres(
            "05c4cf9ff0a9d9212bee3d8002026830116debd54640197b4d004655ca2554dd"
        )
        self.assertEqual(mdp, "XUNK")

    def test_sha256_fichier_introuvable_message_simple(self):
        # Vérifie qu'on affiche bien un message clair quand le fichier n'existe pas
        with self.assertRaises(FileNotFoundError) as ctx:
            sha256_fichier("fichier_qui_nexiste_pas_123.txt")
        self.assertIn("Fichier introuvable", str(ctx.exception))

    # -----------------------------
    # TESTS TP 4 : BIOMETRIE EMPREINTES
    # -----------------------------
    def test_biometrie_match_avec_rotation_et_vigenere(self):
        # Vérifie que la trace extraite d'une empreinte (et tournée de 18 degrés)
        # retrouve bien l'empreinte d'origine avec score > 0.60 et déchiffre Vigenère.
        base_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "enquete")
        emp_path = os.path.join(base_dir, "suspects", "Team35_ORCHIDEE.png")
        emp = charger_image_gris(emp_path)
        self.assertIsNotNone(emp)

        # Créer une trace simulée issue du centre de Team35 tournée de 18°
        h, w = emp.shape
        patch = emp[40:h - 40, 20:w - 20]
        ph, pw = patch.shape
        M = cv2.getRotationMatrix2D((pw / 2, ph / 2), 18, 1)
        trace_rot = cv2.warpAffine(patch, M, (pw, ph), borderMode=cv2.BORDER_REPLICATE)

        with tempfile.TemporaryDirectory() as tmp:
            trace_file = os.path.join(tmp, "trace_test.png")
            cv2.imwrite(trace_file, trace_rot)
            ct = chiffrer_vigenere("BRAVO ENQUETE REUSSIE. LE CODE EST BIOMETRIE.", "ORCHIDEE")
            res = mener_enquete_tp4(trace_file, os.path.join(base_dir, "suspects"), ct, seuil=0.60)
            self.assertTrue(res["coupable_trouve"])
            self.assertEqual(res["meilleur"]["cle"], "ORCHIDEE")
            self.assertGreater(res["meilleur"]["score"], 0.60)
            self.assertEqual(res["code"], "BIOMETRIE")

    def test_biometrie_faux_doigt_inconnu(self):
        # La trace Team 34 comparée aux suspects officiels ne dépasse pas 0.60 -> INCONNU.
        base_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "enquete")
        res = mener_enquete_tp4(
            os.path.join(base_dir, "trace_team34.png"),
            os.path.join(base_dir, "suspects"),
            "FDBVVD QRGLLCI",
            seuil=0.60,
        )
        self.assertFalse(res["coupable_trouve"])
        self.assertEqual(res["code"], "INCONNU")
        self.assertEqual(res["nb_suspects"], 49)
        self.assertEqual(extraire_cle_depuis_nom("Team 21 · clé AMANDE.png"), "AMANDE")

    def test_enquete_script_coherent_avec_module(self):
        # Vérifie que le script enquete/enquete.py donne bien le même score que cryptobox/biometrie.py
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "enquete_script",
            os.path.join(os.path.dirname(os.path.abspath(__file__)), "enquete", "enquete.py"),
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        base_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "enquete")
        trace = charger_image_gris(os.path.join(base_dir, "trace_team34.png"))
        emp = charger_image_gris(os.path.join(base_dir, "suspects", "Team35_ORCHIDEE.png"))
        self.assertAlmostEqual(mod.score(trace, emp), score_empreinte(trace, emp), places=6)
        self.assertEqual(mod.extraire_cle("Team 35 · clé ORCHIDEE.png"), "ORCHIDEE")

if __name__ == '__main__':
    unittest.main()
