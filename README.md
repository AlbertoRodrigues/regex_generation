# nl2re

Framework simples para transformar **nomes de ativos em linguagem natural em expressões regulares** usando um LLM da OpenAI, e depois identificar qual ativo é mencionado em uma pergunta do usuário.

## Estrutura

| Arquivo | Responsabilidade |
|---|---|
| `data.py` | Lista `ativos` (nomes limpos, minúsculos, sem acentos) e lista `perguntas` de exemplo. |
| `nl2re.py` | Para cada ativo em `data.ativos`, chama o LLM da OpenAI pedindo uma regex e grava tudo em `regexes.py`. |
| `regexes.py` | Gerado automaticamente. Contém a lista `regexes` (strings). |
| `check.py` | Pede uma pergunta via `input()`, normaliza (lowercase, sem acentos, sem pontuação) e verifica qual regex da lista identifica o ativo. |

## Fluxo

```
data.py ──► nl2re.py ──► regexes.py ──► check.py ◄── input do usuário
```

## Uso

1. Crie um arquivo `.env` com sua chave:
   ```
   OPENAI_API_KEY=sk-...
   ```
2. Instale as dependências:
   ```bash
   pip install openai python-dotenv
   ```
3. Gere as regexes (uma vez, ou sempre que `data.ativos` mudar):
   ```bash
   python nl2re.py
   ```
4. Consulte:
   ```bash
   python check.py
   ```
   e digite uma pergunta como `me fale sobre o privilege di`.

## Observações

- O prompt em `nl2re.py` assume que tanto o nome do ativo quanto o texto de entrada já estão normalizados (minúsculo, sem acentos, sem pontuação). A normalização do input é feita em `check.py`.
- O modelo padrão é definido pela constante `MODEL` em `nl2re.py`.
