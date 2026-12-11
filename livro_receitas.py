#!/usr/bin/env python3
"""Livro de receitas salgadas: buscar por ingrediente, listar e tempo total."""
import sys

RECEITAS = [
    {"nome": "Arroz de forno", "tempo_min": 40,
     "ingredientes": ["arroz", "frango", "queijo", "milho", "tomate"]},
    {"nome": "Feijoada simples", "tempo_min": 90,
     "ingredientes": ["feijão preto", "linguiça", "bacon", "alho", "cebola"]},
    {"nome": "Macarrão alho e óleo", "tempo_min": 20,
     "ingredientes": ["macarrão", "alho", "azeite", "salsinha"]},
    {"nome": "Omelete de queijo", "tempo_min": 10,
     "ingredientes": ["ovo", "queijo", "sal", "manteiga"]},
    {"nome": "Salada de tomate", "tempo_min": 15,
     "ingredientes": ["tomate", "cebola", "azeite", "sal"]},
]


def buscar_por_ingrediente(ingrediente):
    ingrediente = ingrediente.lower()
    return [r for r in RECEITAS
            if any(ingrediente in i.lower() for i in r["ingredientes"])]


def tempo_total(receitas=None):
    return sum(r["tempo_min"] for r in (receitas or RECEITAS))


def mais_rapida():
    return min(RECEITAS, key=lambda r: r["tempo_min"])


def demo():
    print("=== Livro de Receitas Salgadas ===")
    for r in RECEITAS:
        print(f"  {r['nome']:<24} {r['tempo_min']:>3} min | {', '.join(r['ingredientes'])}")
    print("\nReceitas com queijo:")
    for r in buscar_por_ingrediente("queijo"):
        print(f"  - {r['nome']}")
    rapida = mais_rapida()
    print(f"\nMais rápida: {rapida['nome']} ({rapida['tempo_min']} min)")
    print(f"Tempo para fazer todas: {tempo_total()} minutos")


def teste():
    assert len(RECEITAS) == 5
    nomes = [r["nome"] for r in buscar_por_ingrediente("QUEIJO")]
    assert nomes == ["Arroz de forno", "Omelete de queijo"]
    assert buscar_por_ingrediente("chocolate") == []
    assert mais_rapida()["nome"] == "Omelete de queijo"
    assert tempo_total() == 175
    print("OK - todos os testes passaram")


if __name__ == "__main__":
    teste() if "--teste" in sys.argv else demo()
