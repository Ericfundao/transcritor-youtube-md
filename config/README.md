# config/

Todas as configurações do transcritor. Mude os valores aqui para ajustar o
resultado sem mexer na lógica em [`funcoes/`](../funcoes).

## `configuracoes.py`

| Atributo | Padrão | Para que serve |
|---|---|---|
| `IDIOMAS` | `["pt", "pt-BR", "en", "es"]` | Idiomas da legenda, em ordem de preferência. Em cada idioma, a legenda manual é tentada antes da automática. |
| `PARAGRAFO_MIN_SEGUNDOS` | `45` | Antes disso o parágrafo nunca é quebrado. |
| `PARAGRAFO_MAX_SEGUNDOS` | `90` | Sem fim de frase até aqui, quebra na próxima pausa da fala. |
| `PARAGRAFO_LIMITE_SEGUNDOS` | `150` | Teto absoluto do parágrafo. |
| `PAUSA_MIN_SEGUNDOS` | `0.8` | Silêncio mínimo entre trechos para contar como pausa. |
| `FIM_DE_FRASE` | `(".", "!", "?", "…")` | Caracteres que fecham uma frase. |
| `REMOVER_ANOTACOES` | `True` | Remove `[Música]`, `[Aplausos]`, `(risos)` etc. |
| `PASTA_SAIDA` | `~/Downloads` | Pasta padrão onde o `.md` é salvo (dá para trocar com `-o`). |
| `TAMANHO_MAX_NOME` | `100` | Máximo de caracteres do nome do arquivo. |
| `TIMEOUT_SEGUNDOS` | `10` | Tempo máximo das requisições HTTP feitas pelo script. |

## Exemplos de ajuste

Parágrafos mais curtos:

```python
PARAGRAFO_MIN_SEGUNDOS = 20
PARAGRAFO_MAX_SEGUNDOS = 45
```

Preferir inglês e salvar numa pasta fixa:

```python
IDIOMAS = ["en", "pt"]
PASTA_SAIDA = Path(r"C:\Notas\Videos")
```
