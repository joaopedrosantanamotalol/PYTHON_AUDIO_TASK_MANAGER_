import json

def salvar_alias(nome_falado, executavel):

    with open("aliases.json", "r", encoding="utf-8") as f:
        aliases = json.load(f)

    aliases[nome_falado] = executavel

    with open("aliases.json", "w", encoding="utf-8") as f:
        json.dump(
            aliases,
            f,
            indent=4,
            ensure_ascii=False
        ) 