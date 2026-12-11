# Transcritor de YouTube → Markdown

Cole o link de um vídeo do YouTube e receba a transcrição completa num arquivo
`.md`, dividida em parágrafos que terminam em fim de frase. Cada parágrafo começa
com a marcação de tempo clicável, que abre o vídeo naquele ponto.

```markdown
# Inside the Mind of a Master Procrastinator | Tim Urban | TED

**Vídeo:** https://www.youtube.com/watch?v=arj7oStGLkU
**Duração:** 13:54
**Legenda:** Portuguese (Brazil) (manual)

## Transcrição

**[00:00](https://www.youtube.com/watch?v=arj7oStGLkU&t=0s)** Na faculdade, fiz a especialização em Governo, ...

**[00:48](https://www.youtube.com/watch?v=arj7oStGLkU&t=48s)** E isso acontecia com todos os artigos. ...
```

- Não precisa de chave de API: usa as legendas públicas do vídeo.
- Escolhe o idioma pela ordem de preferência (padrão: `pt`, `pt-BR`, `en`, `es`) e,
  em cada idioma, prefere a legenda feita por uma pessoa à gerada automaticamente.
- Remove anotações como `[Música]` e `[Aplausos]`.
- Não sobrescreve arquivos: se o nome já existir, salva como `Título (2).md`.

## Instalação

Precisa do Python 3.10 ou mais novo.

```bash
git clone https://github.com/Ericfundao/transcritor-youtube-md.git
cd transcritor-youtube-md
pip install -r requirements.txt
```

## Uso

```bash
# Modo interativo: pede o link e salva na pasta Downloads
python transcritor.py

# Um ou vários links de uma vez
python transcritor.py https://youtu.be/arj7oStGLkU https://www.youtube.com/watch?v=dQw4w9WgXcQ

# Escolhendo a pasta de destino
python transcritor.py https://youtu.be/arj7oStGLkU -o C:\Notas\Videos

# Também funciona como módulo
python -m main https://youtu.be/arj7oStGLkU
```

No Windows também dá para abrir o `transcritor.py` com dois cliques.

Formatos de link aceitos: `youtube.com/watch?v=`, `youtu.be/`, `/shorts/`, `/embed/`,
`/live/` ou só o ID de 11 caracteres.

## Estrutura

```
transcritor-youtube-md/
├── transcritor.py        # atalho de execução (python transcritor.py)
├── requirements.txt
├── config/               # todas as configurações ajustáveis
│   └── configuracoes.py
├── funcoes/              # a lógica, um módulo por responsabilidade
│   ├── modelos.py        # Trecho, Paragrafo, Transcricao
│   ├── video.py          # ID, link e título do vídeo
│   ├── transcricao.py    # download e limpeza da legenda
│   ├── paragrafos.py     # agrupamento por fim de frase
│   ├── markdown.py       # montagem do .md
│   └── arquivo.py        # nome seguro e gravação
└── main/                 # fluxo principal e linha de comando
    ├── transcritor.py
    └── __main__.py       # python -m main
```

Cada pasta tem um `README.md` próprio, e cada função tem docstring com
parâmetros, retorno e erros.

## Como os parágrafos são montados

A primeira versão cortava o texto a cada 60 segundos exatos, e por isso os
parágrafos quebravam no meio das frases. Agora a regra é:

| Tempo no parágrafo | O que acontece |
|---|---|
| menos de 45 s | nunca quebra |
| a partir de 45 s | quebra no primeiro fim de frase (`.` `!` `?` `…`), mesmo no meio de um trecho da legenda |
| a partir de 90 s sem pontuação | quebra na próxima pausa da fala (legendas automáticas vêm sem pontuação) |
| 150 s | quebra de qualquer jeito |

Os tempos ficam em [`config/configuracoes.py`](config/configuracoes.py).

## Limitações

- Só funciona com vídeos que têm legenda (manual ou automática) num dos idiomas
  configurados.
- Legendas automáticas não têm pontuação; nesses casos os parágrafos são cortados
  por pausa ou pelo tempo máximo.
- O YouTube às vezes bloqueia muitas requisições seguidas do mesmo IP. Se aparecer
  esse erro, espere um pouco ou troque de rede.

## Dependências

- [youtube-transcript-api](https://github.com/jdepoix/youtube-transcript-api): baixa as legendas.

## Licença

[MIT](LICENSE)
