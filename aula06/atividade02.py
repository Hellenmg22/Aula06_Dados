from sqlalchemy import create_engine
import pandas as pd 

host = 'localhost'
user = 'root'
password = ''
database = 'bd_pedidos'

engine = create_engine(
    f'mysql+pymysql://{user}:{password}@{host}/{database}'
)

try: 
    df_clientes = pd.read_sql('tb_clientes', engine)
    df_itens = pd.read_sql('tb_itens', engine)
    df_pedidos = pd.read_sql('tb_pedidos', engine)
    df_produtos = pd.read_sql('tb_produtos', engine)

except Exception as e:
    print(f'Erro na conexão: {e}')

try:
    df_merge1 = pd.merge(df_clientes, df_pedidos, on='codigo_cliente')
    df_merge2 = pd.merge(df_merge1, df_itens, on='codigo_pedido')
    df_dados = pd.merge(df_merge2, df_produtos, on='codigo_produto')
   
    filtro = (
         (df_dados['cidade'] >= 'Sao Paulo') | 
         (df_dados['cidade'] <= 'Curitiba')
    )
    
    df_comprado = df_dados[filtro]

    print('\nRelatório de Pedidos:')
    print(
         df_comprado[
             [
                 'codigo_cliente', 'nome', 'sobrenome',
                 'cidade', 'codigo_pedido', 'data_pedido', 
                 'codigo_produto', 'valor'
             ]            
         ]
     )

except Exception as e: 
    print(f'Erro ao relacionar os dados: {e}')   