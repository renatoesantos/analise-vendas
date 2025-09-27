import pandas as pd
import matplotlib.pyplot as plt

# Ler o CSV de vendas
df = pd.read_csv("vendas.csv")

# Visualizar primeiras linhas
df.head()

# Remover duplicados
df = df.drop_duplicates()

# Tratar valores ausentes
df["Quantidade"] = df["Quantidade"].fillna(df["Quantidade"].median())
df["Preço"] = df["Preço"].fillna(df["Preço"].mean())

# Remover outliers simples (quantidade muito acima do normal)
df = df[df["Quantidade"] <= 50]

# Criar coluna Receita
df["Receita"] = df["Preço"] * df["Quantidade"]

df.head()

# Estatísticas descritivas
df.describe()

# Receita total por categoria
df.groupby("Categoria")["Receita"].sum()

# Receita total por cliente
df.groupby("Cliente")["Receita"].sum()

# Receita por categoria (barras)
plt.figure(figsize=(8,5))
df.groupby("Categoria")["Receita"].sum().plot(kind="bar", color="skyblue")
plt.title("Receita Total por Categoria (Matplotlib)")
plt.ylabel("Receita (R$)")
plt.show()