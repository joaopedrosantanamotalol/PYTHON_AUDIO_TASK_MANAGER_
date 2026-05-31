import platform

from catalog.LinuxCatalog import LinuxCatalog
from catalog.WindowsCatalog import WindowsCatalog


def obter_catalogo():

    sistema = platform.system()

    if sistema == "Linux":
        return LinuxCatalog()

    if sistema == "Windows":
        return WindowsCatalog()

    raise RuntimeError(
        f"Sistema não suportado: {sistema}"
    )