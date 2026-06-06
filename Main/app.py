import os
import sys

# Adiciona a pasta raiz (Liga-Futebol-BD) aos locais onde o Python procura ficheiros
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Agora sim, ele já vai encontrar a pasta Database sem erros!
from Database.Link_db import connect_db, create_db_from_sql
from menu import menu

def main():
    # 1. Chama a função que vê se a base de dados existe. Caso contrário, cria e insere dados padrão
    create_db_from_sql()
    
    # 2. Estabelece a ligação e cria o cursor
    connection = connect_db()
    cursor = connection.cursor()
    
    # 3. Arranca o teu menu principal passando o cursor
    menu(cursor)
    
    # 4. Quando o utilizador escolher "5-Sair", fecha as ligações de forma segura
    cursor.close()
    connection.close()
    print("Base de dados fechada com sucesso.")

if __name__ == "__main__":
    main()