import re
import unicodedata

from regexes import regexes


def normalizar(texto: str) -> str:
    texto = texto.lower()
    texto = unicodedata.normalize("NFKD", texto)
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    texto = re.sub(r"[^\w\s]", " ", texto)
    texto = re.sub(r"\s+", " ", texto).strip()
    return texto


def main() -> None:
    entrada = input("Digite a pergunta: ")
    texto = normalizar(entrada)
    print(f"(normalizado) {texto}\n")

    pattern = next((p for p in regexes if re.search(p, texto)), None)

    if pattern is None:
        print("Nenhum regex identificou o ativo.")
    else:
        print(f"Regex identificado: {pattern}")


if __name__ == "__main__":
    main()
