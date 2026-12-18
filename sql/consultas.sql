-- Consultas de apoio sobre a tabela de negócios (mesmas colunas de dados/exemplo_sdr.csv).
-- Testado em SQLite. Roda igual em PostgreSQL/MySQL com ajustes mínimos de data.

-- 1. Funil por SDR
SELECT
    sdr,
    COUNT(*)                                                         AS leads,
    SUM(CASE WHEN etapa IN ('Reunião marcada','Proposta','Ganho') THEN 1 ELSE 0 END) AS reunioes,
    SUM(CASE WHEN etapa = 'Ganho' THEN 1 ELSE 0 END)                 AS vendas,
    ROUND(SUM(CASE WHEN etapa = 'Ganho' THEN valor ELSE 0 END), 2)   AS receita,
    ROUND(100.0 * SUM(CASE WHEN etapa = 'Ganho' THEN 1 ELSE 0 END) / COUNT(*), 1) AS conversao_pct
FROM negocios
GROUP BY sdr
ORDER BY receita DESC;

-- 2. Conversão por origem do lead
SELECT
    origem,
    COUNT(*) AS leads,
    SUM(CASE WHEN etapa = 'Ganho' THEN 1 ELSE 0 END) AS vendas,
    ROUND(100.0 * SUM(CASE WHEN etapa = 'Ganho' THEN 1 ELSE 0 END) / COUNT(*), 1) AS conversao_pct
FROM negocios
GROUP BY origem
ORDER BY conversao_pct DESC;

-- 3. Leads por dia (base para o gráfico de tendência)
SELECT data_criacao, COUNT(*) AS leads
FROM negocios
GROUP BY data_criacao
ORDER BY data_criacao;
