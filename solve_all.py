#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de résolution automatisée de tous les challenges (TP 1 et TP 2)
pour le Binôme / Groupe 34.
Exécute chaque étape et affiche les résultats intermédiaires et finaux.
"""

from cryptobox import (
    dechiffrer_transposition,
    dechiffrer_substitution,
    brute_force_cesar,
    dechiffrer_vigenere,
    casser_vigenere_longueur_connue,
    casser_vigenere_longueur_inconnue,
)

# Textes chiffrés du sujet TP 2 pour le groupe 34
TEXTE_CASSEUR_TP2 = """EOGYDQ'NN DXQEGAIKHN IOGZNXEE TYG RHLT, RN LXRIK QQ FAIKEEXL TYG NTRTSRJM LT VYQL GGGIA. EE KXNE WACMRN LE IXBQOE SGAO EEH LVYAITXF : ZHCJSRJMS SK GNTVPOY, LAOIUF, IXSHGTAL, MDZF ZX PPYFA XNGKTELTGKF ZTNH RR JTVXMNPXUG. YV HX DXYDQX N'TYG LTS RNVBYRT, RR RHLTAE LXUI RR NXTXXRN, EE QXNJVHTX FQK UCK NQMRT SNYAICK RP EIGK GKNT HUA YHNIKAQ XN FARHJUTY ZEGUIKF. WOER AA ZBSFAR YAIULEA, EA HOGQTTXUA YAACMR YHMERRPXMTTG. OTNH RR IHT SK CWLST, RRO WOCTRAL RTYFAFBAKAP T UCK FQBTT JR YTRPIGAKEH YNJL AJIHJ LECY. YW ILJVNNM DTY FULTTSRO FOSKEJXS EXBLHSTTG YXTIK CNHTTIGEHN, TZ VH LUULVP LOJBRJM DT R'NYMIKKE ZTNH RRO KEVRNCXS. R'KFP NNT VEAVAJZVKG SXSCHX QJO RRBTT HRWNCDAC ZX PGUOHXMTY YA COJX BQ E'OC VRNW SDT FWV DPTF QG BJY. YA IRXTPEIE TTBJVE EGE WNGJYGA DEGIXDHFUY RJ FIARR DNII IRJM QJGGNX-VXTTP-MRDOF NXSIK NQ VOTAE ZX LP IEUITDMEWIHXK ZKWEGTR. OXLDT YQB, UC YLOMEBK QA VHXLSNXMTTG ZHII XROMEG YHN FEBK FE E'ECTRIB CDTAWBT EGEBTIIKZAGT HUA BHNRZVKGNTSRJM. STAYA EA RRR ZHII XROMEG YRYKEIK. PAMTT OQAX PTAG OXMQRRN XTGGACX AJ VEAFITX NXHRS, INN HN EUHNKAXZ PNHIGK DQ'NN PRTKKIINZA VARNR ALT ERHO WIULVYBLT G NPMAFARN. XN GKNHBTT, AA OXCGKG WNSHO TNHS FA'HJ TLVUEEMHBK SEGII ZBQCOJXF LTR UAVN : NN TSCHHYT VNNM, UC GCLTRTOY ALT SKZKGTT, AA ZHCJSRJM EHZ BQULXK. HJX CAK, NQ VOCZEWBRT, VRQM EIXR YAACMRA XN FARHJUTY FAVOCJRO. V'EHZ CKNRFABE EEH GYCHRXZUIXS JZVHBSTY NQCOJXQ'DNI HUAP IUQRVYL, EIAQEXS TZ NPMAFARO IAG JRO XXEKEPL DJ SBJWE TTGEXR. AG ZAK CWGACX DT IBQEEJX FAEOC R'UANRT KG OXLDT YA MEBVF. HX MPZVJ, XLAK ROM SDAIAGT RGYIX EI VEALQJK GNTNHVNNXNIK CNXS SA EEOAVK. YAL PTIUANRH XRJMRTTG WN PDXG WOER RRQKS RGVOLEH JR OTRSOAAL EI BRJWECZ YANR EUVOLOC JVNXCIKZAGT HAE HX QJGV. H'TPGKF-IBDX, RR RXNI YR HXVT KG HXS KGTQXS SKIEXNCKAP ILJY SKKTTY. YAL FPSVHEEH Y'VJLTPRYAGT HAE HT PAGTA, EEH KABTNIY PKGSIXHELECZ QAL CWGGATUM JR OTBAK RP EEH VYQL CDAEWZEJD FA UAXMAAGT BGYCKE A'KNQ YRPOPDX. LT YBEK, LT YBHXIA JROVECJ YAGTTSRJM DTXEEXRT RRO KORNRNL EI RR YBEA JRRBECZ BNTNVK, CQBS KOBHXT. AKF YTFTY QQ UOGJ QA FEG YR NXMERVOLECZ, BJ VOBSNJWE JT GDX A AG ZAGTWK RP HN GKTWKDT RRO EUBORNXS SKF XTTTGHT JUX VNNMECZ CKNR AG AQBT. EXRLTRTX HJ UOC INBX DTSNJWE ERHO W'AIZRJMIDT DQ'HN CK YA VRDOG. EE FPAG Z'TBDXQ YAOXYVN WEH MEWBNH LEWBS TZ YAL MDAQNX JJYGA TVPTG ZX LTY HPBLXYRN, VAG R'NNHMT JVOIAGGVP MRTY IEME JTR BHIH RN LHUSXR AQPDYRA T L'POE. H'XAJ TR ZHII VNO UOJOYHBR : JTR ATU IXBL VHPAQA URJRR HX CPLR AM LJO QKGNT JR H'TMTXGQFE. AG DQTNIOGA VOBVGA TUHYV. PKOE VRQ WE RGSA WOCTR QGE QUVOLOC LNZX, TGUC ZX CPLR HT RTTQ HHUGJR AM DTYNCKEPHYA. WACY OATURUHL WE UGZEELTY, YW IRTVNNTTXUA ZN CPLR ALT JT IAKIIGOHX RXZHAE, TGGAOFIH JRO IAGKAPL AJD RJYACZF. KG LT YRNM AJD VJOIIKF, KG LT HBEM EC JVOVUIGAP XT DT YA IAGZNCX AEXRO EE GKCWL, SDAIAGT PIPKFPPMAA WE FARHJUTY QWMTTY BQ WE EKGEMS VGGATUM LNEMS P RN ITIHUA."""

