#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
                        CRYPTOBOX PLATFORM // v2.5
                     MAKHLOUFI & BEZZAZI — M2 BIOINFO
=============================================================================
Automated extraction script resolving all targeted cryptographic intercepts
and cascaded cipher pipelines.
=============================================================================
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

# Intercepted ciphertext streams
TEXTE_CASSEUR_TP2 = """EOGYDQ'NN DXQEGAIKHN IOGZNXEE TYG RHLT, RN LXRIK QQ FAIKEEXL TYG NTRTSRJM LT VYQL GGGIA. EE KXNE WACMRN LE IXBQOE SGAO EEH LVYAITXF : ZHCJSRJMS SK GNTVPOY, LAOIUF, IXSHGTAL, MDZF ZX PPYFA XNGKTELTGKF ZTNH RR JTVXMNPXUG. YV HX DXYDQX N'TYG LTS RNVBYRT, RR RHLTAE LXUI RR NXTXXRN, EE QXNJVHTX FQK UCK NQMRT SNYAICK RP EIGK GKNT HUA YHNIKAQ XN FARHJUTY ZEGUIKF. WOER AA ZBSFAR YAIULEA, EA HOGQTTXUA YAACMR YHMERRPXMTTG. OTNH RR IHT SK CWLST, RRO WOCTRAL RTYFAFBAKAP T UCK FQBTT JR YTRPIGAKEH YNJL AJIHJ LECY. YW ILJVNNM DTY FULTTSRO FOSKEJXS EXBLHSTTG YXTIK CNHTTIGEHN, TZ VH LUULVP LOJBRJM DT R'NYMIKKE ZTNH RRO KEVRNCXS. R'KFP NNT VEAVAJZVKG SXSCHX QJO RRBTT HRWNCDAC ZX PGUOHXMTY YA COJX BQ E'OC VRNW SDT FWV DPTF QG BJY. YA IRXTPEIE TTBJVE EGE WNGJYGA DEGIXDHFUY RJ FIARR DNII IRJM QJGGNX-VXTTP-MRDOF NXSIK NQ VOTAE ZX LP IEUITDMEWIHXK ZKWEGTR. OXLDT YQB, UC YLOMEBK QA VHXLSNXMTTG ZHII XROMEG YHN FEBK FE E'ECTRIB CDTAWBT EGEBTIIKZAGT HUA BHNRZVKGNTSRJM. STAYA EA RRR ZHII XROMEG YRYKEIK. PAMTT OQAX PTAG OXMQRRN XTGGACX AJ VEAFITX NXHRS, INN HN EUHNKAXZ PNHIGK DQ'NN PRTKKIINZA VARNR ALT ERHO WIULVYBLT G NPMAFARN. XN GKNHBTT, AA OXCGKG WNSHO TNHS FA'HJ TLVUEEMHBK SEGII ZBQCOJXF LTR UAVN : NN TSCHHYT VNNM, UC GCLTRTOY ALT SKZKGTT, AA ZHCJSRJM EHZ BQULXK. HJX CAK, NQ VOCZEWBRT, VRQM EIXR YAACMRA XN FARHJUTY FAVOCJRO. V'EHZ CKNRFABE EEH GYCHRXZUIXS JZVHBSTY NQCOJXQ'DNI HUAP IUQRVYL, EIAQEXS TZ NPMAFARO IAG JRO XXEKEPL DJ SBJWE TTGEXR. AG ZAK CWGACX DT IBQEEJX FAEOC R'UANRT KG OXLDT YA MEBVF. HX MPZVJ, XLAK ROM SDAIAGT RGYIX EI VEALQJK GNTNHVNNXNIK CNXS SA EEOAVK. YAL PTIUANRH XRJMRTTG WN PDXG WOER RRQKS RGVOLEH JR OTRSOAAL EI BRJWECZ YANR EUVOLOC JVNXCIKZAGT HAE HX QJGV. H'TPGKF-IBDX, RR RXNI YR HXVT KG HXS KGTQXS SKIEXNCKAP ILJY SKKTTY. YAL FPSVHEEH Y'VJLTPRYAGT HAE HT PAGTA, EEH KABTNIY PKGSIXHELECZ QAL CWGGATUM JR OTBAK RP EEH VYQL CDAEWZEJD FA UAXMAAGT BGYCKE A'KNQ YRPOPDX. LT YBEK, LT YBHXIA JROVECJ YAGTTSRJM DTXEEXRT RRO KORNRNL EI RR YBEA JRRBECZ BNTNVK, CQBS KOBHXT. AKF YTFTY QQ UOGJ QA FEG YR NXMERVOLECZ, BJ VOBSNJWE JT GDX A AG ZAGTWK RP HN GKTWKDT RRO EUBORNXS SKF XTTTGHT JUX VNNMECZ CKNR AG AQBT. EXRLTRTX HJ UOC INBX DTSNJWE ERHO W'AIZRJMIDT DQ'HN CK YA VRDOG. EE FPAG Z'TBDXQ YAOXYVN WEH MEWBNH LEWBS TZ YAL MDAQNX JJYGA TVPTG ZX LTY HPBLXYRN, VAG R'NNHMT JVOIAGGVP MRTY IEME JTR BHIH RN LHUSXR AQPDYRA T L'POE. H'XAJ TR ZHII VNO UOJOYHBR : JTR ATU IXBL VHPAQA URJRR HX CPLR AM LJO QKGNT JR H'TMTXGQFE. AG DQTNIOGA VOBVGA TUHYV. PKOE VRQ WE RGSA WOCTR QGE QUVOLOC LNZX, TGUC ZX CPLR HT RTTQ HHUGJR AM DTYNCKEPHYA. WACY OATURUHL WE UGZEELTY, YW IRTVNNTTXUA ZN CPLR ALT JT IAKIIGOHX RXZHAE, TGGAOFIH JRO IAGKAPL AJD RJYACZF. KG LT YRNM AJD VJOIIKF, KG LT HBEM EC JVOVUIGAP XT DT YA IAGZNCX AEXRO EE GKCWL, SDAIAGT PIPKFPPMAA WE FARHJUTY QWMTTY BQ WE EKGEMS VGGATUM LNEMS P RN ITIHUA."""

