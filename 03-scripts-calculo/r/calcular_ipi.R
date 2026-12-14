#!/usr/bin/env Rscript
# -*- coding: utf-8 -*-
# Implementação de referência do Índice de Preservação Institucional (IPI).
# Obra: A Tirania Constitucional (2026) — Erigutemberg Meneses.
# Licença: CC BY 4.0
# Status: PROPOSTA METODOLÓGICA EM DESENVOLVIMENTO. Não validada empiricamente.

pesos <- c(D1 = 0.25, D2 = 0.20, D3 = 0.20, D4 = 0.20, D5 = 0.15)

classificar_ipi <- function(ipi) {
  if (is.na(ipi)) return(NA_character_)
  if (ipi < 4) return("Preservação institucional muito comprometida")
  if (ipi < 6) return("Preservação institucional fragilizada")
  if (ipi < 8) return("Preservação institucional intermediária")
  return("Preservação institucional relativamente elevada")
}

calcular_ipi <- function(d1, d2, d3, d4, d5) {
  dimensoes <- c(D1 = d1, D2 = d2, D3 = d3, D4 = d4, D5 = d5)

  if (any(is.na(dimensoes))) {
    return(list(
      ipi = NA_real_,
      classificacao = NA_character_,
      status = "NAO_CALCULAVEL",
      dimensoes = dimensoes,
      dimensoes_ausentes = names(dimensoes)[is.na(dimensoes)]
    ))
  }

  if (any(!is.finite(dimensoes)) || any(dimensoes < 0 | dimensoes > 10)) {
    stop("Todas as dimensões devem ser finitas e estar entre 0 e 10.")
  }

  ipi <- round(sum(dimensoes * pesos), 4)
  list(
    ipi = ipi,
    classificacao = classificar_ipi(ipi),
    status = "CALCULADO",
    dimensoes = dimensoes,
    dimensoes_ausentes = character(0)
  )
}

# Exemplo ilustrativo — NÃO representa avaliação de país ou período real
if (!interactive() && identical(sys.calls(), list())) {
  resultado <- calcular_ipi(8, 7, 6, 8, 5)
  cat("Resultado ilustrativo:\n")
  cat(sprintf("  IPI: %s\n", resultado$ipi))
  cat(sprintf("  Classificação: %s\n", resultado$classificacao))
  cat(sprintf("  Status: %s\n", resultado$status))
}
