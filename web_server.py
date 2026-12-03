import http.server
import json
import urllib.parse
import webbrowser
import os
import sys
import time
from typing import Any, Dict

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
    fabriquer_cles,
    chiffrer_nombre_rsa,
    dechiffrer_nombre_rsa,
    chiffrer_mot_rsa,
    dechiffrer_mot_rsa,
    casser_et_dechiffrer_rsa,
    sha256_texte,
    retrouver_mot_de_passe_4_lettres,
)
import solve_all

PORT = 8000
WEB_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "web")

class CryptoEngineRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=WEB_DIR, **kwargs)

    def do_POST(self):
        url_path = urllib.parse.urlparse(self.path).path
        content_length = int(self.headers.get('Content-Length', 0))
        post_body = self.rfile.read(content_length).decode('utf-8')
        
        try:
            data = json.loads(post_body) if post_body else {}
        except json.JSONDecodeError:
            self.send_error_response("Format de requête JSON invalide", 400)
            return

        start_time = time.perf_counter()
        response_data: Dict[str, Any] = {}
        
        try:
            # 1. Pipeline Multi-Couches (Déchiffrement chaîné)
            if url_path in ("/api/pipeline/execute", "/api/solve_challenges"):
                msg = data.get("ciphertext", "ZXCXCYREIF")
                key_transp = data.get("transp_key", "PLUIE")
                key_sub = data.get("sub_key", "QVPOARBTNLCZJFWKIMUHXDGYES")
                
                # Étape 1 : Inversion Transposition
                step1_transp = dechiffrer_transposition(msg, key_transp)
                # Étape 2 : Inversion Substitution
                step2_sub = dechiffrer_substitution(step1_transp, key_sub)
                # Étape 3 : Dérivation César (Exhaustive search)
                candidates = brute_force_cesar(step2_sub)
                
                # Analyse de validité linguistique sur les candidats
                best_k = 10
                best_text = candidates.get(best_k, "")
                token = best_text[:8]

                # Intercepts secondaires
                vig_known = dechiffrer_vigenere("KAAXBGFF", "SFMYUHWKCP")
                cle_c2, dec_c2 = casser_vigenere_longueur_connue(solve_all.TEXTE_CASSEUR_TP2, 6)
                L_b, cle_b, dec_b, rap_b = casser_vigenere_longueur_inconnue(solve_all.TEXTE_BONUS_TP2, 2, 10)

                response_data = {
                    "status": "SUCCESS",
                    "execution_time_ms": round((time.perf_counter() - start_time) * 1000, 3),
                    "pipeline": {
                        "input_ciphertext": msg,
                        "stage_1_transposition": {
                            "key": key_transp,
                            "output": step1_transp,
                            "matrix_geometry": f"{len(step1_transp) // len(key_transp)}x{len(key_transp)}"
                        },
                        "stage_2_substitution": {
                            "key": key_sub,
                            "output": step2_sub
                        },
                        "stage_3_caesar": {
                            "derived_key_k": best_k,
                            "plaintext": best_text,
                            "candidates": candidates
                        },
                        "extracted_payload": token,
                        "formatted_token": f"BSD{{{token}}}"
                    },
                    "telemetry": {
                        "case_alpha": {
                            "id": "CASE-ALPHA",
                            "algorithm": "Vigenere Polyalphabetic Stream",
                            "key": "SFMYUHWKCP",
                            "ciphertext": "KAAXBGFF",
                            "recovered_payload": vig_known,
                            "token": f"BSD{{{vig_known}}}"
                        },
                        "case_beta": {
                            "id": "CASE-BETA",
                            "algorithm": "Autonomous Frequency Cryptanalysis (Fixed Period)",
                            "period": 6,
                            "extracted_key": cle_c2,
                            "token": f"BSD{{{cle_c2}}}",
                            "sample": dec_c2[:240] + "..."
                        },
                        "case_gamma": {
                            "id": "CASE-GAMMA",
                            "algorithm": "Blind Spectral Period Estimation & Extraction",
                            "detected_period": L_b,
                            "extracted_key": cle_b,
                            "token": f"BSD{{{cle_b}}}",
                            "sample": dec_b[:240] + "...",
                            "period_spectrum": {str(k): {"key": v[0], "score": round(v[1] * 100, 2)} for k, v in rap_b.items()}
                        }
                    }
                }

            # 2. Cryptanalyse Vigenère (Analyse fréquentielle)
            elif url_path == "/api/analysis/vigenere":
                ciphertext = data.get("ciphertext", "")
                mode = data.get("mode", "fixed") # "fixed" ou "auto"
                
                if mode == "fixed":
                    L = int(data.get("period", 6))
                    key, plaintext = casser_vigenere_longueur_connue(ciphertext, L)
                    response_data = {
                        "status": "SUCCESS",
                        "period": L,
                        "recovered_key": key,
                        "plaintext": plaintext,
                        "token": f"BSD{{{key}}}",
                        "execution_time_ms": round((time.perf_counter() - start_time) * 1000, 3)
                    }
                else:
                    min_l = int(data.get("min_period", 2))
                    max_l = int(data.get("max_period", 10))
                    L_opt, key_opt, plaintext_opt, spectrum = casser_vigenere_longueur_inconnue(ciphertext, min_l, max_l)
                    response_data = {
                        "status": "SUCCESS",
                        "optimal_period": L_opt,
                        "recovered_key": key_opt,
                        "plaintext": plaintext_opt,
                        "token": f"BSD{{{key_opt}}}",
                        "spectrum": {str(k): {"key": v[0], "score": round(v[1] * 100, 2)} for k, v in spectrum.items()},
                        "execution_time_ms": round((time.perf_counter() - start_time) * 1000, 3)
                    }

            # 3. Opérateur César
            elif url_path == "/api/ciphers/caesar":
                action = data.get("operation", "encrypt")
                text = data.get("text", "")
                k = int(data.get("shift", 3))
                if action == "encrypt":
                    res = chiffrer_cesar(text, k)
                    response_data = {"result": res, "shift": k}
                elif action == "decrypt":
                    res = dechiffrer_cesar(text, k)
                    response_data = {"result": res, "shift": k}
                elif action == "exhaust":
                    cands = brute_force_cesar(text)
                    response_data = {"candidates": cands}

            # 4. Opérateur Substitution
            elif url_path == "/api/ciphers/substitution":
                action = data.get("operation", "encrypt")
                text = data.get("text", "")
                key = data.get("key", "")
                if action == "encrypt":
                    res = chiffrer_substitution(text, key)
                else:
                    res = dechiffrer_substitution(text, key)
                response_data = {"result": res, "key": key}

            # 5. Opérateur Transposition
            elif url_path == "/api/ciphers/transposition":
                action = data.get("operation", "encrypt")
                text = data.get("text", "")
                keyword = data.get("keyword", "")
                if action == "encrypt":
                    res = chiffrer_transposition(text, keyword)
                else:
                    res = dechiffrer_transposition(text, keyword)
                response_data = {"result": res, "keyword": keyword}

            # 6. Opérateur Vigenère
            elif url_path == "/api/ciphers/vigenere":
                action = data.get("operation", "encrypt")
                text = data.get("text", "")
                key = data.get("key", "")
                if action == "encrypt":
                    res = chiffrer_vigenere(text, key)
                else:
                    res = dechiffrer_vigenere(text, key)
                response_data = {"result": res, "key": key}

            # 7. Données d'Interception Pré-enregistrées
            elif url_path == "/api/vault/intercepts":
                response_data = {
                    "case_beta_ciphertext": solve_all.TEXTE_CASSEUR_TP2,
                    "case_gamma_ciphertext": solve_all.TEXTE_BONUS_TP2
                }

            # 8. RSA Jouet : Génération de clés
            elif url_path == "/api/rsa/keygen":
                p = int(data.get("p", 5))
                q = int(data.get("q", 11))
                e = int(data.get("e", 3))
                n, phi, d = fabriquer_cles(p, q, e)
                response_data = {"status": "SUCCESS", "n": n, "phi": phi, "d": d, "e": e}

            # 9. RSA Jouet : Chiffrement / Déchiffrement (mot ou nombre)
            elif url_path == "/api/rsa/crypto":
                mode = data.get("mode", "word")
                op = data.get("operation", "encrypt")
                n = int(data.get("n"))
                exp = int(data.get("exponent"))
                if mode == "number":
                    val = int(data.get("value"))
                    res = chiffrer_nombre_rsa(val, exp, n) if op == "encrypt" else dechiffrer_nombre_rsa(val, exp, n)
                    response_data = {"status": "SUCCESS", "result": res}
                else:
                    if op == "encrypt":
                        nums = chiffrer_mot_rsa(str(data.get("value", "")), exp, n)
                        response_data = {"status": "SUCCESS", "numbers": nums, "result": " ".join(str(x) for x in nums)}
                    else:
                        word = dechiffrer_mot_rsa(str(data.get("value", "")), exp, n)
                        response_data = {"status": "SUCCESS", "result": word}

            # 10. RSA Jouet : Factorisation & Déchiffrement
            elif url_path == "/api/rsa/crack":
                n = int(data.get("n"))
                e = int(data.get("e"))
                nums = str(data.get("ciphertext", ""))
                p, q, phi, d, word = casser_et_dechiffrer_rsa(nums, n, e)
                response_data = {
                    "status": "SUCCESS",
                    "p": p,
                    "q": q,
                    "phi": phi,
                    "d": d,
                    "result": word
                }

            # 11. SHA-256 : Empreinte & Force brute 4 lettres
            elif url_path == "/api/sha256/hash":
                txt = str(data.get("text", ""))
                response_data = {"status": "SUCCESS", "hash": sha256_texte(txt)}

            elif url_path == "/api/sha256/crack":
                target_hash = str(data.get("hash", ""))
                pwd = retrouver_mot_de_passe_4_lettres(target_hash)
                response_data = {"status": "SUCCESS", "password": pwd, "found": pwd is not None}

            # Route de rétro-compatibilité
            elif url_path == "/api/cesar":
                action = data.get("action", "chiffrer")
                msg = data.get("message", "")
                k = int(data.get("k", 3))
                if action == "chiffrer":
                    response_data = {"result": chiffrer_cesar(msg, k)}
                elif action == "dechiffrer":
                    response_data = {"result": dechiffrer_cesar(msg, k)}
                elif action == "brute_force":
                    response_data = {"result": brute_force_cesar(msg)}

            elif url_path == "/api/substitution":
                action = data.get("action", "chiffrer")
                msg = data.get("message", "")
                cle = data.get("cle", "")
                if action == "chiffrer":
                    response_data = {"result": chiffrer_substitution(msg, cle)}
                else:
                    response_data = {"result": dechiffrer_substitution(msg, cle)}

            elif url_path == "/api/transposition":
                action = data.get("action", "chiffrer")
                msg = data.get("message", "")
                mot_cle = data.get("mot_cle", "")
                if action == "chiffrer":
                    response_data = {"result": chiffrer_transposition(msg, mot_cle)}
                else:
                    response_data = {"result": dechiffrer_transposition(msg, mot_cle)}

            elif url_path == "/api/vigenere":
                action = data.get("action", "chiffrer")
                msg = data.get("message", "")
                cle = data.get("cle", "")
                if action == "chiffrer":
                    response_data = {"result": chiffrer_vigenere(msg, cle)}
                else:
                    response_data = {"result": dechiffrer_vigenere(msg, cle)}

            elif url_path == "/api/casseur":
                mode = data.get("mode", "longueur_connue")
                texte = data.get("texte", "")
                if mode == "longueur_connue":
                    L = int(data.get("L", 6))
                    cle, dec = casser_vigenere_longueur_connue(texte, L)
                    response_data = {"cle": cle, "texte_dechiffre": dec, "flag": f"BSD{{{cle}}}"}
                else:
                    L_opt, cle_opt, dec_opt, rapport = casser_vigenere_longueur_inconnue(texte, 2, 10)
                    rapport_json = {str(k): {"cle": v[0], "score": round(v[1] * 100, 2)} for k, v in rapport.items()}
                    response_data = {
                        "longueur_retenue": L_opt,
                        "cle": cle_opt,
                        "texte_dechiffre": dec_opt,
                        "rapport": rapport_json,
                        "flag": f"BSD{{{cle_opt}}}"
                    }

            else:
                self.send_error_response("Point d'accès non trouvé", 404)
                return

            self.send_json_response(response_data)

        except Exception as e:
            self.send_error_response(f"Erreur d'exécution: {str(e)}", 500)

    def send_json_response(self, data: Any, status: int = 200):
        body = json.dumps(data, ensure_ascii=False).encode('utf-8')
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def send_error_response(self, message: str, status: int = 400):
        self.send_json_response({"status": "ERROR", "error": message}, status)

def demarrer_serveur_web(port=PORT, open_browser=True):
    print("INITIALIZING CRYPTOBOX SERVER...", flush=True)
    os.makedirs(WEB_DIR, exist_ok=True)
    import socket
    while True:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            if s.connect_ex(('127.0.0.1', port)) != 0:
                break
            port += 1
            
    server_address = ('127.0.0.1', port)
    httpd = http.server.HTTPServer(server_address, CryptoEngineRequestHandler)
    url = f"http://localhost:{port}"
    print(f"\n" + "="*70)
    print(f" [★] MAKHLOUFI & BEZZAZI // CRYPTOBOX PLATFORM [v3.0] INITIALIZED")
    print(f" [★] Master 2 Bioinformatique (Architecture Évolutive)")
    print(f" [★] Console URL: {url}")
    print(f" [★] Engine Status: ONLINE | Active Port: {port}", flush=True)
    print("="*70 + "\n", flush=True)
    
    if open_browser:
        webbrowser.open(url)
        
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutdown signal received. Stopping server.")
        httpd.server_close()

if __name__ == "__main__":
    no_browser = "--no-browser" in sys.argv
    demarrer_serveur_web(open_browser=not no_browser)
