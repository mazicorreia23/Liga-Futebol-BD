import os
import sqlite3

DB_NAME = 'liga_futebol.db'  # O nome da tua base de dados SQLite
SQL_FILE = 'construtor.sql'  # O teu ficheiro com os comandos CREATE TABLE

def connect_db():
    """Estabelece a ligação com a base de dados e ativa o suporte a chaves estrangeiras."""
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def insert_defaults(cursor):
    """Insere os teus valores por defeito nas tabelas de futebol, incluindo os treinadores."""
    print("A inserir os dados default de futebol (com treinadores)...")
    
    # 1. Equipas (Nome, Cidade, Treinador)
    # Mapeamento: (nome, cidade, treinador) -> id_equipa é gerado automaticamente (1 a 6)
    equipas = [
        ('Leões FC', 'Lisboa', 'Manuel Bento'),
        ('Águias FC', 'Porto', 'Carlos Carvalhal'),
        ('Tigres FC', 'Braga', 'Artur Jorge'),
        ('Lobos FC', 'Coimbra', 'João Pedro Sousa'),
        ('Falcões FC', 'Faro', 'José Mota'),
        ('Dragões FC', 'Aveiro', 'António Oliveira')
    ]
    cursor.executemany('''
    INSERT OR IGNORE INTO equipa (nome, cidade, treinador) 
    VALUES (?, ?, ?);
    ''', equipas)
    
    # 2. Jogadores
    # Mapeamento: (nome, posicao, idade, id_equipa)
    jogadores = [
        ('Carlos Silva', 'Atacante', 24, 1),
        ('João Pedro', 'Meio Campo', 26, 1),
        ('André Costa', 'Atacante', 22, 2),
        ('Miguel Santos', 'Defesa', 25, 2),
        ('Lucas Mendes', 'Atacante', 20, 3),
        ('Pedro Alves', 'Meio Campo', 28, 4),
        ('Bruno Gomes', 'Atacante', 29, 5),
        ('Fábio Martins', 'Atacante', 23, 6)
    ]
    cursor.executemany('''
    INSERT OR IGNORE INTO jogador (nome, posicao, idade, id_equipa) 
    VALUES (?, ?, ?, ?);
    ''', jogadores)
    
    # 3. Partidas / Jogos
    # Mapeamento: (data, local, id_equipa_casa, id_equipa_fora, golos_casa, golos_fora)
    jogos = [
        ('2026-01-10', 'Lisboa', 1, 2, 2, 1),
        ('2026-01-15', 'Porto', 3, 4, 0, 0),
        ('2026-01-20', 'Braga', 5, 6, 3, 2)
    ]
    cursor.executemany('''
    INSERT OR IGNORE INTO jogo (data, local, id_equipa_casa, id_equipa_fora, golos_casa, golos_fora) 
    VALUES (?, ?, ?, ?, ?, ?);
    ''', jogos)
    
    # 4. Golos
    # Mapeamento: (id_jogo, id_jogador, minuto)
    golos = [
        (1, 1, 10),
        (1, 1, 98),
        (1, 1, 30),
        (1, 1, 55),
        (1, 1, 60),
        (1, 1, 63),
        (1, 3, 70),
        (3, 7, 20),
        (3, 8, 60)
    ]
    cursor.executemany('''
    INSERT OR IGNORE INTO golo (id_jogo, id_jogador, minuto) 
    VALUES (?, ?, ?);
    ''', golos)

    utilizador = [
        ('admin', '123456'),
    ]
    cursor.executemany('''
    INSERT OR IGNORE INTO utilizador (conta, palavra_passe)
    VALUES (?, ?);
    ''', utilizador)

def create_db_from_sql():
    """Verifica se a BD existe. Caso não exista, invoca o criador SQL e insere os defaults."""
    if not os.path.exists(DB_NAME):
        print(f"A base de dados '{DB_NAME}' não foi encontrada.")
        
        if not os.path.exists(SQL_FILE):
            print(f"Erro Crítico: O ficheiro '{SQL_FILE}' não foi encontrado na mesma pasta!")
            return
        
        print(f"A ler o ficheiro '{SQL_FILE}' para estruturar as tabelas...")
        conn = connect_db()
        cursor = conn.cursor()
        
        try:
            with open(SQL_FILE, 'r', encoding='utf-8') as f:
                sql_script = f.read()
            
            # Executa todo o script SQL do teu construtor
            cursor.executescript(sql_script)
            print("Tabelas criadas com sucesso!")
            
            # Executa a inserção dos dados padrão atualizados
            insert_defaults(cursor)
            
            conn.commit()
            print("Base de dados configurada e pronta a usar!")
        except sqlite3.Error as e:
            print(f"Ocorreu um erro ao processar a base de dados: {e}")
            conn.rollback()
        finally:
            conn.close()
    else:
        print(f"A base de dados '{DB_NAME}' já existe. Ligação estabelecida.")

if __name__ == '__main__':
    create_db_from_sql()