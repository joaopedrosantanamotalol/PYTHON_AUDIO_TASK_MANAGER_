import platform
import subprocess
import os
import shlex
import json
from difflib import get_close_matches
from pathlib import Path
from catalog.executor_map import EXECUTORS


class AbrirApp:

    def __init__(self, catalogo, aliases):

        self.catalogo = catalogo
        self.aliases = aliases

        self.base_dir = Path(__file__).resolve().parent.parent
        self.alias_path = self.base_dir / "recog_audios" / "aliases.json"

    # -------------------------
    # salvar alias aprendido
    # -------------------------
    def salvar_alias(self, nome, chave):

        self.aliases[nome] = chave

        with open(self.alias_path, "w", encoding="utf-8") as f:
            json.dump(self.aliases, f, indent=4, ensure_ascii=False)

    # -------------------------
    # EXECUTOR PRINCIPAL
    # -------------------------
    def executar(self, exec_cmd):

        print("Executando:", exec_cmd)

        if not exec_cmd:
            return False

        sistema = platform.system()

        # WINDOWS
        if sistema == "Windows":
            os.startfile(exec_cmd)
            return True

        # LINUX — comandos especiais (flatpak, exo-open, gnome-control-center etc)
        if any(exec_cmd.startswith(x) for x in [
            "flatpak",
            "exo-open",
            "gnome-control-center",
            "xdg-open"
        ]):
            subprocess.Popen(exec_cmd, shell=True)
            return True

        # LINUX normal
        subprocess.Popen(shlex.split(exec_cmd))
        return True

    # -------------------------
    # RESOLVER COMANDO
    # -------------------------
    def abrir_app(self, nome):

        print(f"Procurando: {nome}")

        original = nome

        # 1. alias aprendido
        if nome in self.aliases:
            nome = self.aliases[nome]

        # 2. match direto no catálogo
        if nome in self.catalogo:
            exec_cmd = self.catalogo[nome]
            self.executar(exec_cmd)
            return True

        # 3. fuzzy match
        resultado = get_close_matches(
            nome,
            self.catalogo.keys(),
            n=1,
            cutoff=0.4
        )

        if resultado:

            chave = resultado[0]
            exec_cmd = self.catalogo[chave]

            print(f"Talvez você quis dizer: {chave}")
            print(f"Executando: {exec_cmd}")

            self.salvar_alias(original, chave)

            self.executar(exec_cmd)
            return True

        return False