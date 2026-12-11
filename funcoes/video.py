"""
Funções que identificam o vídeo e buscam seus dados públicos.

Funções
-------
extrair_video_id(url)
    Acha o ID de 11 caracteres em qualquer formato de link do YouTube.
link_do_video(video_id, segundos=None)
    Monta o link ``watch?v=`` do vídeo, opcionalmente num momento exato.
titulo_do_video(video_id)
    Busca o título pelo oEmbed do YouTube (não precisa de chave de API).
"""

import json
import re
import urllib.error
import urllib.parse
import urllib.request

from config import TIMEOUT_SEGUNDOS

# Formatos aceitos: watch?v=, youtu.be/, /shorts/, /embed/, /live/, /v/
_PADRAO_ID = re.compile(r"(?:[?&]v=|/shorts/|/embed/|/live/|/v/|youtu\.be/)([\w-]{11})")
_ID_PURO = re.compile(r"[\w-]{11}")


def extrair_video_id(url: str) -> str:
    """Extrai o ID do vídeo de um link do YouTube.

    Parâmetros
    ----------
    url : str
        Link do vídeo em qualquer formato comum (``youtube.com/watch?v=``,
        ``youtu.be/``, ``/shorts/``, ``/embed/``, ``/live/``) ou o próprio ID.

    Retorna
    -------
    str
        O ID de 11 caracteres do vídeo.

    Erros
    -----
    ValueError
        Se nenhum ID válido for encontrado no texto informado.

    Exemplos
    --------
    >>> extrair_video_id("https://youtu.be/dQw4w9WgXcQ?si=abc")
    'dQw4w9WgXcQ'
    >>> extrair_video_id("dQw4w9WgXcQ")
    'dQw4w9WgXcQ'
    """
    url = url.strip()
    if _ID_PURO.fullmatch(url):
        return url
    achado = _PADRAO_ID.search(url)
    if achado:
        return achado.group(1)
    raise ValueError(f"Não consegui achar o ID do vídeo em: {url}")


def link_do_video(video_id: str, segundos: float | None = None) -> str:
    """Monta o link do vídeo, opcionalmente apontando para um momento.

    Parâmetros
    ----------
    video_id : str
        ID de 11 caracteres do vídeo.
    segundos : float | None
        Se informado, adiciona ``&t=<segundos>s`` para abrir o vídeo nesse
        ponto. Frações de segundo são descartadas.

    Retorna
    -------
    str
        Link completo, por exemplo ``https://www.youtube.com/watch?v=ID&t=90s``.
    """
    link = f"https://www.youtube.com/watch?v={video_id}"
    if segundos is not None:
        link += f"&t={int(segundos)}s"
    return link


def titulo_do_video(video_id: str) -> str:
    """Busca o título do vídeo pelo endpoint oEmbed do YouTube.

    Parâmetros
    ----------
    video_id : str
        ID de 11 caracteres do vídeo.

    Retorna
    -------
    str
        O título do vídeo. Se a busca falhar (sem internet, vídeo privado,
        tempo esgotado), devolve o próprio ``video_id`` para o script seguir.
    """
    url = "https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote(
        link_do_video(video_id), safe=""
    )
    try:
        with urllib.request.urlopen(url, timeout=TIMEOUT_SEGUNDOS) as resposta:
            return json.load(resposta).get("title") or video_id
    except (urllib.error.URLError, TimeoutError, ValueError):
        return video_id
