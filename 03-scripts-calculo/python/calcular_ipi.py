#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Implementação de referência do Índice de Preservação Institucional (IPI).
Obra: A Tirania Constitucional (2026) — Erigutemberg Meneses.
Licença: CC BY 4.0
Status: PROPOSTA METODOLÓGICA EM DESENVOLVIMENTO. Não validada empiricamente.
"""

PESOS = {
    "D1": 0.25,  # Independência judicial
    "D2": 0.20,  # Independência dos órgãos de controle
    "D3": 0.20,  # Liberdade de expressão e de imprensa
    "D4": 0.20,  # Integridade eleitoral
    "D5": 0.15,  # Participação política e sociedade civil
}

FAIXAS = [
    (4.0, "Preservação institucional muito comprometida"),
    (6.0, "Preservação institucional fragilizada"),
    (8.0, "Preservação institucional intermediária"),
    (float("inf"), "Preservação institucional relativamente elevada"),
]


def classificar_ipi(ipi: float) -> str:
    for limite, classificacao in FAIXAS:
        if ipi < limite:
            return classificacao
    return FAIXAS[-1][1]


def calcular_ipi(d1, d2, d3, d4, d5):
    """
    Calcula o IPI agregado.
    Retorna status 'NAO_CALCULAVEL' se qualquer dimensão estiver ausente (None).
    """
    dimensoes = {"D1": d1, "D2": d2, "D3": d3, "D4": d4, "D5": d5}

    ausentes = [k for k, v in dimensoes.items() if v is None]
    if ausentes:
        return {
            "ipi": None,
            "classificacao": None,
            "status": "NAO_CALCULAVEL",
            "dimensoes": dimensoes,
            "dimensoes_ausentes": ausentes,
        }

    for nome, valor in dimensoes.items():
        if not isinstance(valor, (int, float)) or not 0 <= valor <= 10:
            raise ValueError(f"{nome} deve ser numérico e estar entre 0 e 10.")

    ipi = round(sum(dimensoes[k] * PESOS[k] for k in PESOS), 4)
    return {
        "ipi": ipi,
        "classificacao": classificar_ipi(ipi),
        "status": "CALCULADO",
        "dimensoes": dimensoes,
        "dimensoes_ausentes": [],
    }


if __name__ == "__main__":
    # Exemplo ilustrativo — NÃO representa avaliação de país ou período real
    resultado = calcular_ipi(8, 7, 6, 8, 5)
    print("Resultado ilustrativo:")
    print(f"  IPI: {resultado['ipi']}")
    print(f"  Classificação: {resultado['classificacao']}")
    print(f"  Status: {resultado['status']}")
