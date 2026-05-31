from pathlib import Path
import configparser
import json
import shlex

PASTAS = [
    "/usr/share/applications",
    str(Path.home() / ".local/share/applications")
]

apps = {}

for pasta in PASTAS:

    pasta = Path(pasta)

    if not pasta.exists():
        continue

    for arquivo in pasta.glob("*.desktop"):

        try:
            parser = configparser.ConfigParser(interpolation=None)
            parser.read(arquivo, encoding="utf-8")

            if "Desktop Entry" not in parser:
                continue

            nome = parser["Desktop Entry"].get("Name", "").lower().strip()
            exec_cmd = parser["Desktop Entry"].get("Exec", "").strip()

            if not nome or not exec_cmd:
                continue

            # remove placeholders
            for token in ["%u", "%U", "%f", "%F", "%i", "%c", "%k"]:
                exec_cmd = exec_cmd.replace(token, "")

            exec_cmd = " ".join(exec_cmd.split())

            partes = shlex.split(exec_cmd)
            if not partes:
                continue

            base = partes[0]

            # ❌ ignora lixo puro
            if exec_cmd in ["", "flatpak", "snap"]:
                continue

            # ✔ mantém comando COMPLETO
            apps[nome] = exec_cmd

        except Exception:
            pass

with open("catalogo_apps.json", "w", encoding="utf-8") as f:
    json.dump(apps, f, indent=4, ensure_ascii=False)

print(f"{len(apps)} aplicativos encontrados.")