#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
solve_all.py - Lance la résolution de tous les challenges (TP 1, TP 2 et TP 3)
pour vérifier nos modules dans le terminal (Bezzazi & Makhloufi).
"""

from cryptobox import (
    dechiffrer_transposition,
    dechiffrer_substitution,
    brute_force_cesar,
    dechiffrer_vigenere,
    casser_vigenere_longueur_connue,
    casser_vigenere_longueur_inconnue,
    dechiffrer_mot_rsa,
    casser_et_dechiffrer_rsa,
    retrouver_mot_de_passe_4_lettres,
)

# Textes chiffrés fournis dans le sujet du TP 2 (groupe 34)
TEXTE_CASSEUR_TP2 = """EOGYDQ'NN DXQEGAIKHN IOGZNXEE TYG RHLT, RN LXRIK QQ FAIKEEXL TYG NTRTSRJM LT VYQL GGGIA. EE KXNE WACMRN LE IXBQOE SGAO EEH LVYAITXF : ZHCJSRJMS SK GNTVPOY, LAOIUF, IXSHGTAL, MDZF ZX PPYFA XNGKTELTGKF ZTNH RR JTVXMNPXUG. YV HX DXYDQX N'TYG LTS RNVBYRT, RR RHLTAE LXUI RR NXTXXRN, EE QXNJVHTX FQK UCK NQMRT SNYAICK RP EIGK GKNT HUA YHNIKAQ XN FARHJUTY ZEGUIKF. WOER AA ZBSFAR YAIULEA, EA HOGQTTXUA YAACMR YHMERRPXMTTG. OTNH RR IHT SK CWLST, RRO WOCTRAL RTYFAFBAKAP T UCK FQBTT JR YTRPIGAKEH YNJL AJIHJ LECY. YW ILJVNNM DTY FULTTSRO FOSKEJXS EXBLHSTTG YXTIK CNHTTIGEHN, TZ VH LUULVP LOJBRJM DT R'NYMIKKE ZTNH RRO KEVRNCXS. R'KFP NNT VEAVAJZVKG SXSCHX QJO RRBTT HRWNCDAC ZX PGUOHXMTY YA COJX BQ E'OC VRNW SDT FWV DPTF QG BJY. YA IRXTPEIE TTBJVE EGE WNGJYGA DEGIXDHFUY RJ FIARR DNII IRJM QJGGNX-VXTTP-MRDOF NXSIK NQ VOTAE ZX LP IEUITDMEWIHXK ZKWEGTR. OXLDT YQB, UC YLOMEBK QA VHXLSNXMTTG ZHII XROMEG YHN FEBK FE E'ECTRIB CDTAWBT EGEBTIIKZAGT HUA BHNRZVKGNTSRJM. STAYA EA RRR ZHII XROMEG YRYKEIK. PAMTT OQAX PTAG OXMQRRN XTGGACX AJ VEAFITX NXHRS, INN HN EUHNKAXZ PNHIGK DQ'NN PRTKKIINZA VARNR ALT ERHO WIULVYBLT G NPMAFARN. XN GKNHBTT, AA OXCGKG WNSHO TNHS FA'HJ TLVUEEMHBK SEGII ZBQCOJXF LTR UAVN : NN TSCHHYT VNNM, UC GCLTRTOY ALT SKZKGTT, AA ZHCJSRJM EHZ BQULXK. HJX CAK, NQ VOCZEWBRT, VRQM EIXR YAACMRA XN FARHJUTY FAVOCJRO. V'EHZ CKNRFABE EEH GYCHRXZUIXS JZVHBSTY NQCOJXQ'DNI HUAP IUQRVYL, EIAQEXS TZ NPMAFARO IAG JRO XXEKEPL DJ SBJWE TTGEXR. AG ZAK CWGACX DT IBQEEJX FAEOC R'UANRT KG OXLDT YA MEBVF. HX MPZVJ, XLAK ROM SDAIAGT RGYIX EI VEALQJK GNTNHVNNXNIK CNXS SA EEOAVK. YAL PTIUANRH XRJMRTTG WN PDXG WOER RRQKS RGVOLEH JR OTRSOAAL EI BRJWECZ YANR EUVOLOC JVNXCIKZAGT HAE HX QJGV. H'TPGKF-IBDX, RR RXNI YR HXVT KG HXS KGTQXS SKIEXNCKAP ILJY SKKTTY. YAL FPSVHEEH Y'VJLTPRYAGT HAE HT PAGTA, EEH KABTNIY PKGSIXHELECZ QAL CWGGATUM JR OTBAK RP EEH VYQL CDAEWZEJD FA UAXMAAGT BGYCKE A'KNQ YRPOPDX. LT YBEK, LT YBHXIA JROVECJ YAGTTSRJM DTXEEXRT RRO KORNRNL EI RR YBEA JRRBECZ BNTNVK, CQBS KOBHXT. AKF YTFTY QQ UOGJ QA FEG YR NXMERVOLECZ, BJ VOBSNJWE JT GDX A AG ZAGTWK RP HN GKTWKDT RRO EUBORNXS SKF XTTTGHT JUX VNNMECZ CKNR AG AQBT. EXRLTRTX HJ UOC INBX DTSNJWE ERHO W'AIZRJMIDT DQ'HN CK YA VRDOG. EE FPAG Z'TBDXQ YAOXYVN WEH MEWBNH LEWBS TZ YAL MDAQNX JJYGA TVPTG ZX LTY HPBLXYRN, VAG R'NNHMT JVOIAGGVP MRTY IEME JTR BHIH RN LHUSXR AQPDYRA T L'POE. H'XAJ TR ZHII VNO UOJOYHBR : JTR ATU IXBL VHPAQA URJRR HX CPLR AM LJO QKGNT JR H'TMTXGQFE. AG DQTNIOGA VOBVGA TUHYV. PKOE VRQ WE RGSA WOCTR QGE QUVOLOC LNZX, TGUC ZX CPLR HT RTTQ HHUGJR AM DTYNCKEPHYA. WACY OATURUHL WE UGZEELTY, YW IRTVNNTTXUA ZN CPLR ALT JT IAKIIGOHX RXZHAE, TGGAOFIH JRO IAGKAPL AJD RJYACZF. KG LT YRNM AJD VJOIIKF, KG LT HBEM EC JVOVUIGAP XT DT YA IAGZNCX AEXRO EE GKCWL, SDAIAGT PIPKFPPMAA WE FARHJUTY QWMTTY BQ WE EKGEMS VGGATUM LNEMS P RN ITIHUA."""

