from shutil import which
from pathlib import Path
import shlex

def resolver_executavel(exec_cmd: str):

    # 1. é caminho direto?
    if Path(exec_cmd).exists():
        return exec_cmd

    # 2. tenta PATH
    partes = shlex.split(exec_cmd)

    if not partes:
        return None

    binario = partes[0]

    return which(binario)