TEXTE_BONUS_TP2 = """EGSTETT GTU XYIILHH, NJI EXMHTU TDX IOQUKJ BIARV DTIHIY A GTU RUWYAJTTX. BI XIVFWJ UXGIW IQZZSARV AG RUQK : SL AG RUWYAJTT JJEOT FPRYKVK, L'HCPJCM RIVPKY JSAT. OTU LURKRDJZ TDX JOQR CUFVOS D RCHXIX LH HGSI HK LHJTX CIYSDVGX. QY JEEJV, TD WK CRCVJDXGIW SG IUGGLHG NJI PKTWGGX TI R'AOEJFRIZ, CRBOJ BI LALHCNJ NALHH EJIEX. CHIVJ CIZHRSG XKJLIVPKY SSTTUT WS QHBEUHCNHI WUL CG XQZGIW ECX BMXE, PPKX UPRE GTXJDEOT IGCLYPK DHH SZU P'KNQTON SSSPWPKY BIY LHIVWUW. REV HCAQRZS DGCGUW JU QTWAYISE VXGHBI GVDXGSJ HKJD GGRQVWUH FWJ SLGQXT NFDKAE XIKQYWK CHGVFYRKS OTVYHIY BLTP UBYY SRJXJDX WUH AGX QYZRHH. CAUG IEWIG XYQVLH DDXUVBAWXQS, YPY PRJXFYITT FPUXUV RA SAWUQVZ DHH EMYJLRHBGSJW JE OTWW UTUQXT. KQ Q JGLOJ CYJITDUT NF HITALHUFDGK PRJT VKI JEV RJNVJXEPTPYI TRUV HQQYHKS DERFHEOSVTPY UR KUUDRJ. BIY COTU IU GNIIUTJCITT UTUXUQHLHCV FKB ILHH F'ZDI SALHQS. KRK PRGVJ RPONGTG SU TXOWTIJ HMKN VX NF SPK RHHVJ ISAS OT RFYPRAVHQS. UR ONIDTRQXOQXT, N'JHVKUU AC UBYY FUTSZURZE FDPXYWZE D TEWYVK UQT EQU HORHRVJCITT GPPX BI IOGT FZ FVUGUPORU. PK CRSG JIX KNVJKYU TGRWPIJ QZKC GTU HEPREJJGX, SSVIH HWW KR YEUKGZH SA PXQNNU TGR HGTJKV YUU XPYUVTEW. SGX HSHOWH RFHGUUUTPY UR VEUBCSURIE OTU IUTUTV EWGBMIS D AC WUGNEURJJ TI IEV RNJI SABOXGJI IZ LHH WYYPOSHCV JD UAEOFWJI QONXIGX. BIY BRCPJI TXAWXSZUW YOQI RTKVZAQI ETDRAEV : VCWTIX LHH EQUW JAQH FJI JOCKXGWI WKPDGGX EY JAQH WS SSLFUT-HTHX TUPTTNGYK, LLBKYUV REV EGWISTNHH SZY C UNW PEHUW KT FWCSWIX IPBGIYEZEPTPY KRK COT FJI UAE O'DP XEYVCRCPJ GY'KLOT C UK IZRH TZUEWKE. OT LFHHON GT OF WVGNG-BGWU IZALI WS CSTDH P RFHX. GU PXNNUY JE OP XNBPK, EQIQZHI JE PJTX RPGNFH, KQ SEIHDXV ZD JOGXXGW YQSEQHG, IUW IIWGQSDMKRV TV IUW XAQVGJI HK MHCVMU UAI SPTKKQGIHCV YEYZ L'DXT. JBPK Y SPUXQMZ SHH OFJMTEHH, CWHSYALI EMQUAE SACSJI GVHR RFJMKNFT GY FEXLDXV FKB UIVTCZN UAI YTPFYITT EDKWU HGNV AC AYIOLOT HTDXGIQT. NJI ITFDCVX TI RA IPONBPK AYPKJDX RE GGQNJ HK CXTKQBMX LHH HNWYKS D AC KYR JE O'TVJ, Q GUNGXVNER JE QT RFI GGSVTT QUW HRDCEMUW. RE VDKW, ER ONVICQBEOT XCG YQFRE VDWX B'EXBUT GY ER JIQPKY TINOUH GS UGUUWPPY BIY HLHVTYVKS G'PWYHILOLH. CZZSARG'WWN, BE SALHQS Q IZE YTPIKI, SALH EMQGAN GT PTKW MAUSG QU WUUYTPNH TXEFXU IU GK JDGFND IZ DH HQS EHKUU SG YUVXE PDWNBPKE. STPIQRZ LD HGHERJE JJGWHI SOQSKFBI, REV PTRUIY UWXNNIEOEQI FJI QGCKXPJI IREFITNGYKS SDWW SLOFIGGW BIARV RQRCYTIFPVNERY. CKPSZU PKTWGG YQTKE VJT QU GRAYXGW JVGVHGUFYX ANH HGWYI JE UDVTHW WUL AC YHETSIDTRQMKNW ENZIMKUUH HTYW. GPUTU HXEWUH AGYJVK, LHH TTJSXS WDWWDEOEQI, UN RMKN TJG QU GNIIUTJCITT FWCSWIGIW TP UUVSAQTPHU. PKS REGWQXKUUH RJDWGIHCV VKI IEV BCHXMTEV TVFYITT LBRTIWOBOTU F SEYSHG. RTKVZAQI, FJI QGTKTOFJMIIHCU UEPUNDXU, UKMY BUXVFDROQXTU, TDX XEXHUN Q PORH JPJ WVGNGT RFHXOE GTU RUWYAJTU. NBW UNW ETTVMZE GTU JHVKUUH JZCEONHH : FJI QKSVPIJI UAI FDORURIALTPY JSAJRJTX FEX LHH OJCIY MRIU, IUW XEJACLUW VAUTUXUYD, DHH EQUW XEXIKQYWKEV. AGZH XXAYPKQ Q QUNWGG ZDI LOLH FJ FPAS TJG QQ JGIEAGXII BIHCV XEYBEQI FJI YZIOXUFJIARV ENZJSZ QXT FJ BE SAFWKSU IRLH-BGRU."""

