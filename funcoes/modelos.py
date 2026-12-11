"""
Estruturas de dados usadas pelo transcritor.

Classes
-------
Trecho
    Um pedaço da legenda, como vem do YouTube.
Paragrafo
    Um parágrafo já montado, pronto para virar Markdown.
Transcricao
    A legenda completa de um vídeo, com os dados do idioma usado.
"""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Trecho:
    """Um pedaço da legenda do YouTube.

    Atributos
    ---------
    inicio : float
        Momento, em segundos, em que o trecho começa no vídeo.
    fim : float
        Momento, em segundos, em que o trecho termina (``inicio + duração``).
    texto : str
        Texto falado no trecho, já limpo (sem quebras de linha nem espaços
        repetidos).
    """

    inicio: float
    fim: float
    texto: str


@dataclass(frozen=True)
class Paragrafo:
    """Um parágrafo da transcrição final.

    Atributos
    ---------
    inicio : float
        Momento, em segundos, em que o parágrafo começa. Vira o link com
        marcação de tempo no Markdown.
    texto : str
        Texto completo do parágrafo.
    """

    inicio: float
    texto: str


@dataclass
class Transcricao:
    """Legenda completa de um vídeo.

    Atributos
    ---------
    video_id : str
        ID de 11 caracteres do vídeo no YouTube.
    idioma : str
        Nome do idioma da legenda (ex.: ``"Portuguese (Brazil)"``).
    codigo_idioma : str
        Código do idioma (ex.: ``"pt-BR"``).
    gerada_automaticamente : bool
        ``True`` se a legenda foi criada pelo reconhecimento de voz do YouTube
        (normalmente sem pontuação), ``False`` se foi feita por uma pessoa.
    trechos : list[Trecho]
        Trechos da legenda em ordem cronológica.
    """

    video_id: str
    idioma: str
    codigo_idioma: str
    gerada_automaticamente: bool
    trechos: list[Trecho] = field(default_factory=list)

    @property
    def duracao(self) -> float:
        """Duração aproximada do vídeo, em segundos (fim do último trecho)."""
        return self.trechos[-1].fim if self.trechos else 0.0
