"""Inscrit le relais K0BR4 comme serveur par défaut de RustDesk.

Lit K_HOST (serveur ID, ex. assistance.kobr4.com) et K_KEY (clé publique du
relais, 44 caractères en base64) dans l'environnement, puis remplace les deux
constantes de libs/hbb_common/src/config.rs. Sans réglage dans l'application,
RustDesk utilise alors ce relais et cette clé. N'affiche jamais la clé.
"""
import os
import re
import sys

host = os.environ.get("K_HOST", "").strip()
key = os.environ.get("K_KEY", "").strip()
if not re.fullmatch(r"[A-Za-z0-9.-]+", host):
    sys.exit("K_HOST absent ou invalide")
if not re.fullmatch(r"[A-Za-z0-9+/]{43}=", key):
    sys.exit("K_KEY absente ou invalide (44 caractères base64 attendus)")

path = "libs/hbb_common/src/config.rs"
src = open(path, encoding="utf-8").read()
servers = 'pub const RENDEZVOUS_SERVERS: &[&str] = &["rs-ny.rustdesk.com"];'
pub_key = re.compile(r'pub const RS_PUB_KEY: &str = "[^"]*";')
if src.count(servers) != 1 or len(pub_key.findall(src)) != 1:
    sys.exit("config.rs ne contient plus les constantes attendues")
src = src.replace(servers, f'pub const RENDEZVOUS_SERVERS: &[&str] = &["{host}"];')
src = pub_key.sub(lambda _: f'pub const RS_PUB_KEY: &str = "{key}";', src)
open(path, "w", encoding="utf-8").write(src)
print(f"Relais inscrit : {host} (clé de {len(key)} caractères)")
