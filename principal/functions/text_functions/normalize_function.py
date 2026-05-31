import re
import unicodedata

class Normalizar:

    @staticmethod
    def normalizar_texto(texto):
        texto = texto.lower()

        texto = ''.join(
            c for c in unicodedata.normalize('NFD', texto)
            if unicodedata.category(c) != 'Mn'
        )

        texto = re.sub(r'[^\w\s]', '', texto)

        return texto.strip()