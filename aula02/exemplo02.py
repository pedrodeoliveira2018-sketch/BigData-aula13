import pandas as pd

df = pd.read_excel('./aula02/vendas_eletronicos.xlsx')
print(df.head(10))
print(df[('Faturamento Total (R$)')].max())# maior 
print(df[('Faturamento Total (R$)')].min())# menor 
print(df['Faturamento Total (R$)'].sum())# totalizar a serie 
print(df['Faturamento Total (R$)'].mean())# media dos valoras 


# filtrando os valores acima da media 
media = df ['Faturamento Total (R$)'].mean()
print(df[df['Faturamento Total (R$)']> media])