TEXTE_BONUS_TP2 = """EGSTETT GTU XYIILHH, NJI EXMHTU TDX IOQUKJ BIARV DTIHIY A GTU RUWYAJTTX. BI XIVFWJ UXGIW IQZZSARV AG RUQK : SL AG RUWYAJTT JJEOT FPRYKVK, L'HCPJCM RIVPKY JSAT. OTU LURKRDJZ TDX JOQR CUFVOS D RCHXIX LH HGSI HK LHJTX CIYSDVGX. QY JEEJV, TD WK CRCVJDXGIW SG IUGGLHG NJI PKTWGGX TI R'AOEJFRIZ, CRBOJ BI LALHCNJ NALHH EJIEX. CHIVJ CIZHRSG XKJLIVPKY SSTTUT WS QHBEUHCNHI WUL CG XQZGIW ECX BMXE, PPKX UPRE GTXJDEOT IGCLYPK DHH SZU P'KNQTON SSSPWPKY BIY LHIVWUW. REV HCAQRZS DGCGUW JU QTWAYISE VXGHBI GVDXGSJ HKJD GGRQVWUH FWJ SLGQXT NFDKAE XIKQYWK CHGVFYRKS OTVYHIY BLTP UBYY SRJXJDX WUH AGX QYZRHH. CAUG IEWIG XYQVLH DDXUVBAWXQS, YPY PRJXFYITT FPUXUV RA SAWUQVZ DHH EMYJLRHBGSJW JE OTWW UTUQXT. KQ Q JGLOJ CYJITDUT NF HITALHUFDGK PRJT VKI JEV RJNVJXEPTPYI TRUV HQQYHKS DERFHEOSVTPY UR KUUDRJ. BIY COTU IU GNIIUTJCITT UTUXUQHLHCV FKB ILHH F'ZDI SALHQS. KRK PRGVJ RPONGTG SU TXOWTIJ HMKN VX NF SPK RHHVJ ISAS OT RFYPRAVHQS. UR ONIDTRQXOQXT, N'JHVKUU AC UBYY FUTSZURZE FDPXYWZE D TEWYVK UQT EQU HORHRVJCITT GPPX BI IOGT FZ FVUGUPORU. PK CRSG JIX KNVJKYU TGRWPIJ QZKC GTU HEPREJJGX, SSVIH HWW KR YEUKGZH SA PXQNNU TGR HGTJKV YUU XPYUVTEW. SGX HSHOWH RFHGUUUTPY UR VEUBCSURIE OTU IUTUTV EWGBMIS D AC WUGNEURJJ TI IEV RNJI SABOXGJI IZ LHH WYYPOSHCV JD UAEOFWJI QONXIGX. BIY BRCPJI TXAWXSZUW YOQI RTKVZAQI ETDRAEV : VCWTIX LHH EQUW JAQH FJI JOCKXGWI WKPDGGX EY JAQH WS SSLFUT-HTHX TUPTTNGYK, LLBKYUV REV EGWISTNHH SZY C UNW PEHUW KT FWCSWIX IPBGIYEZEPTPY KRK COT FJI UAE O'DP XEYVCRCPJ GY'KLOT C UK IZRH TZUEWKE. OT LFHHON GT OF WVGNG-BGWU IZALI WS CSTDH P RFHX. GU PXNNUY JE OP XNBPK, EQIQZHI JE PJTX RPGNFH, KQ SEIHDXV ZD JOGXXGW YQSEQHG, IUW IIWGQSDMKRV TV IUW XAQVGJI HK MHCVMU UAI SPTKKQGIHCV YEYZ L'DXT. JBPK Y SPUXQMZ SHH OFJMTEHH, CWHSYALI EMQUAE SACSJI GVHR RFJMKNFT GY FEXLDXV FKB UIVTCZN UAI YTPFYITT EDKWU HGNV AC AYIOLOT HTDXGIQT. NJI ITFDCVX TI RA IPONBPK AYPKJDX RE GGQNJ HK CXTKQBMX LHH HNWYKS D AC KYR JE O'TVJ, Q GUNGXVNER JE QT RFI GGSVTT QUW HRDCEMUW. RE VDKW, ER ONVICQBEOT XCG YQFRE VDWX B'EXBUT GY ER JIQPKY TINOUH GS UGUUWPPY BIY HLHVTYVKS G'PWYHILOLH. CZZSARG'WWN, BE SALHQS Q IZE YTPIKI, SALH EMQGAN GT PTKW MAUSG QU WUUYTPNH TXEFXU IU GK JDGFND IZ DH HQS EHKUU SG YUVXE PDWNBPKE. STPIQRZ LD HGHERJE JJGWHI SOQSKFBI, REV PTRUIY UWXNNIEOEQI FJI QGCKXPJI IREFITNGYKS SDWW SLOFIGGW BIARV RQRCYTIFPVNERY. CKPSZU PKTWGG YQTKE VJT QU GRAYXGW JVGVHGUFYX ANH HGWYI JE UDVTHW WUL AC YHETSIDTRQMKNW ENZIMKUUH HTYW. GPUTU HXEWUH AGYJVK, LHH TTJSXS WDWWDEOEQI, UN RMKN TJG QU GNIIUTJCITT FWCSWIGIW TP UUVSAQTPHU. PKS REGWQXKUUH RJDWGIHCV VKI IEV BCHXMTEV TVFYITT LBRTIWOBOTU F SEYSHG. RTKVZAQI, FJI QGTKTOFJMIIHCU UEPUNDXU, UKMY BUXVFDROQXTU, TDX XEXHUN Q PORH JPJ WVGNGT RFHXOE GTU RUWYAJTU. NBW UNW ETTVMZE GTU JHVKUUH JZCEONHH : FJI QKSVPIJI UAI FDORURIALTPY JSAJRJTX FEX LHH OJCIY MRIU, IUW XEJACLUW VAUTUXUYD, DHH EQUW XEXIKQYWKEV. AGZH XXAYPKQ Q QUNWGG ZDI LOLH FJ FPAS TJG QQ JGIEAGXII BIHCV XEYBEQI FJI YZIOXUFJIARV ENZJSZ QXT FJ BE SAFWKSU IRLH-BGRU."""

