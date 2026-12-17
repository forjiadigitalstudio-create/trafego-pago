# trafego-pago

Repositório de **auditoria e planejamento de tráfego pago** (Meta Ads, foco Brasil).
Chame o agente e ele faz a análise como gestor sênior: diagnóstico, campanha ideal, quanto investir, ROI esperado e projeção 2027.

## Como usar
- Rode a skill `/auditoria-trafego` (em `.claude/skills/auditoria-trafego/`).
- Dados reais vêm da conta via Meta Ads MCP. Sem acesso, o agente pede só o essencial: ticket, margem, gasto e receita dos últimos 30 dias.
- Projeção: `python3 calc/projecao.py --gasto-mes 10000 --roas 1.5 --ticket 27.90`

## Mapa
| Arquivo | Para quê |
|---|---|
| `CLAUDE.md` | Regras do agente e formato de resposta |
| `playbooks/01-checklist-auditoria.md` | Nota da conta (0-100) |
| `playbooks/02-modelos-de-campanha.md` | Do nível 0 (impulsionar) ao 6 (avançado) |
| `playbooks/03-lowticket-ia-bidcap.md` | Método low ticket com bidcap |
| `playbooks/04-metricas-e-roi.md` | ROAS, ROI, CPA, equilíbrio |
| `playbooks/05-orcamento-e-projecao-2027.md` | Quanto investir e projetar |
| `playbooks/06-compliance-meta.md` | Riscos de bloqueio e jurídicos |
| `playbooks/07-studio-tatuagem-local.md` | Campanha local de tatuagem |
| `templates/relatorio-auditoria.md` | Formato fixo do relatório |
| `calc/projecao.py` | Cenários mensais 2027 |
