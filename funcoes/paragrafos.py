"""
Junta os trechos da legenda em parágrafos que terminam em fim de frase.

A versão antiga cortava a cada 60 segundos exatos, e por isso os parágrafos
quebravam no meio das frases. Agora a regra é:

1. Antes de ``PARAGRAFO_MIN_SEGUNDOS``, nunca quebra.
2. Depois disso, quebra no primeiro trecho que tiver um fim de frase
   (``.``, ``!``, ``?``, ``…``), mesmo que ele esteja no meio do trecho: o
   trecho é dividido e o começo da frase seguinte abre o próximo parágrafo.
3. Depois de ``PARAGRAFO_MAX_SEGUNDOS`` sem nenhum fim de frase (comum em
   legendas automáticas, que vêm sem pontuação), quebra na próxima pausa da fala.
4. Em ``PARAGRAFO_LIMITE_SEGUNDOS`` quebra de qualquer jeito.

Funções
-------
dividir_no_fim_de_frase(texto)
    Separa um texto no último fim de frase que ele contém.
agrupar_em_paragrafos(trechos)
    Transforma a lista de trechos em parágrafos.
"""

import re

from config import (
    FIM_DE_FRASE,
    PARAGRAFO_LIMITE_SEGUNDOS,
    PARAGRAFO_MAX_SEGUNDOS,
    PARAGRAFO_MIN_SEGUNDOS,
    PAUSA_MIN_SEGUNDOS,
)
from funcoes.modelos import Paragrafo, Trecho

# Fim de frase, aceitando aspas/parênteses de fechamento logo depois
# (ex.: 'ele disse "não."' ou 'isso (de novo).').
_FECHAMENTOS = "\"')]»”’"
_FIM = re.compile(
    "[" + re.escape("".join(FIM_DE_FRASE)) + "]+[" + re.escape(_FECHAMENTOS) + r"]*(?=\s|$)"
)


def dividir_no_fim_de_frase(texto: str) -> tuple[str, str] | None:
    """Separa o texto no último fim de frase.

    Parâmetros
    ----------
    texto : str
        Texto de um trecho da legenda.

    Retorna
    -------
    tuple[str, str] | None
        ``(antes, depois)``: ``antes`` termina no fim de frase e ``depois`` é o
        que sobra (pode ser ``""`` se o texto já acaba em fim de frase).
        ``None`` se o texto não tem nenhum fim de frase.

    Exemplos
    --------
    >>> dividir_no_fim_de_frase("acabou aqui. E começa")
    ('acabou aqui.', 'E começa')
    >>> dividir_no_fim_de_frase("sem pontuação") is None
    True
    """
    ultimo = None
    for ultimo in _FIM.finditer(texto):
        pass
    if ultimo is None:
        return None
    return texto[: ultimo.end()].strip(), texto[ultimo.end():].strip()


def agrupar_em_paragrafos(trechos: list[Trecho]) -> list[Paragrafo]:
    """Junta os trechos da legenda em parágrafos legíveis.

    Parâmetros
    ----------
    trechos : list[Trecho]
        Trechos da legenda em ordem cronológica.

    Retorna
    -------
    list[Paragrafo]
        Parágrafos com o momento em que começam e o texto. Sempre que a
        legenda tem pontuação, cada parágrafo termina num fim de frase.
    """
    paragrafos: list[Paragrafo] = []
    partes: list[str] = []
    inicio = 0.0

    def fechar(novo_inicio: float) -> None:
        nonlocal partes, inicio
        if partes:
            paragrafos.append(Paragrafo(inicio=inicio, texto=" ".join(partes)))
        partes, inicio = [], novo_inicio

    for i, trecho in enumerate(trechos):
        if not partes:
            inicio = trecho.inicio
        duracao = trecho.fim - inicio
        proximo = trechos[i + 1] if i + 1 < len(trechos) else None

        # Regra 2: passou do mínimo e há um fim de frase neste trecho.
        if duracao >= PARAGRAFO_MIN_SEGUNDOS:
            divisao = dividir_no_fim_de_frase(trecho.texto)
            if divisao:
                antes, depois = divisao
                partes.append(antes)
                fechar(trecho.inicio)
                if depois:
                    partes.append(depois)
                continue

        partes.append(trecho.texto)
        if proximo is None:
            break

        # Regras 3 e 4: sem fim de frase há muito tempo.
        pausa = proximo.inicio - trecho.fim
        if (duracao >= PARAGRAFO_MAX_SEGUNDOS and pausa >= PAUSA_MIN_SEGUNDOS) or (
            duracao >= PARAGRAFO_LIMITE_SEGUNDOS
        ):
            fechar(proximo.inicio)

    fechar(0.0)
    return paragrafos
