from sqlalchemy import create_engine
import pandas as pd 

host = 'localhost'
user = 'root'
password = ''
database = 'bd_biblioteca02'

# URL de conexão com banco 
engine = create_engine(
    f'mysql+pymysql://{user}:{password}@{host}/{database}'
)

# Obtendo os dados do banco
try: 
    # lendo as tabelas
    df_usuarios = pd.read_sql('tb_usuarios', engine)
    df_livros = pd.read_sql('tb_livros', engine)
    df_itens_alugados = pd.read_sql('tb_itens_alugados', engine)
    df_alugados = pd.read_sql('tb_alugados', engine)
    # print(df_alugados)

except Exception as e:
    print(f'Erro na conexão: {e}')
    
# Relacionando dataframes
try:
    # Livros com itens
    df_merge1 = pd.merge(df_livros, df_itens_alugados, on='id_livro')
    
    # Quando as séries forem de nomes diferentes
    # df_merge1 = pd.merge(
    #     df_livros, 
    #     df_itens_alugados, 
    #     left_on='codigo_livro', 
    #     right_on='livro_codigo'
    # )
    
    # Resultado com alugados
    df_merge2 = pd.merge(df_merge1, df_alugados, on='id_aluguel')
    # print(df_merge2)
    
    # Resultado atual (merge1 e alugados) com usuários 
    df_dados = pd.merge(df_merge2, df_usuarios, on='id_usuario')
    # print(df_dados)

    # filtro = (
    #     (df_dados['data_devolucao'] >= '2024-11-01') & 
    #     (df_dados['data_devolucao'] <= '2024-11-30')
    #

    # print(filtro)
    # df_novembro = df_dados[filtro]
    # print(df_novembro)

    df_novembro = df_dados.query(
        'data_devolucao >= "2024-11-01" and data_devolucao <= "2024-11-30"'
    )

    print('\nRelatório de Livros alugados em novembro:')
    print(
        df_novembro[
            [
                'id_usuario', 'nome', 'cidade',
                'id_aluguel', 'data_aluguel', 'data_devolucao', 'valor',
                'id_livro', 'titulo'
            ]            
        ]
    )

except Exception as e: 
    print(f'Erro ao relacionar os dados: {e}')