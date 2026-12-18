"""Calcula os indicadores por SDR e monta o corpo do e-mail do relatório.

É a mesma lógica do nó "Calcular indicadores" do fluxo n8n, só que em Python,
para rodar e testar localmente.

Uso: python python/resumo_sdr.py [caminho_do_csv]
"""
import sys
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent.parent
ARQUIVO_PADRAO = BASE / "dados" / "exemplo_sdr.csv"
SAIDA_HTML = BASE / "dados" / "relatorio_exemplo.html"

AVANCOU = {"Reunião marcada", "Proposta", "Ganho"}


def resumo_por_sdr(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["avancou"] = df["etapa"].isin(AVANCOU)
    df["ganho"] = df["etapa"].eq("Ganho")
    tabela = (
        df.groupby("sdr")
        .agg(
            leads=("id_negocio", "count"),
            reunioes=("avancou", "sum"),
            vendas=("ganho", "sum"),
            receita=("valor", lambda v: v[df.loc[v.index, "ganho"]].sum()),
        )
        .reset_index()
    )
    tabela["taxa_reuniao_%"] = (tabela["reunioes"] / tabela["leads"] * 100).round(1)
    tabela["conversao_%"] = (tabela["vendas"] / tabela["leads"] * 100).round(1)
    return tabela.sort_values("receita", ascending=False)


def resumo_por_origem(df: pd.DataFrame) -> pd.DataFrame:
    ganho = df["etapa"].eq("Ganho")
    return (
        df.assign(ganho=ganho)
        .groupby("origem")
        .agg(leads=("id_negocio", "count"), vendas=("ganho", "sum"))
        .assign(**{"conversao_%": lambda t: (t["vendas"] / t["leads"] * 100).round(1)})
        .sort_values("vendas", ascending=False)
        .reset_index()
    )


def html_email(por_sdr: pd.DataFrame, por_origem: pd.DataFrame, periodo: str) -> str:
    total_leads = int(por_sdr["leads"].sum())
    total_vendas = int(por_sdr["vendas"].sum())
    receita = por_sdr["receita"].sum()
    return f"""<h2>Relatório de SDR, {periodo}</h2>
<p><b>{total_leads}</b> leads · <b>{total_vendas}</b> vendas · receita de <b>R$ {receita:,.2f}</b></p>
<h3>Por SDR</h3>
{por_sdr.to_html(index=False)}
<h3>Por origem</h3>
{por_origem.to_html(index=False)}
<p style="color:#888">Gerado automaticamente. Dados fictícios de demonstração.</p>"""


def main() -> None:
    arquivo = Path(sys.argv[1]) if len(sys.argv) > 1 else ARQUIVO_PADRAO
    df = pd.read_csv(arquivo, parse_dates=["data_criacao"])
    periodo = f"{df['data_criacao'].min():%d/%m} a {df['data_criacao'].max():%d/%m/%Y}"
    por_sdr = resumo_por_sdr(df)
    por_origem = resumo_por_origem(df)
    print(por_sdr.to_string(index=False))
    print()
    print(por_origem.to_string(index=False))
    SAIDA_HTML.write_text(html_email(por_sdr, por_origem, periodo), encoding="utf-8")
    print(f"\nCorpo do e-mail salvo em {SAIDA_HTML}")


if __name__ == "__main__":
    main()
