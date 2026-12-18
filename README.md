# Automação de relatórios de SDR: Bitrix24 → n8n → Power BI → e-mail

Todo dia útil, às 7h, o fluxo busca os negócios no CRM, calcula o funil de cada SDR, atualiza o painel no Power BI e manda o resumo por e-mail para os gestores. Ninguém precisa montar planilha na mão.

> **Sobre este repositório:** é uma versão de demonstração de um fluxo que montei no trabalho. O código foi reescrito do zero, os dados são **fictícios** (gerados por script) e não tem nenhuma credencial ou informação de empresa aqui.


## O que tem aqui

| Pasta | O que é |
|---|---|
| `n8n/fluxo_relatorio_sdr.json` | O fluxo completo. Dá pra importar direto no n8n (Workflows → Import from file). |
| `python/resumo_sdr.py` | A mesma conta do n8n em Python/pandas, pra testar e conferir os números. |
| `python/gerar_dados_exemplo.py` | Gera a base fictícia de 340 negócios. |
| `sql/consultas.sql` | Funil por SDR, conversão por origem e leads por dia em SQL. |
| `powerbi/medidas_dax.md` | Medidas DAX e as páginas do painel. |
| `docs/arquitetura.md` | Diagrama e as decisões do projeto. |

## Como rodar

```bash
pip install -r requirements.txt
python python/gerar_dados_exemplo.py   # cria dados/exemplo_sdr.csv
python python/resumo_sdr.py            # mostra o resumo e gera dados/relatorio_exemplo.html
```

Saída com os dados de exemplo:

```
  sdr  leads  reunioes  vendas  receita  taxa_reuniao_%  conversao_%
Bruno     67        25       9 35308.98            37.3         13.4
Diego     88        34       8 34128.44            38.6          9.1
  Ana     55        26       7 25060.49            47.3         12.7
Elisa     71        27       5 22199.68            38.0          7.0
Carla     59        20       5 14543.85            33.9          8.5
```

Pra usar o fluxo de verdade, importe o JSON no n8n e cadastre as variáveis do `.env.example` (webhook do Bitrix24, IDs do Power BI e e-mails).

## Como funciona

1. **Agendamento:** dias úteis às 7h, no fuso de São Paulo.
2. **Bitrix24:** `crm.deal.list` traz os negócios dos últimos 30 dias pelo webhook REST.
3. **Padronizar:** traduz STAGE_ID e o ID do responsável para nomes legíveis.
4. **Indicadores:** leads, reuniões, vendas, receita, taxa de reunião e conversão por SDR.
5. **Power BI:** chama a API de refresh do dataset, então o painel já abre atualizado.
6. **E-mail:** tabela HTML com o ranking do dia para os gestores.

## Stack
n8n · Bitrix24 REST API · Power BI (DAX + API de refresh) · Python (pandas) · SQL

---
Alexandre Bruno Santos · [LinkedIn](https://www.linkedin.com/in/alexandre-bruno-santos)
