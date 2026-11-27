import json
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

BASE_DIR = Path(__file__).resolve().parent
ARQUIVO_SAIDA = BASE_DIR / "ofertas.json"
ARQUIVO_ENTRADA = BASE_DIR / "novas_ofertas.json"

CATEGORIAS_VALIDAS = {
    "Romance",
    "Suspense",
    "Literatura brasileira",
    "Fantasia e YA",
    "Mangá",
}

GOSTOS = [
    "ali hazelwood", "emily henry", "colleen hoover", "carina rissi", "elena armas",
    "freida mcfadden", "raphael montes", "karin slaughter",
    "clarice lispector",
    "v. e. schwab", "ve schwab", "tahereh mafi", "mary e. pearson",
    "lauren roberts", "adam silvera",
    "chainsaw man", "battle royale", "tatsuki fujimoto", "koushun takami",
]


def chave_item(item: dict) -> str:
    return f"{item.get('t', '').strip().lower()}__{item.get('a', '').strip().lower()}"


def verificar_lista(item: dict) -> bool:
    alvo = f"{item.get('t', '')} {item.get('a', '')}".lower()
    return any(gosto in alvo for gosto in GOSTOS)


def carregar_json(caminho: Path) -> dict | None:
    if not caminho.exists():
        return None
    with caminho.open("r", encoding="utf-8") as f:
        return json.load(f)


def atualizar_ofertas() -> None:
    entrada = carregar_json(ARQUIVO_ENTRADA)
    if not entrada or not isinstance(entrada.get("itens"), list):
        raise ValueError("Arquivo 'novas_ofertas.json' ausente ou inválido.")

    anterior = carregar_json(ARQUIVO_SAIDA)
    mapa_anterior = {}
    if anterior and isinstance(anterior.get("itens"), list):
        for ant in anterior["itens"]:
            mapa_anterior[chave_item(ant)] = float(ant["p"])

    itens_validados = []
    for raw in entrada["itens"]:
        titulo = str(raw["t"]).strip()
        autor = str(raw["a"]).strip()
        categoria = str(raw["c"]).strip()
        preco_atual = round(float(raw["p"]), 2)
        preco_original = round(float(raw["o"]), 2)

        if categoria not in CATEGORIAS_VALIDAS:
            raise ValueError(f"Categoria inválida em '{titulo}': {categoria}")
        if preco_atual <= 0 or preco_original <= preco_atual:
            raise ValueError(f"Preços inválidos ou sem desconto real em '{titulo}'")

        chave = f"{titulo.lower()}__{autor.lower()}"
        preco_antigo = mapa_anterior.get(chave)
        eh_novo = (preco_antigo is None) or (preco_atual < preco_antigo)

        itens_validados.append({
            "t": titulo,
            "a": autor,
            "c": categoria,
            "p": preco_atual,
            "o": preco_original,
            "n": eh_novo,
            "w": verificar_lista({"t": titulo, "a": autor}),
        })

    if not (15 <= len(itens_validados) <= 30):
        raise ValueError(f"Quantidade fora da faixa (15-30): {len(itens_validados)} itens.")

    tz_br = ZoneInfo("America/Fortaleza")
    saida = {
        "atualizadoEm": datetime.now(tz_br).isoformat(timespec="seconds"),
        "itens": itens_validados,
    }

    with ARQUIVO_SAIDA.open("w", encoding="utf-8") as f:
        json.dump(saida, f, ensure_ascii=False, indent=2)

    print(f"ofertas.json atualizado com {len(itens_validados)} itens.")


if __name__ == "__main__":
    atualizar_ofertas()
