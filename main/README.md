# main/

O fluxo principal e a linha de comando. Junta as funções de
[`funcoes/`](../funcoes) na ordem certa e cuida da conversa com o usuário
(pedir o link, mostrar o progresso, mostrar erros).

## Como rodar

```bash
python -m main                       # interativo
python -m main LINK [LINK...]        # vários links
python -m main LINK -o pasta         # outra pasta de destino
```

ou pelo atalho na raiz: `python transcritor.py`, que aceita os mesmos argumentos.

| Argumento | Descrição |
|---|---|
| `links` | Zero ou mais links (ou IDs). Sem nenhum, entra no modo interativo. |
| `-o`, `--saida` | Pasta de destino. Padrão: `PASTA_SAIDA` do [`config`](../config). |

## `transcritor.py`

| Função | Retorna | Descrição |
|---|---|---|
| `transcrever(url, pasta=None)` | `Path` | Fluxo completo de um vídeo: ID → título → legenda → parágrafos → Markdown → arquivo. Gera `ValueError` (link inválido) ou `TranscricaoIndisponivel` (sem legenda). |
| `executar(argumentos=None)` | `int` | Ponto de entrada da linha de comando. Processa cada link, mostra os erros sem parar os demais e devolve `0` (tudo certo) ou `1` (algum falhou). No modo interativo, espera Enter antes de fechar a janela. |

## `__main__.py`

Permite `python -m main`; só chama `executar()` e devolve o código de saída.

## Usando em outro script

```python
from main import transcrever

caminho = transcrever("https://youtu.be/arj7oStGLkU")
print(caminho.read_text(encoding="utf-8")[:500])
```
