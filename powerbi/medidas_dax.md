# Medidas DAX do painel

Tabela `negocios`, com as mesmas colunas de `dados/exemplo_sdr.csv`.

```DAX
Leads = COUNTROWS ( negocios )

Reuniões =
CALCULATE (
    [Leads],
    negocios[etapa] IN { "Reunião marcada", "Proposta", "Ganho" }
)

Vendas = CALCULATE ( [Leads], negocios[etapa] = "Ganho" )

Receita = CALCULATE ( SUM ( negocios[valor] ), negocios[etapa] = "Ganho" )

Taxa de reunião % = DIVIDE ( [Reuniões], [Leads] )

Conversão % = DIVIDE ( [Vendas], [Leads] )

Ticket médio = DIVIDE ( [Receita], [Vendas] )

Leads últimos 7 dias =
CALCULATE (
    [Leads],
    DATESINPERIOD ( negocios[data_criacao], MAX ( negocios[data_criacao] ), -7, DAY )
)
```

## Páginas do painel
1. **Visão geral:** cartões de Leads, Reuniões, Vendas, Receita e Conversão, mais a linha de leads por dia.
2. **Por SDR:** tabela com o funil de cada SDR e um ranking de receita.
3. **Por origem:** conversão por canal (Meta Ads, Google Ads, Indicação, Orgânico).

O dataset é atualizado pelo n8n através da API de refresh do Power BI, logo antes do e-mail sair.
