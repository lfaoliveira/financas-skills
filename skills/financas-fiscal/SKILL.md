---
name: financas-fiscal
description: Orienta a apuração de imposto de renda e regras tributárias sobre investimentos no Brasil e exterior. Use para calcular tributação de ações na B3, FIIs, renda fixa, fundos, ETFs, BDRs, criptoativos, ativos no exterior (Lei 14.754/2023), compensação de prejuízos acumulados e recolhimento de DARF.
---

# Tributação de investimentos (pessoa física, Brasil)

**Regras conferidas em 28/12/2026. Antes de calcular, pesquise mudanças posteriores** em Receita Federal ou Planalto: as alíquotas mudaram em 2026 e mudam de novo em 2027. Se não confirmar, diga isso.

## Regra por produto

| Produto | IR | Isenção mensal | Quem recolhe |
|---|---|---|---|
| CDB, RDB, Tesouro Direto | 22,5% até 180 dias; 20% até 360; 17,5% até 720; 15% acima | Não | Fonte |
| LCI, LCA, CRI, CRA, LIG emitidas até 31/12/2026 | Isento | - | - |
| As mesmas, emitidas a partir de 01/01/2027 | 5% | Não | Fonte |
| Debênture incentivada | Isento | - | - |
| Fundo de renda fixa ou multimercado | Tabela regressiva + come-cotas | Não | Fonte |
| Fundo de ações | 15% no resgate, sem come-cotas | Não | Fonte |
| Ações, operação comum | 15% | Vendas até R$ 20 mil no mês | Investidor, DARF 6015 |
| ETF de ações ou de cripto na B3 | 15% | **Não** | Investidor, DARF 6015 |
| ETF de renda fixa | 25%, 20% ou 15%, conforme prazo médio da carteira | Não | Fonte |
| BDR | 15% no ganho | **Não** | Investidor, DARF 6015 |
| FII e Fiagro | 20% no ganho | Não | Investidor, DARF 6015 |
| Cripto em corretora nacional | 15% a 22,5% no ganho | Vendas até R$ 35 mil no mês, somando todas | Investidor, DARF 4600 |
| Aplicação ou cripto no exterior | 15% na declaração anual | Não | Investidor |
| Day trade | 20% | Não | Investidor, DARF 6015 |

## Detalhes que mudam a conta

- **IOF:** incide sobre o rendimento em resgates antes de 30 dias, de 96% no 1º dia a zero no 30º, e vem antes do IR. Não incide em fundos de ações.
- **Come-cotas:** último dia útil de maio e novembro, 15% (longo prazo) ou 20% (curto prazo). No resgate paga-se só a diferença.
- **Isenção de R$ 20 mil:** é sobre o total **vendido** no mês em todas as contas, não sobre o lucro. Passou, tributa todo o lucro do mês.
- **Dividendos de empresas brasileiras:** retenção de 10% só quando a mesma empresa paga mais de R$ 50 mil no mês à mesma pessoa (Lei 15.270/2025).
- **JCP:** 17,5% na fonte, definitivo, desde 2026 (LC 224/2025; antes 15%).
- **Rendimentos de FII:** isentos para o cotista se atendidas as condições legais de cotistas, negociação e participação. Confirme na regra vigente. Desde 2027, o próprio fundo paga 5% sobre o que recebe de LCI, LCA, CRI, CRA e LIG de emissões novas (Lei 15.588/2026, arts. 36 e 38).
- **Dividendos de BDR:** o enquadramento não tem ato específico da Receita e as fontes divergem (carnê-leão ou 15% anual). Apresente como ponto em aberto e recomende contador.
- **Exterior (Lei 14.754/2023):** perdas compensam ganhos no exterior no mesmo ano e o saldo passa para anos seguintes. Imposto pago fora é compensável até o limite devido aqui, com acordo ou reciprocidade, e não passa para outros anos.
- **Prejuízo em bolsa:** compensa sem prazo, no mesmo grupo: operações comuns (ações, ETFs de ações, BDRs), day trade e FIIs separadamente.
- **DARF 6015 e 4600:** até o último dia útil do mês seguinte. Abaixo de R$ 10, acumule.

## Entrega

Calcule em Python. Mostre base, alíquota, prejuízo compensado, valor líquido, vencimento do DARF e fonte da regra com data. Não preencha nem envie declaração ou DARF. Casos com exterior, BDR ou valores altos: recomende contador.

## Fontes

- [Isenções em bolsa, Receita](https://www.gov.br/receitafederal/pt-br/assuntos/meu-imposto-de-renda/pagamento/renda-variavel/bolsa-de-valores-1/isencoes)
- [Lei 15.588/2026](https://normas.leg.br/?urn=urn:lex:br:federal:lei:2026-12-15;15588)
- [Lei 14.754/2023](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14754.htm)
- [Dividendos, Receita](https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2025/dezembro/receita-federal-atualiza-normas-relativas-ao-imposto-sobre-a-renda-das-pessoas-fisicas)
- [Guia de tributação da B3](https://atendimento.b3.com.br/sys_attachment.do?sys_id=9f2f5d101b312d106b982fc13b4bcb67)
