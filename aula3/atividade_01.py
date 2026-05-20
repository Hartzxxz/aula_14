import pandas as pd
import numpy as np

df_vendas = pd.read_csv('planilha_moveis.csv')

print('\nDADOS OBTIDOS')
print('-' * 100)
print(df_vendas.head())

df_vendas['Total arrecadado'] = (
    df_vendas['Vendidos'] * df_vendas['Preco']
)

print('\nTOTAL ARRECADADO DOS PRODUTOS')
print('-' * 100)
print(df_vendas[['Produto', 'Total arrecadado']].head(10))

array_custo_total = np.array(df_vendas['Total arrecadado'])

print('\nMEDIDAS DE TENDÊNCIA CENTRAL')
print('=' * 30)

media = np.mean(array_custo_total)
mediana = np.median(array_custo_total)

q1 = np.quantile(array_custo_total, 0.25)
q2 = np.quantile(array_custo_total, 0.50)
q3 = np.quantile(array_custo_total, 0.75)

print(f'\nMédia das vendas:  R$ {media:.2f}')
print(f'Mediana das vendas: R$ {mediana:.2f}')

print('\nQUARTIS')
print(f'Q1 (25%): R$ {q1:.2f}')
print(f'Q2 (50%): R$ {q2:.2f}')
print(f'Q3 (75%): R$ {q3:.2f}')