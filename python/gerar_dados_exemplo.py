"""Gera uma base FICTÍCIA de negócios de SDR para testar o fluxo.

Nenhum dado real de empresa ou cliente é usado aqui.
Uso: python python/gerar_dados_exemplo.py
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)

SDRS = ["Ana", "Bruno", "Carla", "Diego", "Elisa"]
ORIGENS = ["Meta Ads", "Google Ads", "Indicação", "Orgânico"]
ETAPAS = ["Novo", "Contato feito", "Reunião marcada", "Proposta", "Ganho", "Perdido"]
PESOS = [25, 25, 18, 12, 8, 12]

SAIDA = Path(__file__).resolve().parent.parent / "dados" / "exemplo_sdr.csv"


def main(dias: int = 30, por_dia: int = 12) -> None:
    hoje = date(2026, 11, 30)
    linhas = []
    id_negocio = 1000
    for d in range(dias):
        dia = hoje - timedelta(days=dias - 1 - d)
        for _ in range(random.randint(por_dia - 4, por_dia + 4)):
            id_negocio += 1
            etapa = random.choices(ETAPAS, PESOS)[0]
            valor = round(random.uniform(800, 6000), 2) if etapa in ("Proposta", "Ganho") else 0.0
            linhas.append({
                "id_negocio": id_negocio,
                "data_criacao": dia.isoformat(),
                "sdr": random.choice(SDRS),
                "origem": random.choice(ORIGENS),
                "etapa": etapa,
                "valor": valor,
            })
    SAIDA.parent.mkdir(exist_ok=True)
    with SAIDA.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0].keys()))
        w.writeheader()
        w.writerows(linhas)
    print(f"{len(linhas)} negócios fictícios salvos em {SAIDA}")


if __name__ == "__main__":
    main()
