# funcoes/

A lógica do transcritor, um módulo por responsabilidade. Nenhum módulo daqui
lê teclado nem imprime na tela: isso fica em [`main/`](../main), então as
funções podem ser reaproveitadas em outros scripts.

```python
from funcoes import extrair_video_id, baixar_transcricao, agrupar_em_paragrafos

transcricao = baixar_transcricao(extrair_video_id("https://youtu.be/arj7oStGLkU"))
for p in agrupar_em_paragrafos(transcricao.trechos):
    print(p.inicio, p.texto[:60])
```

## Fluxo

```
link ──► video.extrair_video_id ──► transcricao.baixar_transcricao ──► paragrafos.agrupar_em_paragrafos
                │                                                              │
                └──► video.titulo_do_video ──────────► markdown.montar_markdown ◄┘
                                                             │
                                                  arquivo.salvar_markdown ──► .md
```

## Módulos

### `modelos.py`: estruturas de dados

| Classe | Atributos |
|---|---|
| `Trecho` | `inicio: float`, `fim: float`, `texto: str`: um pedaço da legenda. |
| `Paragrafo` | `inicio: float`, `texto: str`: um parágrafo pronto. |
| `Transcricao` | `video_id`, `idioma`, `codigo_idioma`, `gerada_automaticamente: bool`, `trechos: list[Trecho]`, e a propriedade `duracao`. |

### `video.py`: dados do vídeo

| Função | Retorna | Descrição |
|---|---|---|
| `extrair_video_id(url)` | `str` | ID de 11 caracteres. Aceita `watch?v=`, `youtu.be/`, `/shorts/`, `/embed/`, `/live/` ou o ID puro. Gera `ValueError` se não achar. |
| `link_do_video(video_id, segundos=None)` | `str` | Link `watch?v=`, com `&t=Ns` se `segundos` for informado. |
| `titulo_do_video(video_id)` | `str` | Título pelo oEmbed do YouTube; se falhar, devolve o próprio ID. |

### `transcricao.py`: download da legenda

| Nome | Descrição |
|---|---|
| `TranscricaoIndisponivel` | Erro com mensagem em português: legendas desativadas, idioma inexistente, vídeo indisponível ou IP bloqueado. |
| `limpar_texto(texto)` | Converte entidades HTML, remove `[Música]` e afins, junta espaços. |
| `baixar_transcricao(video_id, idiomas=None)` | Devolve uma `Transcricao` com os trechos limpos. |

### `paragrafos.py`: agrupamento por fim de frase

| Função | Descrição |
|---|---|
| `dividir_no_fim_de_frase(texto)` | `(antes, depois)` no último `.`/`!`/`?`/`…` do texto, ou `None`. |
| `agrupar_em_paragrafos(trechos)` | Junta os trechos em `Paragrafo`s seguindo as regras de tempo do [`config`](../config). |

Regras: nunca quebra antes de `PARAGRAFO_MIN_SEGUNDOS`; depois disso quebra no
primeiro fim de frase (dividindo o trecho se a frase acabar no meio dele); sem
pontuação, quebra na próxima pausa após `PARAGRAFO_MAX_SEGUNDOS` ou à força em
`PARAGRAFO_LIMITE_SEGUNDOS`.

### `markdown.py`: documento final

| Função | Descrição |
|---|---|
| `fmt_tempo(segundos)` | `MM:SS` ou `H:MM:SS`. |
| `montar_markdown(titulo, transcricao, paragrafos)` | Texto `.md` com cabeçalho (link, duração, idioma) e um parágrafo por bloco com tempo clicável. |

### `arquivo.py`: gravação

| Função | Descrição |
|---|---|
| `nome_arquivo(titulo)` | Remove caracteres proibidos (`\ / : * ? " < > \|`) e limita o tamanho. |
| `caminho_livre(pasta, nome)` | Numera o arquivo (`Título (2).md`) se o nome já existir. |
| `salvar_markdown(conteudo, titulo, pasta=None)` | Cria a pasta, grava em UTF-8 e devolve o caminho. |

## Testes rápidos

As funções puras têm exemplos em docstring que funcionam como teste:

```bash
python -m doctest -v funcoes/video.py funcoes/paragrafos.py funcoes/markdown.py funcoes/arquivo.py
```
