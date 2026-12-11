"""
Montagem do documento Markdown.

Funções
-------
fmt_tempo(segundos)
    Formata segundos como ``MM:SS`` ou ``H:MM:SS``.
montar_markdown(titulo, transcricao, paragrafos)
    Gera o texto completo do arquivo ``.md``.
"""

from funcoes.modelos import Paragrafo, Transcricao
from funcoes.video import link_do_video


def fmt_tempo(segundos: float) -> str:
    """Formata uma duração em segundos para leitura.

    Parâmetros
    ----------
    segundos : float
        Duração ou momento do vídeo, em segundos.

    Retorna
    -------
    str
        ``MM:SS`` para menos de uma hora, ``H:MM:SS`` a partir disso.

    Exemplos
    --------
    >>> fmt_tempo(75)
    '01:15'
    >>> fmt_tempo(3725)
    '1:02:05'
    """
    total = int(segundos)
    horas, resto = divmod(total, 3600)
    minutos, segs = divmod(resto, 60)
    return f"{horas}:{minutos:02d}:{segs:02d}" if horas else f"{minutos:02d}:{segs:02d}"


def montar_markdown(titulo: str, transcricao: Transcricao, paragrafos: list[Paragrafo]) -> str:
    """Gera o conteúdo do arquivo Markdown.

    O documento tem o título, o link do vídeo, a duração, o idioma da legenda
    e um parágrafo por bloco, cada um começando com a marcação de tempo
    clicável, que abre o vídeo naquele ponto.

    Parâmetros
    ----------
    titulo : str
        Título do vídeo (vira o ``# cabeçalho``).
    transcricao : Transcricao
        Legenda baixada (usada para o link, a duração e o idioma).
    paragrafos : list[Paragrafo]
        Parágrafos já agrupados por ``agrupar_em_paragrafos``.

    Retorna
    -------
    str
        Texto Markdown completo, terminando com uma quebra de linha.
    """
    origem = "automática" if transcricao.gerada_automaticamente else "manual"
    linhas = [
        f"# {titulo}",
        "",
        f"**Vídeo:** {link_do_video(transcricao.video_id)}  ",
        f"**Duração:** {fmt_tempo(transcricao.duracao)}  ",
        f"**Legenda:** {transcricao.idioma} ({origem})",
        "",
        "## Transcrição",
        "",
    ]
    for p in paragrafos:
        link = link_do_video(transcricao.video_id, p.inicio)
        linhas += [f"**[{fmt_tempo(p.inicio)}]({link})** {p.texto}", ""]
    return "\n".join(linhas)
