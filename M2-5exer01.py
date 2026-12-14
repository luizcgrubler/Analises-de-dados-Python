# Exercício 1 — Explorando a Tabela
# Mostre as três primeiras linhas, a quantidade de registros e os nomes das colunas. Quantos produtos diferentes existem?
import pandas as pd

df = pd.read_csv("vendas.csv", encoding="utf-8")

nome = "Luis"

print(nome == "Luiz")

## Um sinal de igualdade = é uma atribuição (estou afirmando que aquilo, é aquilo mesmo)
## Dois sinais de igauldade == é uma comparação, estou "perguntando" se uma coisa é igual a outra (nome == "Luis") -> Seria como uma pergunta "nome é igual a Luis?" o programa retorna verdadeiro (True) ou falso (False) 

# Primeiras cinco linhas
print(df.head(3))

# Quantidade de linhas e colunas
print(df.shape)

# Nomes das colunas
print(df.columns)

# Tipos de dados e quantidade de valores preenchidos
df.info()

# Resumo estatístico das colunas numéricas
print(df.describe())



print("--------------------------------------------------------------------")


# Exercício 2 — Selecionando Informações
# Exiba somente produto e valor_total.

import pandas as pd

df = pd.read_csv("vendas.csv", encoding="utf-8")

# O valor de cada venda é a quantidade multiplicada pelo preço unitário:

df["categoria"] = df["categoria"].fillna("Sem Categoria")

df["valor_total"] = df["quantidade"] * df["preco_unitario"]
print(df[["produto", "quantidade", "preco_unitario", "valor_total"]])


# O Pandas faz a operação linha a linha, sem precisarmos escrever um for.


faturamento = df["valor_total"].sum()
unidades = df["quantidade"].sum()
media_por_registro = df["valor_total"].mean()

print(f"Faturamento total: R$ {faturamento:.2f}")
print(f"Unidades vendidas: {unidades}")
print(f"Valor médio por registro: R$ {media_por_registro:.2f}")





faturamento = df["valor_total"].sum()
unidades = df["quantidade"].sum()
media_por_registro = df["valor_total"].mean()
print(f"Faturamento: R$ {faturamento}")
print(f"Qtd. de produtos em Estoque: {unidades}")
print(f"Media p/ registro: R$ {media_por_registro:.2f}")


receita_por_produto = (
    df.groupby("produto")["valor_total"]
    .sum()
    .sort_values(ascending=False)
)

print(receita_por_produto)


df.to_csv("arquivo_analisado.csv", index=False,encoding="utf-8")




print("----------------------------------------------------------------------")





# Exercício 3 — Filtrando Vendas
# Mostre os registros com valor total superior a R$ 20. Depois, filtre apenas os registros de caneta.


import pandas as pd

dados = {
    "produto": ["Caderno", "Caneta", "Lápis"],
    "quantidade": [3, 10, 8]
}

exemplo = pd.DataFrame(dados)
print(exemplo)






unidades_por_produto = (
    df.groupby("produto")["quantidade"]
    .sum()
    .sort_values(ascending=False)
)

print(unidades_por_produto)



print("------------------------------------------------------------------------")




# Exercício 4 — Quantidade por Produto
# Calcule o total de unidades por produto e ordene do maior para o menor. Qual produto lidera?

import pandas as pd

df = pd.read_csv("vendas.csv", encoding="utf-8")



unidades_por_produto = (
    df.groupby("produto")["quantidade"]
    .sum()
    .sort_values(ascending=False)
)

print(unidades_por_produto)




print("-----------------------------------------------------------------------")


# Exercício 5 — Receita por Categoria
# Calcule o faturamento de cada categoria, incluindo Não informada.

import pandas as pd

# Abrindo CSV
df = pd.read_csv("vendas.csv", encoding="utf-8")

#O valor de cada venda é a quantidade multiplicada pelo preço unitário:

df["valor_total"] = df["quantidade"] * df["preco_unitario"]
print(df[["produto", "quantidade", "preco_unitario", "valor_total"]])
#O Pandas faz a operação linha a linha, sem precisarmos escrever um for.

faturamento = df["valor_total"].sum()
unidades = df["quantidade"].sum()
media_por_registro = df["valor_total"].mean()

print(f"Faturamento total: R$ {faturamento:.2f}")
print(f"Unidades vendidas: {unidades}")
print(f"Valor médio por registro: R$ {media_por_registro:.2f}")




print("---------------------------------------------------------------")





# Exercício 6 — Exportando um Filtro
# Salve as vendas com valor total superior a R$ 20 em vendas_acima_20.csv, sem exportar o índice.




import pandas as pd

df = pd.read_csv("vendas.csv", encoding="utf-8")
print(df)

















































































