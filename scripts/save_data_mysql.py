import mysql.connector
import pandas as pd
from extract_and_save_data import load_config
import os


def connect_mysql(hostname, username, password):
    try:
        cnx = mysql.connector.connect(
            host=hostname,
            user=username,
            password=password
        )  

    except Exception as e:
        print(e)
    
    else:
        print(f"Conexão a {hostname} realizada com sucesso")
        
        return cnx
    
def create_cursor(cnx):
    return cnx.cursor()

def create_database(cursor, db_name):
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")

def show_databases(cursor):
    cursor.execute("SHOW DATABASES;")

    for db in cursor:
        print(db)

def create_product_table(cursor, db_name, tb_name):
    cursor.execute(f"""
        CREATE TABLE IF NOT EXISTS {db_name}.{tb_name}(
                id VARCHAR(100),
                Produto VARCHAR(100),
                Categoria_Produto VARCHAR(100),
                Preco FLOAT(10,2),
                Frete FLOAT(10,2),
                Data_Compra DATE,
                Vendedor VARCHAR(100),
                Local_Compra VARCHAR(100),
                Avaliacao_Compra INT,
                Tipo_Pagamento VARCHAR(100),
                Qntd_Parcelas INT,
                Latitude FLOAT(10,2),
                Longitude FLOAT(10,2),

                PRIMARY KEY (id)
        );
    """)

    print(f"Tabela {db_name}.{tb_name} criada com sucesso!")

def show_tables(cursor, db_name):
    cursor.execute(f"USE {db_name};")
    cursor.execute("SHOW TABLES;")

    for tb in cursor:
        print(tb)

def read_csv_to_df(path):
    df = pd.read_csv(path)
    return df

def add_product_data(cnx, cursor, df, db_name, tb_name):
    lista_dados = [tuple(row) for i, row in df.iterrows()]
    
    sql = f"INSERT INTO {db_name}.{tb_name} VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);"

    cursor.executemany(sql, lista_dados)
    cnx.commit()

    print(cursor.rowcount, "dados inseridos")

if __name__ == "__main__":
    # Configurações iniciais
    load_config("../conf.env")

    # Conectar ao banco de dados
    hostname = os.environ['DB_HOST']
    username = os.environ['DB_USERNAME']
    password = os.environ['DB_PASSWORD']

    cnx = connect_mysql(hostname, username, password)
    cursor = create_cursor(cnx)

    # Criar banco de dados
    db_name = 'dbprodutos'

    create_database(cursor, db_name)
    show_databases(cursor)

    # Criar tabela
    tb_name = 'tb_produtos'

    create_product_table(cursor, db_name, tb_name)
    show_tables(cursor, db_name)

    # Ler dados CSV
    path = '../data/tabela_livros.csv'
    df_produtos = read_csv_to_df(path)

    # Adicionar dados no banco de dados
    add_product_data(cnx, cursor, df_produtos, db_name, tb_name)

    # Fechando conexão
    cursor.close()
    cnx.close()