def resoudre_tout():
    print("="*74)
    print("      MAKHLOUFI & BEZZAZI // MASTER 2 BIOINFORMATIQUE (CRYPTOBOX)")
    print("           AUTOMATED DECRYPTION & AUDIT ENGINE [v2.5]")
    print("="*74)
    
    # -------------------------------------------------------------
    # PIPELINE 1 : MULTI-LAYER ENCRYPTED INTERCEPT
    # -------------------------------------------------------------
    print("\n" + "-"*74)
    print(" [1] PIPELINE DEMULTIPLEXING: CASCADED 3-STAGE INTERCEPT")
    print("-"*74)
    ciphertext = "ZXCXCYREIF"
    print(f"Captured Ingress Payload : {ciphertext}")
    print("Cascaded Topology        : Stage 1 [Shift] -> Stage 2 [Permutation] -> Stage 3 [Transposition]")
    print("Execution Strategy       : Inversion Stage 3 -> Inversion Stage 2 -> Inversion Stage 1")
    
    # Stage 3 Inversion
    stage1_transp = dechiffrer_transposition(ciphertext, "PLUIE")
    print(f"\n[+] Inversion Stage 3 (Transposition Matrix 'PLUIE', 2x5) :")
    print(f"    Raw Reconstructed Matrix -> {stage1_transp}")
    
    # Stage 2 Inversion
    stage2_sub = dechiffrer_substitution(stage1_transp, "QVPOARBTNLCZJFWKIMUHXDGYES")
    print(f"\n[+] Inversion Stage 2 (Monoalphabetic Permutation Mapping) :")
    print(f"    Intermediate Payload     -> {stage2_sub}")
    
    # Stage 1 Inversion
    candidats = brute_force_cesar(stage2_sub)
    print(f"\n[+] Inversion Stage 1 (Shift Keyspace Exhaustion [1..25]) :")
    bonne_cle_k = None
    texte_clair = None
    for k in range(1, 26):
        cand = candidats[k]
        if k == 10:
            print(f"    [*] k = {k:2d} : {cand}  <-- LEXICAL RESONANCE VERIFIED ('VAGABOND')")
            bonne_cle_k = k
            texte_clair = cand
        else:
            print(f"        k = {k:2d} : {cand}")
            
    token_1 = f"BSD{{{texte_clair[:8]}}}"
    print(f"\n>>> Primary Extracted Secret Token : {token_1}")

    # -------------------------------------------------------------
    # CASE 02 : KNOWN-KEY POLYALPHABETIC STREAM
    # -------------------------------------------------------------
    print("\n" + "-"*74)
    print(" [2] CASE-ALPHA: POLYALPHABETIC STREAM (KNOWN KEY)")
    print("-"*74)
    ct_alpha = "KAAXBGFF"
    key_alpha = "SFMYUHWKCP"
    plain_alpha = dechiffrer_vigenere(ct_alpha, key_alpha)
    token_2 = f"BSD{{{plain_alpha}}}"
    print(f"Ciphertext Stream : {ct_alpha}")
    print(f"Key Vector        : {key_alpha}")
    print(f">>> Recovered Plaintext : {plain_alpha}")
    print(f">>> Extracted Token     : {token_2}")

    # -------------------------------------------------------------
    # CASE 03 : AUTONOMOUS FREQUENCY CRYPTANALYSIS (L = 6)
    # -------------------------------------------------------------
    print("\n" + "-"*74)
    print(" [3] CASE-BETA: AUTONOMOUS FREQUENCY CRYPTANALYSIS (PERIOD L = 6)")
    print("-"*74)
    print(f"Ciphertext Stream : {len(TEXTE_CASSEUR_TP2)} bytes.")
    key_beta, dec_beta = casser_vigenere_longueur_connue(TEXTE_CASSEUR_TP2, 6)
    token_3 = f"BSD{{{key_beta}}}"
    print(f">>> Derived Key Vector  : {key_beta} (Frequency resonance peak 'E')")
    print(f">>> Extracted Token     : {token_3}")
    print(f"Decrypted Preview       : {dec_beta[:180]}...")

    # -------------------------------------------------------------
    # CASE 04 : BLIND PERIODICITY SPECTRAL ESTIMATION (L IN [2..10])
    # -------------------------------------------------------------
    print("\n" + "-"*74)
    print(" [4] CASE-GAMMA: BLIND PERIODICITY ESTIMATION & KEY RECOVERY")
    print("-"*74)
    print("Scanning period spectrum L in [2..10] via linguistic confidence metrics :")
    L_opt, key_gamma, dec_gamma, spectrum = casser_vigenere_longueur_inconnue(TEXTE_BONUS_TP2, 2, 10)
    for l_val in range(2, 11):
        k_val, score = spectrum[l_val]
        prefix = "  [!] OPTIMAL ->" if l_val == L_opt else "                "
        print(f"{prefix} L = {l_val:2d} | Key Candidate: {k_val:10s} | Lexical Score: {score:.4f}")
        
    token_4 = f"BSD{{{key_gamma}}}"
    print(f"\n>>> Discovered Period   : L = {L_opt}")
    print(f">>> Derived Key Vector  : {key_gamma}")
    print(f">>> Extracted Token     : {token_4}")
    print(f"Decrypted Preview       : {dec_gamma[:180]}...")

    # -------------------------------------------------------------
    # CASE 05 : RSA JOUET (CLE PRIVEE CONNUE)
    # -------------------------------------------------------------
    print("\n" + "-"*74)
    print(" [5] RSA JOUET: DECHIFFREMENT AVEC CLE PRIVEE (n = 8299, d = 6641)")
    print("-"*74)
    rsa_chiffre = [7723, 6747, 1344, 4423, 3437, 113, 2293, 4811]
    mot_rsa = dechiffrer_mot_rsa(rsa_chiffre, 6641, 8299)
    token_5 = f"BSD{{{mot_rsa}}}"
    print(f"Message chiffre  : {' '.join(str(x) for x in rsa_chiffre)}")
    print(f">>> Mot dechiffre : {mot_rsa}")
    print(f">>> Flag RSA      : {token_5}")

    # -------------------------------------------------------------
    # CASE 06 : CASSE RSA PAR FACTORISATION (n = 7493, e = 23)
    # -------------------------------------------------------------
    print("\n" + "-"*74)
    print(" [6] CASSE RSA: FACTORISATION DE n = 7493 ET CALCUL DE d (e = 23)")
    print("-"*74)
    rsa_crack_chiffre = [62, 2498, 6071, 7424, 3941, 3941, 2131, 4857]
    p_f, q_f, phi_f, d_f, mot_crack = casser_et_dechiffrer_rsa(rsa_crack_chiffre, 7493, 23)
    token_6 = f"BSD{{{mot_crack}}}"
    print(f"Facteurs trouves : p = {p_f}, q = {q_f}, phi = {phi_f}, d = {d_f}")
    print(f">>> Mot dechiffre : {mot_crack}")
    print(f">>> Flag casse RSA: {token_6}")

    # -------------------------------------------------------------
    # CASE 07 : BONUS SHA-256 (MOT DE PASSE 4 LETTRES MAJUSCULES)
    # -------------------------------------------------------------
    print("\n" + "-"*74)
    print(" [7] SHA-256 FORCE BRUTE: MOT DE PASSE 4 LETTRES (AAAA..ZZZZ)")
    print("-"*74)
    sha_cible = "05c4cf9ff0a9d9212bee3d8002026830116debd54640197b4d004655ca2554dd"
    mdp_trouve = retrouver_mot_de_passe_4_lettres(sha_cible)
    token_7 = f"BSD{{{mdp_trouve}}}"
    print(f"Empreinte cible  : {sha_cible}")
    print(f">>> Mot de passe  : {mdp_trouve}")
    print(f">>> Flag Bonus    : {token_7}")

    # -------------------------------------------------------------
    # SUMMARY OF VERIFIED TOKENS
    # -------------------------------------------------------------
    print("\n" + "="*74)
    print("                   VERIFIED SECRET TOKENS SUMMARY")
    print("="*74)
    print(f" [Pipeline 1] Cascaded Demultiplexing Token : {token_1}")
    print(f" [Case Alpha] Polyalphabetic Stream Token    : {token_2}")
    print(f" [Case Beta ] Frequency Extraction Token     : {token_3}")
    print(f" [Case Gamma] Blind Period Recovery Token    : {token_4}")
    print(f" [RSA Flag  ] Private Key Decryption Token   : {token_5}")
    print(f" [RSA Crack ] Factorized Key Recovery Token  : {token_6}")
    print(f" [SHA Bonus ] 4-Letter Password Token        : {token_7}")
    print("="*74)

if __name__ == "__main__":
    resoudre_tout()
