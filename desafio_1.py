# LOGICA DE PROGRAMAÇÃO
# PASSO 0 - ENTENDER O PROBLEMA
# PASSO 1 - PECORRER TODOS OS ARQUIVOS DA PASTA BASE DE DADOS (PASTA VENDAS)
import os
import pandas as pd
import plotly.express as px
lista_arquivos = os.listdir("C:\\Users\\Daniel\\Desktop\\Daniel\\Vendas")
print(lista_arquivos)


tabela_total = pd.DataFrame()

# PASSO 2 - IMPORTAR AS BASE DE DADOS DE VENDAS 
for arquivo in lista_arquivos:
    # se tem "Vendas" no nome do arquivo, então faça:
    if "Vendas" in arquivo:
        # importar arquivo
        tabela = pd.read_csv(f"C:\\Users\\Daniel\\Desktop\\Daniel\\Vendas\\{arquivo}")
        tabela_total = pd.concat([tabela_total, tabela])


# PASSO 3 - TRATAR OS DADOS (REMOVER COLUNAS DESNECESSÁRIAS, RENOMEAR COLUNAS, ETC)
print(tabela_total)
# PASSO 4 - CALCULAR O PRODUTO MAIS VENDIDO (EM QUANTIDADE)
tabela_produto = tabela_total.groupby("Produto").sum()
tabela_produto = tabela_produto[["Quantidade Vendida"]].sort_values(by="Quantidade Vendida", ascending=False)
print(tabela_produto)
# PASSO 5 - CALCULAR O PRODUTO QUE MAIS FATUROU (EM VALOR)
tabela_total["Faturamento"] = tabela_total["Quantidade Vendida"] * tabela_total["Preco Unitario"]

tabela_faturamento = tabela_total.groupby("Produto").sum()
print(tabela_faturamento[["Faturamento"]].sort_values(by="Faturamento", ascending=False))
# PASSO 6 - CALCULAR A LOJA/CIDADE QUE MAiS FATUROU (EM VALOR) = CRIAR UM GRAFICO/DASHBOARD PARA VISUALIZAR OS RESULTADOS

tabela_loja = tabela_total.groupby("Loja").sum()
tabela_loja = tabela_loja[["Faturamento"]].sort_values(by="Faturamento", ascending=False)
print(tabela_loja)

grafico = px.bar(tabela_loja, x=tabela_loja.index, y="Faturamento")
grafico.write_html("grafico_faturamento.html", auto_open=True)