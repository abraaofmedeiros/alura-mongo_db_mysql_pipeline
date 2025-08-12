from extract_and_save_data import connect_mongo, create_connect_db, create_connect_collection, load_config, load_mongodb_config
import pandas as pd

def visualize_collection(col):
    for doc in col.find():
        print(doc)

def rename_column(col, col_name, new_name):
    col.update_many({}, {"$rename": {col_name: new_name}})

def select_category(col, category):
    query = {"Categoria do Produto": category}

    lista_doc = []
    for doc in col.find(query):
        lista_doc.append(doc)
    
    return lista_doc

def make_regex(col, regex):
    query = {"Data da Compra": {"$regex": f"{regex}"}}

    lista_doc = []
    for doc in col.find(query):
        lista_doc.append(doc)
    
    return lista_doc

def create_dataframe(lista):
    return pd.DataFrame(lista)

def format_date(df):
    df["Data da Compra"] = pd.to_datetime(df["Data da Compra"], format="%d/%m/%Y")
    df["Data da Compra"] = df["Data da Compra"].dt.strftime("%Y-%m-%d")

    return df

def save_csv(df, path):
    df.to_csv(path, index=False)

if __name__ == "__main__":
    # Conectar ao cluster, banco de dados e collection
    load_config('../conf.env')
    uri = load_mongodb_config()

    client = connect_mongo(uri)
    db = create_connect_db(client, "db_produtos")
    collection = create_connect_collection(db, "produtos")

    # Ler dados do Mongo

    # Renomear campos
    rename_column(collection, "lat", "Latitude")
    rename_column(collection, "lon", "Longitude")

    # Salvando dados da categoria livros
    lista_livros = select_category(collection, "livros")
    df_livros = create_dataframe(lista_livros)
    format_date(df_livros)
    save_csv(df_livros, "../data/tabela_livros.csv")

    # Salvando os dados dos produtos vendidos a partir de 2021
    lista_produtos = make_regex(collection, "/202[1-9]")
    df_produtos = create_dataframe(lista_produtos)
    format_date(df_produtos)
    save_csv(df_produtos, "../data/tabela_produtos_2021_gte.csv")

    # Fechando conexão
    client.close()
