#!/usr/bin/env python3
"""Projecao de trafego pago 2027: gasto, receita, lucro liquido por mes.

Uso:
  python3 calc/projecao.py --gasto-mes 10000 --roas 1.5 --ticket 27.90
Premissas (todas ajustaveis por flag): custos variaveis (gateway+imposto),
crescimento mensal do gasto, queda mensal do ROAS por saturacao.
Nao e previsao: e cenario. Troque as premissas pelos dados reais da conta.
"""
import argparse


def brl(v):
    return "R$ " + f"{v:,.0f}".replace(",", ".")


def projetar(gasto0, roas0, custos, cresc, queda, meses):
    rows, acc = [], 0.0
    for m in range(meses):
        gasto = gasto0 * ((1 + cresc) ** m)
        roas = roas0 * ((1 - queda) ** m)
        receita = gasto * roas
        liquido = receita * (1 - custos) - gasto
        acc += liquido
        rows.append((m + 1, gasto, roas, receita, liquido, acc))
    return rows


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--gasto-mes", type=float, required=True, help="gasto inicial/mes (R$)")
    p.add_argument("--roas", type=float, required=True, help="ROAS medido (receita/gasto)")
    p.add_argument("--ticket", type=float, default=0, help="ticket do produto (R$), p/ CPA maximo")
    p.add_argument("--custos-var", type=float, default=0.10, help="% da receita: gateway+imposto+reembolso (premissa)")
    p.add_argument("--crescimento", type=float, default=0.10, help="crescimento mensal do gasto")
    p.add_argument("--queda-roas", type=float, default=0.03, help="queda mensal do ROAS (saturacao)")
    p.add_argument("--meses", type=int, default=12)
    a = p.parse_args()

    be = 1 / (1 - a.custos_var)
    print(f"ROAS de equilibrio (com custos {a.custos_var:.0%}): {be:.2f}")
    if a.ticket:
        print(f"CPA maximo no ticket {brl(a.ticket)}: {brl(a.ticket * (1 - a.custos_var))}")
        print(f"Orcamento diario minimo por conjunto (5x ticket): {brl(a.ticket * 5)}")
    for nome, mult in (("Conservador (ROAS -20%)", 0.8), ("Base", 1.0), ("Otimista (ROAS +15%)", 1.15)):
        print(f"\n== {nome} ==")
        print("mes   gasto        ROAS   receita      lucro liq.   acumulado")
        for m, g, r, rec, liq, acc in projetar(a.gasto_mes, a.roas * mult, a.custos_var, a.crescimento, a.queda_roas, a.meses):
            print(f"{m:>2}  {brl(g):>11}  {r:>5.2f}  {brl(rec):>11}  {brl(liq):>11}  {brl(acc):>11}")


if __name__ == "__main__":
    main()
