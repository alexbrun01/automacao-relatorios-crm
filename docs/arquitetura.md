# Arquitetura

```mermaid
flowchart LR
    A[Agendamento<br/>dias úteis 7h] --> B[Bitrix24<br/>crm.deal.list]
    B --> C[Padronizar campos]
    C --> D[Calcular indicadores<br/>por SDR]
    D --> E[Power BI<br/>refresh do dataset]
    D --> F[Montar e-mail HTML]
    F --> G[E-mail para gestores]
```

## Decisões
- **Credenciais fora do fluxo.** O webhook do Bitrix, os IDs do Power BI e os e-mails ficam em variáveis de ambiente do n8n (veja `.env.example`). O JSON exportado pode ir pro Git sem vazar nada.
- **A lógica do cálculo existe em dois lugares de propósito.** O nó do n8n roda em produção, e o `python/resumo_sdr.py` serve pra testar e conferir o número fora do n8n. Se os dois batem, o relatório está certo.
- **Mapa de etapas e SDRs explícito.** Cada conta Bitrix tem STAGE_ID e IDs de usuário próprios, então o mapa fica no topo do nó "Padronizar campos", fácil de ajustar.
