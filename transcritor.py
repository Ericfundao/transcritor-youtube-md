"""
Transcritor de YouTube -> Markdown (atalho de execução).

Uso:
    python transcritor.py                 # pede o link e salva em Downloads
    python transcritor.py LINK [LINK...]  # processa vários links de uma vez
    python transcritor.py LINK -o pasta   # escolhe a pasta de destino

No Windows também dá para abrir este arquivo com dois cliques.
"""

import sys

from main import executar

if __name__ == "__main__":
    sys.exit(executar())
