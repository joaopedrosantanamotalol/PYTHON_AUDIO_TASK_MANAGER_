from pathlib import Path
import configparser
import shlex

class LinuxCatalog:

    def gerar_catalogo(self):

        apps = {}

        pastas = [
            Path("/usr/share/applications"),
            Path.home() / ".local/share/applications"
        ]

        for pasta in pastas:

            if not pasta.exists():
                continue

            for arquivo in pasta.glob("*.desktop"):

                try:
                    parser = configparser.ConfigParser(interpolation=None)
                    parser.read(arquivo, encoding="utf-8")

                    if "Desktop Entry" not in parser:
                        continue

                    entry = parser["Desktop Entry"]

                    nome = entry.get("Name", "").lower().strip()
                    exec_cmd = entry.get("Exec", "").strip()

                    if not nome or not exec_cmd:
                        continue

                    # 🔥 NÃO destrói comandos modernos
                    exec_cmd = exec_cmd.replace("%u", "")
                    exec_cmd = exec_cmd.replace("%U", "")
                    exec_cmd = exec_cmd.replace("%f", "")
                    exec_cmd = exec_cmd.replace("%F", "")
                    exec_cmd = exec_cmd.replace("%i", "")
                    exec_cmd = exec_cmd.replace("%c", "")
                    exec_cmd = exec_cmd.replace("%k", "")

                    exec_cmd = " ".join(exec_cmd.split())

                    # 🔥 NÃO filtra flatpak / exo-open
                    apps[nome] = exec_cmd

                except Exception:
                    continue

        return apps