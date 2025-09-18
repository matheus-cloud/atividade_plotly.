import plotly.express as px
import pandas as pd

# Ler o arquivo CSV. O ".." diz para o programa procurar o arquivo na pasta acima.
df = pd.read_csv('../ecommerce_estatistica.csv')

# Criar o gráfico de dispersão com as colunas que existem no seu arquivo.
fig = px.scatter(df, x='N_Avaliações', y='Preço', color='Gênero')

# Adicionar um título ao gráfico
fig.update_layout(title_text='Relação entre o número de avaliações e o preço por gênero')

# Exibir o gráfico
fig.show()