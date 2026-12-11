"""
Gravação do arquivo de saída.

Funções
-------
nome_arquivo(titulo)
    Transforma o título do vídeo num nome de arquivo válido no Windows/Linux/Mac.
caminho_livre(pasta, nome)
    Evita sobrescrever um arquivo que já existe, numerando o novo.
salvar_markdown(conteudo, titulo, pasta=PASTA_SAIDA)
    Grava o Markdown em UTF-8 e devolve o caminho final.
"""

import re
from pathlib import Path

from config import PASTA_SAIDA, TAMANHO_MAX_NOME

# Caracteres proibidos em nomes de arquivo no Windows + caracteres de controle.
_PROIBIDOS = re.compile(r'[\\/:*?"<>|\x00-\x1f]+')


def nome_arquivo(titulo: str) -> str:
    """Gera um nome de arquivo ``.md`` seguro a partir do título.

    Parâmetros
    ----------
    titulo : str
        Título do vídeo.

    Retorna
    -------
    str
        Nome sem caracteres proibidos, com no máximo ``TAMANHO_MAX_NOME``
        caracteres antes de ``.md``. Usa ``transcricao.md`` se sobrar vazio.

    Exemplos
    --------
    >>> nome_arquivo('Aula 1: "Introdução"?')
    'Aula 1 Introdução.md'
    """
    limpo = re.sub(r"\s+", " ", _PROIBIDOS.sub("", titulo)).strip(" .")
    return (limpo[:TAMANHO_MAX_NOME].rstrip(" .") or "transcricao") + ".md"


def caminho_livre(pasta: Path, nome: str) -> Path:
    """Devolve um caminho que ainda não existe na pasta.

    Parâmetros
    ----------
    pasta : pathlib.Path
        Pasta de destino.
    nome : str
        Nome desejado, por exemplo ``"Vídeo.md"``.

    Retorna
    -------
    pathlib.Path
        ``pasta/nome`` se estiver livre; senão ``pasta/nome (2).md``,
        ``pasta/nome (3).md`` e assim por diante.
    """
    caminho = pasta / nome
    contador = 2
    while caminho.exists():
        caminho = pasta / f"{Path(nome).stem} ({contador}){Path(nome).suffix}"
        contador += 1
    return caminho


def salvar_markdown(conteudo: str, titulo: str, pasta: Path | None = None) -> Path:
    """Grava o Markdown em disco.

    Parâmetros
    ----------
    conteudo : str
        Texto Markdown completo.
    titulo : str
        Título do vídeo, usado para nomear o arquivo.
    pasta : pathlib.Path | None
        Pasta de destino. Padrão: ``config.PASTA_SAIDA`` (Downloads). É criada
        se não existir.

    Retorna
    -------
    pathlib.Path
        Caminho do arquivo gravado.
    """
    pasta = Path(pasta or PASTA_SAIDA)
    pasta.mkdir(parents=True, exist_ok=True)
    caminho = caminho_livre(pasta, nome_arquivo(titulo))
    caminho.write_text(conteudo, encoding="utf-8")
    return caminho
