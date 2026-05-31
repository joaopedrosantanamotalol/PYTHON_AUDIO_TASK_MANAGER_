from pathlib import Path
import os


class WindowsCatalog:

    def gerar_catalogo(self):

        apps = {}

        diretorios = [
            Path(r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs")
        ]

        appdata = os.getenv("APPDATA")

        if appdata:
            diretorios.append(
                Path(appdata) /
                "Microsoft/Windows/Start Menu/Programs"
            )

        for pasta in diretorios:

            if not pasta.exists():
                continue

            for arquivo in pasta.rglob("*.lnk"):

                nome = arquivo.stem.lower().strip()

                apps[nome] = str(arquivo)

        return apps