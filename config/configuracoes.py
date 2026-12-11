"""
Configurações do Transcritor de YouTube -> Markdown.

Todas as constantes que mudam o comportamento do script ficam aqui, para que
você ajuste o resultado sem precisar mexer na lógica em ``funcoes/``.

Atributos
---------
IDIOMAS : list[str]
    Códigos de idioma das legendas, em ordem de preferência. Para cada idioma,
    a legenda criada manualmente é tentada antes da gerada automaticamente.
PARAGRAFO_MIN_SEGUNDOS : int
    Duração mínima de um parágrafo. Antes disso, o texto nunca é quebrado.
PARAGRAFO_MAX_SEGUNDOS : int
    A partir desta duração, se ainda não apareceu um fim de frase, o parágrafo
    passa a ser quebrado na próxima pausa da fala (útil para legendas
    automáticas, que costumam vir sem pontuação).
PARAGRAFO_LIMITE_SEGUNDOS : int
    Teto absoluto: o parágrafo é quebrado aqui mesmo sem fim de frase nem pausa.
PAUSA_MIN_SEGUNDOS : float
    Silêncio mínimo entre dois trechos para ser considerado uma pausa natural.
FIM_DE_FRASE : tuple[str, ...]
    Caracteres que indicam o fim de uma frase.
REMOVER_ANOTACOES : bool
    Se ``True``, remove marcações como ``[Música]`` e ``[Aplausos]``.
PASTA_SAIDA : pathlib.Path
    Pasta onde o arquivo ``.md`` é salvo (padrão: Downloads do usuário).
TAMANHO_MAX_NOME : int
    Número máximo de caracteres do nome do arquivo gerado (sem a extensão).
TIMEOUT_SEGUNDOS : int
    Tempo máximo de espera nas requisições HTTP feitas diretamente pelo script.
"""

from pathlib import Path

# --- Legendas ---------------------------------------------------------------
IDIOMAS: list[str] = ["pt", "pt-BR", "en", "es"]

# --- Montagem dos parágrafos -----------------------------------------------
PARAGRAFO_MIN_SEGUNDOS: int = 45
PARAGRAFO_MAX_SEGUNDOS: int = 90
PARAGRAFO_LIMITE_SEGUNDOS: int = 150
PAUSA_MIN_SEGUNDOS: float = 0.8
FIM_DE_FRASE: tuple[str, ...] = (".", "!", "?", "…")
REMOVER_ANOTACOES: bool = True

# --- Arquivo de saída -------------------------------------------------------
PASTA_SAIDA: Path = Path.home() / "Downloads"
TAMANHO_MAX_NOME: int = 100

# --- Rede -------------------------------------------------------------------
TIMEOUT_SEGUNDOS: int = 10
