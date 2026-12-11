"""
Download e limpeza da legenda do vídeo.

Classes
-------
TranscricaoIndisponivel
    Erro com mensagem amigável quando não dá para obter a legenda.

Funções
-------
limpar_texto(texto)
    Normaliza o texto de um trecho (espaços, entidades HTML, anotações).
baixar_transcricao(video_id, idiomas=IDIOMAS)
    Baixa a legenda no primeiro idioma disponível da lista.
"""

import html
import re

from youtube_transcript_api import (
    CouldNotRetrieveTranscript,
    IpBlocked,
    NoTranscriptFound,
    RequestBlocked,
    TranscriptsDisabled,
    VideoUnavailable,
    YouTubeTranscriptApi,
)

from config import IDIOMAS, REMOVER_ANOTACOES
from funcoes.modelos import Transcricao, Trecho

# Marcações como [Música], [Aplausos], [Risos], (risos)
_ANOTACAO = re.compile(r"\[[^\]]*\]|\((?:risos|música|aplausos|music|applause|laughter)\)", re.I)
_ESPACOS = re.compile(r"\s+")


class TranscricaoIndisponivel(RuntimeError):
    """O vídeo não tem legenda acessível (desativada, inexistente, bloqueada)."""


def limpar_texto(texto: str) -> str:
    """Normaliza o texto de um trecho da legenda.

    - converte entidades HTML (``&amp;`` -> ``&``);
    - remove anotações como ``[Música]``, se ``REMOVER_ANOTACOES`` estiver ligado;
    - troca quebras de linha e espaços repetidos por um espaço só.

    Parâmetros
    ----------
    texto : str
        Texto bruto vindo do YouTube.

    Retorna
    -------
    str
        Texto limpo; pode ser vazio se o trecho só tinha anotações.
    """
    texto = html.unescape(texto)
    if REMOVER_ANOTACOES:
        texto = _ANOTACAO.sub(" ", texto)
    return _ESPACOS.sub(" ", texto).strip()


def baixar_transcricao(video_id: str, idiomas: list[str] | None = None) -> Transcricao:
    """Baixa a legenda do vídeo.

    Para cada idioma da lista, em ordem, a legenda feita por uma pessoa é
    tentada antes da gerada automaticamente.

    Parâmetros
    ----------
    video_id : str
        ID de 11 caracteres do vídeo.
    idiomas : list[str] | None
        Códigos de idioma em ordem de preferência. Padrão: ``config.IDIOMAS``.

    Retorna
    -------
    Transcricao
        Legenda com os trechos limpos e os dados do idioma usado.

    Erros
    -----
    TranscricaoIndisponivel
        Se o vídeo não existir, não tiver legenda nos idiomas pedidos, tiver
        legendas desativadas ou se o YouTube bloquear a requisição.
    """
    idiomas = idiomas or IDIOMAS
    try:
        baixada = YouTubeTranscriptApi().fetch(video_id, languages=idiomas)
    except TranscriptsDisabled:
        raise TranscricaoIndisponivel("As legendas estão desativadas neste vídeo.") from None
    except NoTranscriptFound:
        raise TranscricaoIndisponivel(
            f"Não há legenda em nenhum destes idiomas: {', '.join(idiomas)}. "
            "Adicione outro idioma em config/configuracoes.py (IDIOMAS)."
        ) from None
    except VideoUnavailable:
        raise TranscricaoIndisponivel("O vídeo não existe ou está indisponível.") from None
    except (RequestBlocked, IpBlocked):
        raise TranscricaoIndisponivel(
            "O YouTube bloqueou a requisição deste IP. Tente de novo mais tarde "
            "ou de outra rede."
        ) from None
    except CouldNotRetrieveTranscript as erro:
        raise TranscricaoIndisponivel(f"Não consegui baixar a legenda: {erro.cause}") from None

    trechos = []
    for pedaco in baixada:
        texto = limpar_texto(pedaco.text)
        if texto:
            inicio = float(pedaco.start)
            trechos.append(Trecho(inicio=inicio, fim=inicio + float(pedaco.duration), texto=texto))

    if not trechos:
        raise TranscricaoIndisponivel("A legenda do vídeo está vazia.")

    return Transcricao(
        video_id=video_id,
        idioma=baixada.language,
        codigo_idioma=baixada.language_code,
        gerada_automaticamente=baixada.is_generated,
        trechos=trechos,
    )