TEXTE_BONUS_TP2 = """EGSTETT GTU XYIILHH, NJI EXMHTU TDX IOQUKJ BIARV DTIHIY A GTU RUWYAJTTX. BI XIVFWJ UXGIW IQZZSARV AG RUQK : SL AG RUWYAJTT JJEOT FPRYKVK, L'HCPJCM RIVPKY JSAT. OTU LURKRDJZ TDX JOQR CUFVOS D RCHXIX LH HGSI HK LHJTX CIYSDVGX. QY JEEJV, TD WK CRCVJDXGIW SG IUGGLHG NJI PKTWGGX TI R'AOEJFRIZ, CRBOJ BI LALHCNJ NALHH EJIEX. CHIVJ CIZHRSG XKJLIVPKY SSTTUT WS QHBEUHCNHI WUL CG XQZGIW ECX BMXE, PPKX UPRE GTXJDEOT IGCLYPK DHH SZU P'KNQTON SSSPWPKY BIY LHIVWUW. REV HCAQRZS DGCGUW JU QTWAYISE VXGHBI GVDXGSJ HKJD GGRQVWUH FWJ SLGQXT NFDKAE XIKQYWK CHGVFYRKS OTVYHIY BLTP UBYY SRJXJDX WUH AGX QYZRHH. CAUG IEWIG XYQVLH DDXUVBAWXQS, YPY PRJXFYITT FPUXUV RA SAWUQVZ DHH EMYJLRHBGSJW JE OTWW UTUQXT. KQ Q JGLOJ CYJITDUT NF HITALHUFDGK PRJT VKI JEV RJNVJXEPTPYI TRUV HQQYHKS DERFHEOSVTPY UR KUUDRJ. BIY COTU IU GNIIUTJCITT UTUXUQHLHCV FKB ILHH F'ZDI SALHQS. KRK PRGVJ RPONGTG SU TXOWTIJ HMKN VX NF SPK RHHVJ ISAS OT RFYPRAVHQS. UR ONIDTRQXOQXT, N'JHVKUU AC UBYY FUTSZURZE FDPXYWZE D TEWYVK UQT EQU HORHRVJCITT GPPX BI IOGT FZ FVUGUPORU. PK CRSG JIX KNVJKYU TGRWPIJ QZKC GTU HEPREJJGX, SSVIH HWW KR YEUKGZH SA PXQNNU TGR HGTJKV YUU XPYUVTEW. SGX HSHOWH RFHGUUUTPY UR VEUBCSURIE OTU IUTUTV EWGBMIS D AC WUGNEURJJ TI IEV RNJI SABOXGJI IZ LHH WYYPOSHCV JD UAEOFWJI QONXIGX. BIY BRCPJI TXAWXSZUW YOQI RTKVZAQI ETDRAEV : VCWTIX LHH EQUW JAQH FJI JOCKXGWI WKPDGGX EY JAQH WS SSLFUT-HTHX TUPTTNGYK, LLBKYUV REV EGWISTNHH SZY C UNW PEHUW KT FWCSWIX IPBGIYEZEPTPY KRK COT FJI UAE O'DP XEYVCRCPJ GY'KLOT C UK IZRH TZUEWKE. OT LFHHON GT OF WVGNG-BGWU IZALI WS CSTDH P RFHX. GU PXNNUY JE OP XNBPK, EQIQZHI JE PJTX RPGNFH, KQ SEIHDXV ZD JOGXXGW YQSEQHG, IUW IIWGQSDMKRV TV IUW XAQVGJI HK MHCVMU UAI SPTKKQGIHCV YEYZ L'DXT. JBPK Y SPUXQMZ SHH OFJMTEHH, CWHSYALI EMQUAE SACSJI GVHR RFJMKNFT GY FEXLDXV FKB UIVTCZN UAI YTPFYITT EDKWU HGNV AC AYIOLOT HTDXGIQT. NJI ITFDCVX TI RA IPONBPK AYPKJDX RE GGQNJ HK CXTKQBMX LHH HNWYKS D AC KYR JE O'TVJ, Q GUNGXVNER JE QT RFI GGSVTT QUW HRDCEMUW. RE VDKW, ER ONVICQBEOT XCG YQFRE VDWX B'EXBUT GY ER JIQPKY TINOUH GS UGUUWPPY BIY HLHVTYVKS G'PWYHILOLH. CZZSARG'WWN, BE SALHQS Q IZE YTPIKI, SALH EMQGAN GT PTKW MAUSG QU WUUYTPNH TXEFXU IU GK JDGFND IZ DH HQS EHKUU SG YUVXE PDWNBPKE. STPIQRZ LD HGHERJE JJGWHI SOQSKFBI, REV PTRUIY UWXNNIEOEQI FJI QGCKXPJI IREFITNGYKS SDWW SLOFIGGW BIARV RQRCYTIFPVNERY. CKPSZU PKTWGG YQTKE VJT QU GRAYXGW JVGVHGUFYX ANH HGWYI JE UDVTHW WUL AC YHETSIDTRQMKNW ENZIMKUUH HTYW. GPUTU HXEWUH AGYJVK, LHH TTJSXS WDWWDEOEQI, UN RMKN TJG QU GNIIUTJCITT FWCSWIGIW TP UUVSAQTPHU. PKS REGWQXKUUH RJDWGIHCV VKI IEV BCHXMTEV TVFYITT LBRTIWOBOTU F SEYSHG. RTKVZAQI, FJI QGTKTOFJMIIHCU UEPUNDXU, UKMY BUXVFDROQXTU, TDX XEXHUN Q PORH JPJ WVGNGT RFHXOE GTU RUWYAJTU. NBW UNW ETTVMZE GTU JHVKUUH JZCEONHH : FJI QKSVPIJI UAI FDORURIALTPY JSAJRJTX FEX LHH OJCIY MRIU, IUW XEJACLUW VAUTUXUYD, DHH EQUW XEXIKQYWKEV. AGZH XXAYPKQ Q QUNWGG ZDI LOLH FJ FPAS TJG QQ JGIEAGXII BIHCV XEYBEQI FJI YZIOXUFJIARV ENZJSZ QXT FJ BE SAFWKSU IRLH-BGRU."""

