"""Copie la page du catalogue (index.html de l'artifact claude.ai) vers le site GitHub
en y ajoutant les balises d'aperçu Facebook / texto.

Usage : python3 sync_depuis_artifact.py <index.html de l'artifact> [dossier img de l'artifact]
Ensuite : git add -A && git commit -m "..." && git push
"""
import os, re, shutil, sys

ICI = os.path.dirname(os.path.abspath(__file__))
U = "https://garagelegeneral-180.github.io/claraliti/"
OG = f'''<title>Claraliti 3D</title>
<meta name="description" content="Plus de 100 idées cadeaux imprimées en 3D à Sherbrooke, dès 5 $. Rabais de volume jusqu'à -20 %. Commande par texto au 819-674-5753.">
<meta property="og:type" content="website">
<meta property="og:url" content="{U}">
<meta property="og:title" content="Claraliti 3D · Idées cadeaux imprimées en 3D">
<meta property="og:description" content="Plus de 100 idées dès 5 $, rabais jusqu'à -20 %. Commande par texto au 819-674-5753.">
<meta property="og:image" content="{U}apercu.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="fr_CA">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{U}apercu.jpg">'''

src = sys.argv[1]
h = open(src, encoding="utf-8").read()
if h.count("<title>Claraliti 3D</title>") != 1:
    sys.exit("titre introuvable : page inattendue")
h = h.replace("<title>Claraliti 3D</title>", OG, 1)
open(os.path.join(ICI, "index.html"), "w", encoding="utf-8").write(h)

if len(sys.argv) > 2:
    for f in os.listdir(sys.argv[2]):
        if f.endswith(".jpg"):
            shutil.copy2(os.path.join(sys.argv[2], f), os.path.join(ICI, "img", f))

ids = re.findall(r'\{id:"([a-z0-9]+)"', h)
manque = [i for i in ids if not os.path.exists(os.path.join(ICI, "img", i + ".jpg"))]
print(len(ids), "articles ; photos manquantes :", manque or "aucune")
