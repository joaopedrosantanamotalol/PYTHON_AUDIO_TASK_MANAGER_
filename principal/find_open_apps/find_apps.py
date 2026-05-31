from difflib import get_close_matches

def procurar_app(nome, catalogo):

    if nome in catalogo:
        return catalogo[nome]

    resultado = get_close_matches(
        nome,
        catalogo.keys(),
        n=1,
        cutoff=0.4
    )

    if resultado:
        return catalogo[resultado[0]]

    return None