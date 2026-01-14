import pandas as pd

df = pd.read_excel('./aula02/vendas_roupas.xlsx')
print(df)
print(df.head(10))

print('total de roupas vendidas ')
print(df[('Unidades Vendidas')].sum())

print('preço medio')
print(df[('Preço por Unidade (R$)')].mean())

print('maios venda ')
print(df['Faturamento Total (R$)'].max())

print('menor venda ')
print(df['Faturamento Total (R$)'].min())

print('baixo nivel de Satisfação ')
Satisfação = df[df['Satisfação'] == 'Baixo']
print(Satisfação)

