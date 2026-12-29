---
name: financas-carteira
description: Consolida e avalia carteiras de ações brasileiras, FIIs, ETFs, fundos, criptoativos, investimentos internacionais e renda fixa. Use para cadastrar posições, pesquisar cada ativo na web, verificar notícias e proventos e fundamentar decisões de compra, manutenção, redução ou venda. Também use para acompanhamento mensal, metas e planejamento de aportes.
---

# Carteira de investimentos

Execute os scripts a partir da pasta desta skill. Só `macro` usa a rede, e só a API do Banco Central.

| Tarefa | Como |
|---|---|
| Validar posições e listar ativos | `python3 scripts/carteira.py plano ARQ.json` |
| CDI diário, meta Selic e PTAX | `python3 scripts/carteira.py macro AAAA-MM-DD` |
| Alíquota regressiva de renda fixa | `python3 scripts/carteira.py ir DIAS` |
| Relatório mensal, metas e aportes | `python3 scripts/mensal.py CONFIG.json EXTRATO.csv` |

- Pesquisa ou decisão por ativo: siga [pesquisa.md](references/pesquisa.md).
- Relatório mensal, metas ou próximo aporte: siga [fluxo-mensal.md](references/fluxo-mensal.md).
- Modelos fictícios: `references/carteira-exemplo.json`, `mensal-exemplo.json`, `movimentos-exemplo.csv`. Preencha cópias fora da pasta da skill, para não misturar dados pessoais com ela.

## Classes aceitas

`acao_br`, `etf_br`, `fii`, `internacional`, `renda_fixa`, `fundo`, `cripto`. ETF da B3 nunca entra como `acao_br`: a regra de IR é outra. Leia os `avisos` da saída.

## Consolidação

1. Reaproveite o que o usuário já informou. Com dados parciais, diagnostique o conhecido e aponte lacunas.
2. Consolide em BRL na mesma data. Diga se cada valor é mercado, saldo do app, estimativa ou custo. Separe caixa, líquidos e presos.
3. Some e compare com o total do app antes de concluir. A soma de todas as classes tem de cobrir 100% da carteira.
4. Mostre pesos por classe, instituição, emissor e indexador. Some cripto direta com ETFs de cripto.
5. Rentabilidade: `retorno_mes_pct` é do mês, não anualizado. XIRR só com 12 meses ou mais. Sem fluxos completos, informe apenas a variação patrimonial.
6. Em rebalanceamento, prefira redirecionar aportes a vender e mostre custos, tributos e liquidez.

Entregue pesos, riscos materiais, cobertura dos dados, premissas e fontes datadas. Use a skill especializada de cada classe, incluindo `financas-fiis` para fundos imobiliários.
