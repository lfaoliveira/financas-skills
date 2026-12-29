---
name: financas-renda-fixa
description: Compara e simula CDB, LCI, LCA, Tesouro Direto, debêntures, CRI e CRA. Use para avaliar CDI, Selic, IPCA, rendimento líquido, taxa de equivalência, liquidez e FGC.
---

# Renda fixa brasileira

Avalie reserva e liquidez antes de rendimento.

1. **Identifique o produto:** principal, data de aplicação, horizonte, emissor, indexador, taxa contratada, carência, vencimento, liquidez e custos. Use o termo do produto em ofertas concretas. Se faltar dado, simule com premissas explícitas ou peça o que for decisivo.
   - "100% do CDI" é **pós-fixado**: o percentual é fixo, o rendimento não. "13% ao ano" é prefixado.
   - Confira a aplicação mínima contra o aporte disponível antes de recomendar.
2. **Pós-fixado em % do CDI:** fator diário = 1 + p × ((1 + c)^(1/252) − 1), com p = percentual contratado e c = CDI anual em decimais; eleve aos dias úteis. Para histórico, multiplique os fatores observados. [Metodologia do DI](https://www.b3.com.br/pt_br/market-data-e-indices/indices/indices-de-segmentos-e-setoriais/metodologia-do-di.htm)
3. **Prefixado e IPCA+:** use a convenção do título e combine inflação e juro real por fatores. Separe levar ao vencimento de vender antes. Na venda antecipada vale o preço do dia; mostre a perda se a taxa subir 1 e 2 pontos.
4. **Compare líquido com líquido:** mesmo principal e mesmo horizonte, descontando IOF (antes de 30 dias), IR, taxa da B3 e taxa do fundo. Regras em `financas-fiscal`.
   - **LCI/LCA/CRI/CRA/LIG:** a data de emissão decide o IR. Emitidas e integralizadas até 31/12/2026: isentas. Emitidas a partir de 01/01/2027: 5% na fonte (Lei 15.588/2026, art. 36). Nunca compare como isenta uma emissão de 2027 em diante.
   - Encontre a taxa de equivalência só depois de definir a alíquota de cada lado.
5. **Crédito separado de liquidez:** confirme cobertura do FGC, emissor ou conglomerado e exposição somada. Fundos não têm FGC. Tesouro Direto é dívida pública registrada no CPF. Em crédito privado, examine garantias, senioridade e concentração. [FGC](https://www.fgc.org.br/sobre-garantia-fgc)
6. **Bônus de taxa com condição** (como caixinhas turbinadas): verifique limite de saldo, movimentação exigida e data de fim antes de projetar a taxa.

Entregue valor bruto e líquido no mesmo horizonte, primeira data de resgate, vencimento e riscos. Marque taxas futuras como premissas.
