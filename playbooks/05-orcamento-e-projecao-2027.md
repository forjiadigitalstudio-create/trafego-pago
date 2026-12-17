# Orçamento e projeção 2027

## Quanto investir
1. Defina vendas/dia desejadas e CPA alvo (≤ CPA máximo).
2. Orçamento/dia = vendas/dia × CPA alvo.
3. Piso por conjunto: ≥ 5× ticket e ≥ CPA × 50 / 7 (sai do aprendizado em ~7 dias).
4. Teste inicial = custo de aprendizado. Defina o teto de perda antes (ex.: 1 semana de piso sem venda = para).

## Projeção 2027
`python3 calc/projecao.py --gasto-mes X --roas Y --ticket Z --custos-var C --crescimento G --queda-roas Q`

- 3 cenários automáticos: conservador (ROAS −20%), base, otimista (+15%).
- Premissas padrão do script: custos 10%, gasto +10%/mês, ROAS −3%/mês por saturação. **Substitua pelos dados reais.**
- Troque criativos toda semana para frear a queda do ROAS.
- Não é previsão. Revisar a cada 30 dias com dados reais.

## O que medir antes de investir mais
| Nível | Métrica |
|---|---|
| 0-1 | Custo por conversa e por agendamento |
| 2-3 | CPA vs ticket, taxa de fechamento |
| 4-5 | ROAS por conjunto, ticket médio com bump/upsell |
| 6 | ROI líquido, incrementalidade (teste de lift) |
