# Tirania Constitucional — Materiais Metodológicos do IPI e do SAPED

> **Repositório de ciência aberta** vinculado à obra *A Tirania Constitucional: Como a Legalidade Pode Enfraquecer a Democracia* (2026), de **Erigutemberg Meneses**.
> Contém os materiais operacionais preliminares do **Índice de Preservação Institucional (IPI)** e do **Sistema de Alerta Precoce para Erosão Democrática (SAPED)**.

---

## ⚠️ Aviso de Estágio de Desenvolvimento

Os instrumentos aqui disponibilizados são **propostas metodológicas em desenvolvimento**. A consulta Delphi ainda não foi realizada, os indicadores não foram validados empiricamente, e nenhum cálculo foi produzido com dados reais auditáveis. Os pesos, as faixas de interpretação e os scripts são **hipóteses de trabalho** sujeitas a revisão, contestação e aperfeiçoamento.

Este repositório existe para:
1. Garantir **transparência metodológica** da obra;
2. Permitir **auditoria independente** por terceiros;
3. Facilitar a **colaboração acadêmica** e a validação empírica futura;
4. Cumprir os princípios **FAIR** (Findable, Accessible, Interoperable, Reusable).

---

## 📁 Estrutura do Repositório
tirania-constitucional-ipi-saped/
├── README.md
├── LICENSE
├── CITATION.cff
├── 01-manual-metodologico/
│ ├── manual-ipi-saped-v1.md
│ └── dicionario-variaveis.csv
├── 02-matriz-codificacao/
│ ├── matriz-D1-independencia-judicial.csv
│ ├── matriz-D2-orgaos-controle.csv
│ ├── matriz-D3-imprensa.csv
│ ├── matriz-D4-integridade-eleitoral.csv
│ └── matriz-D5-sociedade-civil.csv
├── 03-scripts-calculo/
│ ├── python/
│ │ ├── calcular_ipi.py
│ │ ├── requirements.txt
│ │ └── README.md
│ └── r/
│ ├── calcular_ipi.R
│ └── README.md
├── 04-protocolo-delphi/
│ ├── protocolo-consulta-delphi.md
│ └── modelo-questionario-rodada1.md
├── 05-fichas-e-formularios/
│ ├── ficha-avaliacao-institucional.md
│ ├── formulario-registro-evento-saped.md
│ └── modelo-api-endpoints.json
├── 06-arquitetura-api/
│ ├── openapi-spec.yaml
│ └── exemplo-evento.json
└── 07-documentacao-complementar/
├── notas-tecnicas.md
└── erratas-e-versoes.md

---

## 🔗 Como Citar
bibtex
@software{meneses_2026_ipi_saped,
author = {Meneses, Erigutemberg},
title = {Materiais Metodológicos do IPI e do SAPED — Obra "A Tirania Constitucional"},
month = dec,
year = 2026,
publisher = {Zenodo},
version = {v1.0.0-preliminar},
doi = {10.5281/zenodo.XXXXXXX},
url = {https://github.com/erigutembergmeneses-jpg/tirania-constitucional-ipi-saped}
}

**ORCID do autor:** [0009-0009-5108-0585](https://orcid.org/0009-0009-5108-0585)

---

## 📖 Obra Vinculada

MENES, Erigutemberg. *A Tirania Constitucional: Como a Legalidade Pode Enfraquecer a Democracia*. 1. ed. Blumenau: Edição do autor, 2026.

- **Capítulo 9** — Monitoramento da Preservação Institucional (IPI)
- **Capítulo 10** — Do Alerta à Resposta (SAPED e Observatório)
- **Apêndice B** — Manual Operacional Preliminar

---

## 🤝 Como Contribuir

Contribuições são bem-vindas por meio de *issues* e *pull requests*. Antes de contribuir, leia o arquivo `07-documentacao-complementar/notas-tecnicas.md`.

---

## ⚖️ Licença

Este repositório é licenciado sob **Creative Commons Attribution 4.0 International (CC BY 4.0)**.
Você é livre para compartilhar e adaptar o material, desde que atribua o devido crédito ao autor.