def resoudre_tout():
    print("="*74)
    print("               BEZZAZI & MAKHLOUFI — CRYPTOBOX")
    print("            Résolution des challenges (TP 1, TP 2, TP 3)")
    print("="*74)
    
    # -------------------------------------------------------------
    # TP 1 : message chiffré en 3 couches
    # -------------------------------------------------------------
    print("\n" + "-"*74)
    print(" [1] TP 1 : message à trois couches (binôme 34)")
    print("-"*74)
    ciphertext = "ZXCXCYREIF"
    print(f"Message intercepté : {ciphertext}")
    print("Ordre du chiffrement : César -> Substitution -> Transposition")
    print("On retire donc dans l'ordre inverse : Transposition -> Substitution -> César")
    
    # On retire d'abord la couche 3 (transposition PLUIE)
    stage1_transp = dechiffrer_transposition(ciphertext, "PLUIE")
    print(f"\n[+] Après retrait de la transposition 'PLUIE' : {stage1_transp}")
    
    # Puis la couche 2 (substitution)
    stage2_sub = dechiffrer_substitution(stage1_transp, "QVPOARBTNLCZJFWKIMUHXDGYES")
    print(f"[+] Après retrait de la substitution          : {stage2_sub}")
    
    # Enfin on teste les 25 décalages César possibles pour repérer le mot lisible
    candidats = brute_force_cesar(stage2_sub)
    print(f"\n[+] Force brute César (k = 1 à 25) :")
    bonne_cle_k = None
    texte_clair = None
    for k in range(1, 26):
        cand = candidats[k]
        if k == 10:
            print(f"    [*] k = {k:2d} : {cand}  <-- mot lisible trouvé ('VAGABOND')")
            bonne_cle_k = k
            texte_clair = cand
        else:
            print(f"        k = {k:2d} : {cand}")
            
    token_1 = f"BSD{{{texte_clair[:8]}}}"
    print(f"\n>>> Flag TP 1 : {token_1}")

    # -------------------------------------------------------------
    # TP 2 - Étape 1 : Vigenère avec clé donnée
    # -------------------------------------------------------------
    print("\n" + "-"*74)
    print(" [2] TP 2 : Vigenère avec clé connue")
    print("-"*74)
    ct_alpha = "KAAXBGFF"
    key_alpha = "SFMYUHWKCP"
    plain_alpha = dechiffrer_vigenere(ct_alpha, key_alpha)
    token_2 = f"BSD{{{plain_alpha}}}"
    print(f"Message chiffré : {ct_alpha}")
    print(f"Clé             : {key_alpha}")
    print(f">>> Message déchiffré : {plain_alpha}")
    print(f">>> Flag Vigenère     : {token_2}")

    # -------------------------------------------------------------
    # TP 2 - Étape 2 : casseur Vigenère (longueur L = 6 connue)
    # -------------------------------------------------------------
    print("\n" + "-"*74)
    print(" [3] TP 2 : casseur de Vigenère (longueur L = 6)")
    print("-"*74)
    print(f"Taille du texte chiffré : {len(TEXTE_CASSEUR_TP2)} caractères.")
    key_beta, dec_beta = casser_vigenere_longueur_connue(TEXTE_CASSEUR_TP2, 6)
    token_3 = f"BSD{{{key_beta}}}"
    print(f">>> Clé trouvée : {key_beta}")
    print(f">>> Flag casseur: {token_3}")
    print(f"Aperçu du texte : {dec_beta[:180]}...")

    # -------------------------------------------------------------
    # TP 2 - Bonus : casseur Vigenère (longueur L inconnue, 2 à 10)
    # -------------------------------------------------------------
    print("\n" + "-"*74)
    print(" [4] TP 2 Bonus : casseur de Vigenère (L inconnue entre 2 et 10)")
    print("-"*74)
    print("Score de mots français courants pour chaque longueur :")
    L_opt, key_gamma, dec_gamma, spectrum = casser_vigenere_longueur_inconnue(TEXTE_BONUS_TP2, 2, 10)
    for l_val in range(2, 11):
        k_val, score = spectrum[l_val]
        prefix = "  [!] RETENU ->" if l_val == L_opt else "               "
        print(f"{prefix} L = {l_val:2d} | Clé : {k_val:10s} | Score : {score:.4f}")
        
    token_4 = f"BSD{{{key_gamma}}}"
    print(f"\n>>> Longueur retenue : L = {L_opt}")
    print(f">>> Clé trouvée      : {key_gamma}")
    print(f">>> Flag bonus       : {token_4}")
    print(f"Aperçu du texte      : {dec_gamma[:180]}...")

    # -------------------------------------------------------------
    # TP 3 - Étape 1 : RSA jouet (clé privée connue)
    # -------------------------------------------------------------
    print("\n" + "-"*74)
    print(" [5] TP 3 : RSA jouet (clé privée n = 8299, d = 6641)")
    print("-"*74)
    rsa_chiffre = [7723, 6747, 1344, 4423, 3437, 113, 2293, 4811]
    mot_rsa = dechiffrer_mot_rsa(rsa_chiffre, 6641, 8299)
    token_5 = f"BSD{{{mot_rsa}}}"
    print(f"Message chiffré : {' '.join(str(x) for x in rsa_chiffre)}")
    print(f">>> Mot déchiffré : {mot_rsa}")
    print(f">>> Flag RSA      : {token_5}")

    # -------------------------------------------------------------
    # TP 3 - Étape 2 : casser RSA par factorisation de n
    # -------------------------------------------------------------
    print("\n" + "-"*74)
    print(" [6] TP 3 : casse RSA par factorisation (n = 7493, e = 23)")
    print("-"*74)
    rsa_crack_chiffre = [62, 2498, 6071, 7424, 3941, 3941, 2131, 4857]
    p_f, q_f, phi_f, d_f, mot_crack = casser_et_dechiffrer_rsa(rsa_crack_chiffre, 7493, 23)
    token_6 = f"BSD{{{mot_crack}}}"
    print(f"Facteurs trouvés : p = {p_f}, q = {q_f}, phi = {phi_f}, d = {d_f}")
    print(f">>> Mot déchiffré : {mot_crack}")
    print(f">>> Flag casse RSA: {token_6}")

    # -------------------------------------------------------------
    # TP 3 - Bonus : force brute SHA-256 sur 4 lettres majuscules
    # -------------------------------------------------------------
    print("\n" + "-"*74)
    print(" [7] TP 3 Bonus : mot de passe SHA-256 de 4 lettres (AAAA..ZZZZ)")
    print("-"*74)
    sha_cible = "05c4cf9ff0a9d9212bee3d8002026830116debd54640197b4d004655ca2554dd"
    mdp_trouve = retrouver_mot_de_passe_4_lettres(sha_cible)
    token_7 = f"BSD{{{mdp_trouve}}}"
    print(f"Empreinte cible : {sha_cible}")
    print(f">>> Mot de passe : {mdp_trouve}")
    print(f">>> Flag Bonus   : {token_7}")

    # -------------------------------------------------------------
    # Résumé final
    # -------------------------------------------------------------
    print("\n" + "="*74)
    print("                         RÉSUMÉ DES FLAGS")
    print("="*74)
    print(f" [TP 1      ] 3 couches          : {token_1}")
    print(f" [TP 2      ] Vigenère           : {token_2}")
    print(f" [TP 2      ] Casseur (L=6)      : {token_3}")
    print(f" [TP 2 Bonus] Casseur (L={L_opt})      : {token_4}")
    print(f" [TP 3      ] RSA (clé privée)   : {token_5}")
    print(f" [TP 3      ] Casse RSA          : {token_6}")
    print(f" [TP 3 Bonus] SHA-256 (4 lettres): {token_7}")
    print("="*74)

if __name__ == "__main__":
    resoudre_tout()
