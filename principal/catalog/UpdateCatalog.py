from pathlib import Path
from catalog.CatalogFactory import obter_catalogo
import json

BASE_DIR = Path(__file__).resolve().parent

catalogo = obter_catalogo().gerar_catalogo()

arquivo_saida = (
    BASE_DIR /
    "recog_audios" /
    "catalogo_apps.json"
)

with open(
    arquivo_saida,
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        catalogo,
        f,
        indent=4,
        ensure_ascii=False
    )

print(f"{len(catalogo)} aplicativos encontrados")
print(f"Salvo em: {arquivo_saida}")