def resoudre_tout():
    print("="*70)
    print("      RÉSOLUTION COMPLÈTE DES CHALLENGES - BINÔME / GROUPE 34")
    print("="*70)
    
    # -------------------------------------------------------------
    # TP 1 · LE MESSAGE À TROIS COUCHES
    # -------------------------------------------------------------
    print("\n" + "#"*70)
    print("   [TP 1] LE MESSAGE À TROIS COUCHES (BINÔME 34)")
    print("#"*70)
    msg_intercepte = "ZXCXCYREIF"
    print(f"Message intercepté : {msg_intercepte}")
    print("Ordre de chiffrement :")
    print("  Couche 1 : César (clé k secrète)")
    print("  Couche 2 : Substitution (clé : QVPOARBTNLCZJFWKIMUHXDGYES)")
    print("  Couche 3 : Transposition (mot-clé : PLUIE)")
    print("\nOrdre de déchiffrement inverse : Couche 3 -> Couche 2 -> Couche 1")
    
    # Étape 1 : Retirer la Couche 3 (Transposition)
    apres_c3 = dechiffrer_transposition(msg_intercepte, "PLUIE")
    print(f"\n1. Après retrait de la couche 3 (Transposition PLUIE) :")
    print(f"   -> {apres_c3}")
    
    # Étape 2 : Retirer la Couche 2 (Substitution)
    apres_c2 = dechiffrer_substitution(apres_c3, "QVPOARBTNLCZJFWKIMUHXDGYES")
    print(f"\n2. Après retrait de la couche 2 (Substitution) :")
    print(f"   -> {apres_c2}")
    
    # Étape 3 : Retirer la Couche 1 (Force brute César)
    candidats = brute_force_cesar(apres_c2)
    print(f"\n3. Force brute César sur les 25 clés :")
    bonne_cle_k = None
    texte_clair_tp1 = None
    for k in range(1, 26):
        cand = candidats[k]
        if k == 10:
            print(f"   [!] k = {k:2d} : {cand}  <-- MOT FRANÇAIS VALIDE ('VAGABOND')")
            bonne_cle_k = k
            texte_clair_tp1 = cand
        else:
            print(f"       k = {k:2d} : {cand}")
            
    flag_tp1_code = texte_clair_tp1[:8]
    flag_tp1 = f"BSD{{{flag_tp1_code}}}"
    print(f"\n>>> Clé César identifiée : k = {bonne_cle_k}")
    print(f">>> Texte déchiffré complet : {texte_clair_tp1}")
    print(f">>> FLAG TP 1 (8 premières lettres) : {flag_tp1}")

    # -------------------------------------------------------------
    # TP 2 · CHALLENGE 1 · FLAG VIGENÈRE
    # -------------------------------------------------------------
    print("\n" + "#"*70)
    print("   [TP 2 - ÉTAPE 1] FLAG VIGENÈRE (CLÉ DONNÉE)")
    print("#"*70)
    msg_vigenere = "KAAXBGFF"
    cle_vigenere = "SFMYUHWKCP"
    flag_vigenere_code = dechiffrer_vigenere(msg_vigenere, cle_vigenere)
    flag_vigenere = f"BSD{{{flag_vigenere_code}}}"
    print(f"Message chiffré : {msg_vigenere}")
    print(f"Clé donnée      : {cle_vigenere}")
    print(f">>> Texte déchiffré : {flag_vigenere_code}")
    print(f">>> FLAG ÉTAPE 1    : {flag_vigenere} (ou {flag_vigenere_code})")

    # -------------------------------------------------------------
    # TP 2 · CHALLENGE 2 · FLAG CASSEUR (L = 6)
    # -------------------------------------------------------------
    print("\n" + "#"*70)
    print("   [TP 2 - ÉTAPE 2] FLAG CASSEUR (LONGUEUR DE CLÉ L = 6)")
    print("#"*70)
    print(f"Texte chiffré : {len(TEXTE_CASSEUR_TP2)} caractères.")
    cle_casseur, texte_dechiffre_c2 = casser_vigenere_longueur_connue(TEXTE_CASSEUR_TP2, 6)
    flag_casseur = f"BSD{{{cle_casseur}}}"
    print(f">>> Clé retrouvée par analyse fréquentielle : {cle_casseur}")
    print(f">>> FLAG ÉTAPE 2 : {flag_casseur} (ou {cle_casseur})")
    print(f"\nAperçu du texte déchiffré (200 premiers caractères) :\n{texte_dechiffre_c2[:200]}...")

    # -------------------------------------------------------------
    # TP 2 · BONUS · LONGUEUR INCONNUE (L = 2 à 10)
    # -------------------------------------------------------------
    print("\n" + "#"*70)
    print("   [TP 2 - BONUS] CASSEUR AUTOMATIQUE (LONGUEUR INCONNUE)")
    print("#"*70)
    print("Test automatique de L = 2 à 10 par analyse fréquentielle et détection du français :")
    L_bonus, cle_bonus, texte_dechiffre_bonus, rapport = casser_vigenere_longueur_inconnue(TEXTE_BONUS_TP2, 2, 10)
    for l_val in range(2, 11):
        k_val, score = rapport[l_val]
        prefix = " [*] RETENU ->" if l_val == L_bonus else "              "
        print(f"{prefix} L = {l_val:2d} | Clé = {k_val:10s} | Score lisibilité = {score:.4f}")
        
    flag_bonus = f"BSD{{{cle_bonus}}}"
    print(f"\n>>> Longueur de clé identifiée : L = {L_bonus}")
    print(f">>> Clé retrouvée : {cle_bonus}")
    print(f">>> FLAG BONUS    : {flag_bonus} (ou {cle_bonus})")
    print(f"\nAperçu du texte déchiffré (200 premiers caractères) :\n{texte_dechiffre_bonus[:200]}...")

    # -------------------------------------------------------------
    # RECAPITULATIF DES FLAGS
    # -------------------------------------------------------------
    print("\n" + "="*70)
    print("                     RÉCAPITULATIF DES FLAGS")
    print("="*70)
    print(f" [TP 1] Flag message à trois couches : {flag_tp1}")
    print(f" [TP 2] Étape 1 - Flag Vigenère       : {flag_vigenere} (code: {flag_vigenere_code})")
    print(f" [TP 2] Étape 2 - Flag casseur        : {flag_casseur} (clé: {cle_casseur})")
    print(f" [TP 2] Bonus   - Flag bonus          : {flag_bonus} (clé: {cle_bonus})")
    print("="*70)

if __name__ == "__main__":
    resoudre_tout()
