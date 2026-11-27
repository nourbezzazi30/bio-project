import http.server
import json
import urllib.parse
import webbrowser
import os
import sys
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
)
import solve_all

PORT = 8000
WEB_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "web")

class CryptoBoxRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=WEB_DIR, **kwargs)

    def do_POST(self):
        url_path = urllib.parse.urlparse(self.path).path
        content_length = int(self.headers.get('Content-Length', 0))
        post_body = self.rfile.read(content_length).decode('utf-8')
        
        try:
            data = json.loads(post_body) if post_body else {}
        except json.JSONDecodeError:
            self.send_error_response("JSON invalide", 400)
            return

        response_data: Dict[str, Any] = {}
        
        try:
            if url_path == "/api/cesar":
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
                    response_data = {
                        "cle": cle,
                        "texte_dechiffre": dec,
                        "flag": f"BSD{{{cle}}}"
                    }
                else:
                    min_l = int(data.get("min_l", 2))
                    max_l = int(data.get("max_l", 10))
                    L_opt, cle_opt, dec_opt, rapport = casser_vigenere_longueur_inconnue(texte, min_l, max_l)
                    rapport_json = {str(k): {"cle": v[0], "score": round(v[1] * 100, 2)} for k, v in rapport.items()}
                    response_data = {
                        "longueur_retenue": L_opt,
                        "cle": cle_opt,
                        "texte_dechiffre": dec_opt,
                        "rapport": rapport_json,
                        "flag": f"BSD{{{cle_opt}}}"
                    }

            elif url_path == "/api/solve_challenges":
                # Exécution complète pour le binôme 34
                # 1. TP 1
                msg_tp1 = "ZXCXCYREIF"
                c3_dec = dechiffrer_transposition(msg_tp1, "PLUIE")
                c2_dec = dechiffrer_substitution(c3_dec, "QVPOARBTNLCZJFWKIMUHXDGYES")
                c1_bf = brute_force_cesar(c2_dec)
                flag_tp1 = f"BSD{{{c1_bf[10][:8]}}}"

                # 2. TP 2 - Étape 1
                vigenere_dec = dechiffrer_vigenere("KAAXBGFF", "SFMYUHWKCP")
                flag_vigenere = f"BSD{{{vigenere_dec}}}"

                # 3. TP 2 - Étape 2 (Casseur L=6)
                cle_c2, dec_c2 = casser_vigenere_longueur_connue(solve_all.TEXTE_CASSEUR_TP2, 6)
                flag_c2 = f"BSD{{{cle_c2}}}"

                # 4. TP 2 - Bonus
                L_b, cle_b, dec_b, rap_b = casser_vigenere_longueur_inconnue(solve_all.TEXTE_BONUS_TP2, 2, 10)
                flag_b = f"BSD{{{cle_b}}}"

                response_data = {
                    "tp1": {
                        "message_intercepte": msg_tp1,
                        "etape_transposition": c3_dec,
                        "etape_substitution": c2_dec,
                        "cle_k": 10,
                        "texte_clair": c1_bf[10],
                        "flag": flag_tp1,
                        "candidats_cesar": c1_bf
                    },
                    "tp2_etape1": {
                        "message_chiffre": "KAAXBGFF",
                        "cle": "SFMYUHWKCP",
                        "texte_clair": vigenere_dec,
                        "flag": flag_vigenere
                    },
                    "tp2_etape2": {
                        "longueur_cle": 6,
                        "cle_trouvee": cle_c2,
                        "flag": flag_c2,
                        "apercu": dec_c2[:300] + "..."
                    },
                    "tp2_bonus": {
                        "longueur_retenue": L_b,
                        "cle_trouvee": cle_b,
                        "flag": flag_b,
                        "apercu": dec_b[:300] + "...",
                        "rapport": {str(k): {"cle": v[0], "score": round(v[1] * 100, 2)} for k, v in rap_b.items()}
                    }
                }
            else:
                self.send_error_response("Point d'accès API non trouvé", 404)
                return

            self.send_json_response(response_data)

        except Exception as e:
            self.send_error_response(str(e), 500)

    def send_json_response(self, data: Any, status: int = 200):
        body = json.dumps(data, ensure_ascii=False).encode('utf-8')
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def send_error_response(self, message: str, status: int = 400):
        self.send_json_response({"error": message}, status)

def demarrer_serveur_web(port=PORT, open_browser=True):
    os.makedirs(WEB_DIR, exist_ok=True)
    server_address = ('127.0.0.1', port)
    
    # Trouver un port libre si déjà utilisé
    import socket
    while True:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            if s.connect_ex(('127.0.0.1', port)) != 0:
                break
            port += 1
            
    server_address = ('127.0.0.1', port)
    httpd = http.server.HTTPServer(server_address, CryptoBoxRequestHandler)
    url = f"http://localhost:{port}"
    print(f"\n" + "="*60)
    print(f" [★] Serveur Web CryptoBox démarré avec succès !")
    print(f" [★] Interface disponible sur : {url}")
    print(f" [★] Appuyez sur Ctrl+C dans le terminal pour arrêter.")
    print("="*60 + "\n")
    
    if open_browser:
        webbrowser.open(url)
        
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nArrêt du serveur Web CryptoBox.")
        httpd.server_close()

if __name__ == "__main__":
    demarrer_serveur_web()
