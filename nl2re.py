import os

from dotenv import load_dotenv
from openai import OpenAI

from data import ativos

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MODEL = "gpt-5.4-mini"

SYSTEM_PROMPT = (
    "Você é um especialista em expressões regulares. Dado o nome de um ativo financeiro, "
    "gere UMA única regex (Python, re) capaz de reconhecer o ativo em textos já normalizados "
    "(tudo minúsculo, sem acentos e sem pontuação). Assuma que tanto o nome recebido quanto o texto "
    "alvo seguem esse formato, então NÃO precisa tratar maiúsculas, acentos ou pontuação. "
    "Tolere apenas abreviações comuns e múltiplos espaços entre palavras. "
    "Responda APENAS com a regex, sem crases, sem aspas, sem explicação."
)

OUTPUT_FILE = "regexes.py"


def gerar_regex(nome_ativo: str) -> str:
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": nome_ativo},
        ],
        temperature=0,
    )
    return resp.choices[0].message.content.strip()


def main() -> None:
    regexes: list[str] = []
    for ativo in ativos:
        regex = gerar_regex(ativo)
        regexes.append(regex)
        print(f"{ativo}\n  -> {regex}\n")

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write("# Gerado automaticamente por nl2re.py\n")
        f.write("regexes = [\n")
        for ativo, pattern in zip(ativos, regexes):
            f.write(f"    # {ativo}\n")
            f.write(f"    {pattern!r},\n")
        f.write("]\n")

    print(f"\nRegexes salvas em {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
