"""
Pacote com as funções do transcritor, separadas por responsabilidade.

Módulos
-------
modelos      Estruturas de dados (Trecho, Paragrafo, Transcricao).
video        ID, link e título do vídeo.
transcricao  Download e limpeza da legenda.
paragrafos   Agrupamento dos trechos em parágrafos por fim de frase.
markdown     Montagem do documento .md.
arquivo      Nome seguro e gravação do arquivo.
"""

from funcoes.arquivo import caminho_livre, nome_arquivo, salvar_markdown
from funcoes.markdown import fmt_tempo, montar_markdown
from funcoes.modelos import Paragrafo, Transcricao, Trecho
from funcoes.paragrafos import agrupar_em_paragrafos, dividir_no_fim_de_frase
from funcoes.transcricao import TranscricaoIndisponivel, baixar_transcricao, limpar_texto
from funcoes.video import extrair_video_id, link_do_video, titulo_do_video

__all__ = [
    "Paragrafo",
    "Transcricao",
    "TranscricaoIndisponivel",
    "Trecho",
    "agrupar_em_paragrafos",
    "baixar_transcricao",
    "caminho_livre",
    "dividir_no_fim_de_frase",
    "extrair_video_id",
    "fmt_tempo",
    "limpar_texto",
    "link_do_video",
    "montar_markdown",
    "nome_arquivo",
    "salvar_markdown",
    "titulo_do_video",
]
