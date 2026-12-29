---
name: financas-fiis
description: Analisa e compara fundos imobiliários brasileiros (FIIs) de tijolo, papel, híbridos e fundos de fundos. Use para avaliar rendimentos, P/VP, vacância, carteiras de CRIs e riscos de FIIs.
---

# Fundos imobiliários

1. Confirme ticker, CNPJ, segmento e data-base. Combine o informe mensal da CVM com relatório gerencial, demonstrações e fatos relevantes. Identifique a data da cotação e a competência do valor patrimonial por cota. [Informes mensais da CVM](https://dados.cvm.gov.br/dataset/fii-doc-inf_mensal)
2. Em fundos de tijolo, examine vacância física e financeira, concentração por imóvel e locatário, vencimentos contratuais, despesas de capital e obrigações. Em fundos de papel, examine concentração por devedor e grupo, indexadores, duração, subordinação, garantias e renegociações. Em FoFs e híbridos, decomponha as exposições e procure sobreposições.
3. Calcule P/VP com preço por cota dividido pelo VP por cota. Para o yield de 12 meses, some os rendimentos por cota no período e divida pelo preço da data-base. Separe amortizações de rendimentos, ajuste desdobramentos e identifique eventos extraordinários. Compare distribuição com resultado recorrente e reservas quando houver dados.
   - **IR dentro do fundo a partir de 2027:** o que FIIs e Fiagros recebem de LCI, LCA, CRI, CRA e LIG emitidos a partir de 01/01/2027 paga 5% na fonte, em definitivo. Títulos emitidos e integralizados até 31/12/2026 seguem a regra anterior, mesmo se negociados depois. [Lei 15.588/2026, arts. 36 e 38](https://www2.camara.leg.br/legin/fed/lei/2026/lei-15588-15-dezembro-2026-800522-publicacaooriginal-182546-pl.html)
   - Em fundos de papel, FoFs e híbridos, estime o efeito pela parcela da carteira em títulos novos: ele cresce conforme os antigos vencem e são substituídos. Não aplique 5% sobre todo o rendimento nem projete o yield passado sem esse ajuste.
   - Isso é diferente do IR do cotista: a lei não acabou com a isenção dos rendimentos distribuídos a pessoas físicas que cumprem os requisitos. Veja `financas-fiscal`.
4. Compare fundos de mandato e risco semelhantes. Explique o que pode sustentar desconto ou prêmio e como mudanças em ocupação, juros, inflação ou crédito afetam a tese. Em perguntas tributárias, consulte a regra vigente e as condições aplicáveis ao investidor e ao fundo.

Entregue métricas datadas, composição, fontes e riscos para o rendimento e o valor da cota.
