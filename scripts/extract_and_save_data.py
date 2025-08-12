from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
import requests

import os
from dotenv import load_dotenv

def load_config(env_path):
    if not os.path.exists(env_path):
        raise FileNotFoundError(f"Arquivo .env não encontrado em: {env_path}")
    
    load_dotenv(dotenv_path=env_path)

def load_mongodb_config():
    host = os.environ["MONGODB_HOST"]
    username = os.environ["MONGODB_USERNAME"]
    password = os.environ["MONGODB_PASSWORD"]
    options = os.environ["MONGODB_OPTIONS"]

    uri = f"mongodb+srv://{username}:{password}@{host}/?{options}"
    # print(uri)
    
    return uri

def connect_mongo(uri):
    # Create a new client and connect to the server
    client = MongoClient(uri, server_api=ServerApi('1'))

    # Send a ping to confirm a successful connection
    try:
        client.admin.command('ping')
        print("Pinged your deployment. You successfully connected to MongoDB!")

        return client
    except Exception as e:
        print(e)

def create_connect_db(client, db_name):
    db = client[db_name]

    print(f"Conexão com database {db_name} realizada.")
    return db

def create_connect_collection(db, col_name):
    collection = db[col_name]

    print(f"Conexão com collection {col_name} realizada.")
    return collection

def extract_api_data(url):
    response = requests.get(url)

    print(f"Extração via api realizada com sucesso: {len(response.json())} objetos extraídos.")
    return response.json()

def insert_data(col, data):
    docs = col.insert_many(data)

    print(f"Inserção de dados realizada com sucesso: {len(docs.inserted_ids)} objetos inseridos.")
    return len(docs.inserted_ids)

if __name__ == "__main__":
    # Definir configurações de conexão
    load_config('../conf.env')
    uri = load_mongodb_config()

    # Realizar conexão
    client = connect_mongo(uri)

    # Criar/Conectar banco de dados
    db = create_connect_db(client, "db_produtos")

    # Criar/Conectar collection
    collection = create_connect_collection(db, "produtos")

    # Extrair dados
    api_url = 'https://labdados.com/produtos'
    data = extract_api_data(api_url)

    # Inserir os dados API no banco de dados
    insert_data(collection, data)

    # Encerrando conexão
    client.close()