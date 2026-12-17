---
name: auditoria-trafego
description: Use para auditar uma conta ou ideia de Meta Ads como gestor sênior de tráfego pago - diagnóstico, melhor modelo de campanha, quanto investir, ROAS/ROI esperado e projeção 2027, em formato curto e direto.
---

# Auditoria de tráfego pago

Siga `CLAUDE.md` e os playbooks deste repositório.

1. Pergunte só o que falta: ticket, margem/custos variáveis, gasto e receita 30 dias, objetivo.
2. Com Meta Ads MCP disponível: `ads_get_ad_accounts` → `ads_get_ad_entities` (campanhas, conjuntos, anúncios) → `ads_insights_performance_trend` / `ads_insights_industry_benchmark`.
3. Calcule ROAS, CPA, CPA máximo e ROAS de equilíbrio (`playbooks/04`).
4. Pontue pelo checklist (`playbooks/01`).
5. Indique o nível de campanha (`playbooks/02`) e o orçamento mínimo (`playbooks/05`).
6. Gere cenários: `python3 calc/projecao.py --gasto-mes X --roas Y --ticket Z`.
7. Entregue no formato de `templates/relatorio-auditoria.md`. Máximo ~25 linhas.

Nunca altere a conta sem confirmação.
