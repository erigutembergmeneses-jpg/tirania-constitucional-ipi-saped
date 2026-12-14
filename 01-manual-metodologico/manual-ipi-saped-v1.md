# Manual Metodológico Preliminar — IPI e SAPED (v1.0)

> **Versão:** 1.0 (preliminar)
> **Data:** 15 de dezembro de 2026
> **Autor:** Erigutemberg Meneses (ORCID 0009-0009-5108-0585)
> **Status:** Proposta metodológica em desenvolvimento. **Não validada empiricamente.**

---

## 1. Finalidade

Este manual operacionaliza provisoriamente a arquitetura de monitoramento proposta nos Capítulos 9 e 10 da obra *A Tirania Constitucional* (2026). Ele descreve:

- As cinco dimensões do IPI e seus 25 indicadores;
- As regras de codificação, agregação e interpretação;
- O protocolo de consulta Delphi (ainda não realizado);
- O formulário de registro de eventos do SAPED;
- A arquitetura projetada para disponibilização pública de dados.

## 2. Aviso de Limitações

1. **Ausência de validação empírica.** A fórmula e os pesos ainda não foram submetidos a testes de validade ou confiabilidade.
2. **Operacionalização incompleta.** A definição final dos indicadores depende de manual de codificação detalhado.
3. **Ausência de cálculo demonstrativo com dados reais auditáveis.**
4. **Incerteza quanto aos pesos e limiares.**
5. **Risco de divergência entre avaliadores.**
6. **Limites da agregação.**
7. **Risco de instrumentalização política.**

## 3. Fórmula do IPI
IPI = 0,25 × D1 + 0,20 × D2 + 0,20 × D3 + 0,20 × D4 + 0,15 × D5

Onde:
- **D1** = Independência judicial (peso 25%)
- **D2** = Independência dos órgãos de controle (peso 20%)
- **D3** = Liberdade de expressão e de imprensa (peso 20%)
- **D4** = Integridade eleitoral (peso 20%)
- **D5** = Participação política e sociedade civil (peso 15%)

Cada dimensão varia de 0 a 10. O resultado agregado também varia de 0 a 10.

## 4. Faixas de Interpretação (provisórias)

| Faixa | Classificação |
|---|---|
| 0 ≤ IPI < 4 | Preservação institucional muito comprometida |
| 4 ≤ IPI < 6 | Preservação institucional fragilizada |
| 6 ≤ IPI < 8 | Preservação institucional intermediária |
| 8 ≤ IPI ≤ 10 | Preservação institucional relativamente elevada |

## 5. Regras Transversais de Codificação

1. Identificar variável original, fonte, versão, período e direção interpretativa antes de converter qualquer valor.
2. Normalização linear: `X_norm = 10 × (X − X_min) / (X_max − X_min)`.
3. Quando valores maiores representarem deterioração, inverter: `X_inv = 10 − X_norm`.
4. Não combinar escalas distintas sem registrar a transformação.
5. Não realizar imputação automática de dados ausentes. Registrar: (a) ausência de informação; (b) indisponibilidade da fonte; (c) informação inconclusiva; (d) indicador inaplicável.
6. O IPI agregado será "não calculável" quando qualquer dimensão não dispuser de pontuação válida.
7. Dois avaliadores codificarão independentemente; divergências > 2 pontos serão encaminhadas a terceiro avaliador.
8. Toda pontuação deverá estar acompanhada de justificativa documental.

## 6. Fontes Previstas

- V-Dem Institute (Varieties of Democracy)
- World Justice Project (WJP) Rule of Law Index
- Freedom House
- International IDEA
- Open Budget Survey
- Constitute Project
- Transparency International (CPI)
- CIVICUS Monitor
- Repórteres sem Fronteiras
- Comissão de Veneza

## 7. Agenda de Validação

| Fase | Metodologia | Produto |
|---|---|---|
| 1. Validação Qualitativa | Técnica Delphi (20-30 especialistas) | Relatório de consenso |
| 2. Validação Quantitativa | PCA + Alfa de Cronbach (painel 2010-2025) | Relatório estatístico |
| 3. Auditoria Externa | Revisão por pares cega/semi-aberta | Parecer independente |
| 4. Ciência Aberta | Publicação FAIR | Repositório público |

---

**Nota final:** Este manual é uma proposta em aberto. Sua contribuição está em tornar explícitos os procedimentos que poderão ser testados e contestados, não em antecipar uma validação ainda pendente.
