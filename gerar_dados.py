"""Gera um dataset de vendas 100% fictício em data/vendas.csv."""
from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
N = 5_000

regioes = ["Norte", "Nordeste", "Centro-Oeste", "Sudeste", "Sul"]
categorias = {
    "Eletrônicos": (800, 4000),
    "Móveis": (300, 2500),
    "Vestuário": (50, 400),
    "Alimentos": (10, 150),
    "Livros": (20, 120),
}
canais = ["Loja física", "E-commerce", "Marketplace"]
vendedores = [f"Vendedor {i:02d}" for i in range(1, 21)]

datas = pd.to_datetime("2025-01-01") + pd.to_timedelta(rng.integers(0, 700, N), unit="D")
cat = rng.choice(list(categorias), N, p=[0.2, 0.15, 0.3, 0.25, 0.1])
preco = np.array([rng.uniform(*categorias[c]) for c in cat]).round(2)
qtd = rng.integers(1, 6, N)
desconto = rng.choice([0, 0.05, 0.10, 0.15], N, p=[0.6, 0.2, 0.15, 0.05])

df = pd.DataFrame({
    "pedido_id": np.arange(1, N + 1),
    "data": datas.normalize(),
    "regiao": rng.choice(regioes, N, p=[0.08, 0.22, 0.1, 0.42, 0.18]),
    "canal": rng.choice(canais, N, p=[0.4, 0.4, 0.2]),
    "categoria": cat,
    "vendedor": rng.choice(vendedores, N),
    "quantidade": qtd,
    "preco_unitario": preco,
    "desconto": desconto,
})
df["receita"] = (df.quantidade * df.preco_unitario * (1 - df.desconto)).round(2)
df = df.sort_values("data").reset_index(drop=True)

Path("data").mkdir(exist_ok=True)
df.to_csv("data/vendas.csv", index=False)
print(f"{len(df)} pedidos fictícios gravados em data/vendas.csv")
