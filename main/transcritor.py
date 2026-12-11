"""
Fluxo principal: link do YouTube -> arquivo Markdown.

Funções
-------
transcrever(url, pasta=None)
    Executa o fluxo completo para um vídeo e devolve o caminho do .md.
executar(argumentos=None)
    Ponto de entrada da linha de comando (modo interativo ou com links).
"""

import argparse
import sys
from pathlib import Path

from config import PASTA_SAIDA
from funcoes import (
    TranscricaoIndisponivel,
    agrupar_em_paragrafos,
    baixar_transcricao,
    extrair_video_id,
    montar_markdown,
    salvar_markdown,
    titulo_do_video,
)


def transcrever(url: str, pasta: Path | None = None) -> Path:
    """Transcreve um vídeo do YouTube para Markdown.

    Etapas: extrai o ID -> busca o título -> baixa a legenda -> agrupa em
    parágrafos -> monta o Markdown -> grava o arquivo.

    Parâmetros
    ----------
    url : str
        Link do vídeo (ou só o ID).
    pasta : pathlib.Path | None
        Pasta de destino. Padrão: ``config.PASTA_SAIDA``.

    Retorna
    -------
    pathlib.Path
        Caminho do arquivo ``.md`` gerado.

    Erros
    -----
    ValueError
        Link sem ID de vídeo reconhecível.
    TranscricaoIndisponivel
        O vídeo não tem legenda acessível.
    """
    video_id = extrair_video_id(url)

    print("Buscando título...")
    titulo = titulo_do_video(video_id)
    print(f"  {titulo}")

    print("Baixando transcrição...")
    transcricao = baixar_transcricao(video_id)
    origem = "automática" if transcricao.gerada_automaticamente else "manual"
    print(f"  Legenda: {transcricao.idioma} ({origem}), {len(transcricao.trechos)} trechos")

    paragrafos = agrupar_em_paragrafos(transcricao.trechos)
    conteudo = montar_markdown(titulo, transcricao, paragrafos)
    return salvar_markdown(conteudo, titulo, pasta)


def _ler_argumentos(argumentos: list[str] | None) -> argparse.Namespace:
    """Interpreta os argumentos da linha de comando."""
    parser = argparse.ArgumentParser(
        prog="transcritor",
        description="Baixa a legenda de vídeos do YouTube e salva como Markdown.",
    )
    parser.add_argument("links", nargs="*", help="um ou mais links (ou IDs) de vídeo")
    parser.add_argument(
        "-o",
        "--saida",
        type=Path,
        default=None,
        help=f"pasta de destino (padrão: {PASTA_SAIDA})",
    )
    return parser.parse_args(argumentos)


def executar(argumentos: list[str] | None = None) -> int:
    """Ponto de entrada da linha de comando.

    - Sem links: modo interativo, pede o link e espera Enter no final (bom
      para abrir com dois cliques no Windows).
    - Com links: processa cada um e termina sem pausa (bom para scripts).

    Parâmetros
    ----------
    argumentos : list[str] | None
        Argumentos da linha de comando. Padrão: ``sys.argv[1:]``.

    Retorna
    -------
    int
        ``0`` se todos os vídeos deram certo, ``1`` se algum falhou.
    """
    args = _ler_argumentos(argumentos)
    interativo = not args.links
    links = args.links

    if interativo:
        url = ""
        while not url.strip():
            url = input("Cole o link do vídeo do YouTube e dê Enter: ")
        links = [url]

    falhas = 0
    for url in links:
        try:
            caminho = transcrever(url, args.saida)
            print(f"\nPronto! Arquivo gerado: {caminho}\n")
        except (ValueError, TranscricaoIndisponivel) as erro:
            falhas += 1
            print(f"\nErro: {erro}\n", file=sys.stderr)
        except Exception as erro:  # rede, disco etc.: mostra e segue para o próximo
            falhas += 1
            print(f"\nErro inesperado ({type(erro).__name__}): {erro}\n", file=sys.stderr)

    if interativo:
        input("Aperte Enter para fechar...")
    return 1 if falhas else 0
