import pandas as pd




data = {'nome':['Maria' ,'joão','Isabela'],
        'idade':[20,42,39],
        'genero':['f','m','f'],
        'Altura':[1.65,1.74,1.8]
 }



print(data)

df = pd.DataFrame(data)
print(df)
print(df['nome'])