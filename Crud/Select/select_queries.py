import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import sqlite3
from Database.Link_db import connect_db, DB_NAME, SQL_FILE

def listar_todas_equipas(cursor):
    """Executa a query e imprime todos os times diretamente no terminal."""
    cursor.execute("SELECT nome, cidade, treinador FROM equipa;")
    equipas = cursor.fetchall()
    
    if not equipas:
        print("Nenhum time encontrado.")
    else:
        print("\n--- TIMES DA LIGA ---")
        for nome, cidade, treinador in equipas:
            print(f"Time: {nome} | Cidade: {cidade} | Treinador: {treinador}")


# (Mantém a função listar_todas_equipas que já lá está)

def mostrar_jogadores_por_equipa(cursor):
    """Mostra as equipas numeradas, pede escolha e lista os jogadores dessa equipa."""
    # 1. Vamos buscar TODAS as equipas e os seus IDs reais
    cursor.execute("SELECT id_equipa, nome FROM equipa;")
    equipas = cursor.fetchall()
    
    if not equipas:
        print("Nenhuma equipa encontrada na base de dados.")
        return

    # 2. Mostramos as equipas numeradas com o Enumerate
    print("\n--- ESCOLHA A EQUIPA ---")
    for idx, (id_equipa, nome) in enumerate(equipas, start=1):
        print(f"{idx} - {nome}")
        
    try:
        # 3. Pedimos ao utilizador para escolher o número
        escolha = int(input("\nDigite o número da equipa: "))
        
        # Validamos se o número escolhido está dentro da lista visível
        if 1 <= escolha <= len(equipas):
            
            # Subtraímos 1 porque as listas em Python começam no índice 0
            # Apanhamos o id_equipa verdadeiro e o nome da equipa
            id_real = equipas[escolha - 1][0]
            nome_escolhido = equipas[escolha - 1][1]
            
            # 4. Fazemos a query final para mostrar os jogadores apenas dessa equipa
            # Usamos a interrogação (?) para prevenir ataques de injeção SQL (Boas práticas!)
            cursor.execute("SELECT nome, posicao, idade FROM jogador WHERE id_equipa = ?;", (id_real,))
            jogadores = cursor.fetchall()
            
            print(f"\n--- JOGADORES DO {nome_escolhido.upper()} ---")
            if not jogadores:
                print("Esta equipa ainda não tem jogadores registados.")
            else:
                for j_nome, j_posicao, j_idade in jogadores:
                    print(f"Nome: {j_nome} | Posição: {j_posicao} | Idade: {j_idade}")
        else:
            print("Número escolhido não está na lista.")
            
    except ValueError:
        print("Por favor, digite um número inteiro válido.")



def exibir_partidas(cursor):
    """Exibe todas as partidas realizadas cruzando os dados com a tabela de equipas."""
    # Usamos JOIN duas vezes para traduzir os IDs das equipas para os seus Nomes
    query = '''
        SELECT 
            j.data, 
            j.local, 
            ec.nome AS equipa_casa, 
            ef.nome AS equipa_fora, 
            j.golos_casa, 
            j.golos_fora
        FROM jogo j
        JOIN equipa ec ON j.id_equipa_casa = ec.id_equipa
        JOIN equipa ef ON j.id_equipa_fora = ef.id_equipa
        ORDER BY j.data;
    '''
    
    cursor.execute(query)
    partidas = cursor.fetchall()
    
    if not partidas:
        print("Nenhuma partida encontrada na base de dados.")
    else:
        print("\n--- PARTIDAS REALIZADAS ---")
        for data, local, equipa_casa, equipa_fora, golos_casa, golos_fora in partidas:
            print(f"Data: {data} | Local: {local}")
            print(f"Resultado: {equipa_casa} {golos_casa} - {golos_fora} {equipa_fora}")
            print("-" * 50)


def listar_usuarios(cursor):
    """Lista todos os utilizadores registados no sistema, omitindo a palavra-passe."""
    cursor.execute("SELECT id_utilizador, conta FROM utilizador;")
    usuarios = cursor.fetchall()
    
    if not usuarios:
        print("Nenhum utilizador encontrado na base de dados.")
    else:
        print("\n--- UTILIZADORES REGISTADOS ---")
        for id_user, conta in usuarios:
            print(f"ID: {id_user} | Conta de Acesso: {conta}")


def partidas_por_local(cursor):
    """Pede um local ao utilizador e mostra as partidas realizadas lá."""
    local_procurado = input("\nDigite o local da partida (ex: Lisboa, Porto, Braga): ").strip()
    
    # A query é quase igual à de exibir partidas, mas adicionamos o WHERE
    # COLLATE NOCASE faz com que ele ignore maiúsculas/minúsculas na pesquisa
    query = '''
        SELECT 
            j.data, 
            ec.nome AS equipa_casa, 
            ef.nome AS equipa_fora, 
            j.golos_casa, 
            j.golos_fora
        FROM jogo j
        JOIN equipa ec ON j.id_equipa_casa = ec.id_equipa
        JOIN equipa ef ON j.id_equipa_fora = ef.id_equipa
        WHERE j.local COLLATE NOCASE = ?
        ORDER BY j.data;
    '''
    
    cursor.execute(query, (local_procurado,))
    partidas = cursor.fetchall()
    
    if not partidas:
        print(f"\nNão foram encontradas partidas registadas no local: {local_procurado}")
    else:
        print(f"\n--- PARTIDAS EM {local_procurado.upper()} ---")
        for data, equipa_casa, equipa_fora, golos_casa, golos_fora in partidas:
            print(f" Data: {data} |  {equipa_casa} {golos_casa} - {golos_fora} {equipa_fora}")




def jogadores_golo_partida(cursor):
    """Lista as partidas, pede ao utilizador para escolher uma e mostra os marcadores."""
    # 1. Primeiro vamos buscar todas as partidas para construir o menu de escolha
    query_partidas = '''
        SELECT 
            j.id_jogo, 
            j.data, 
            ec.nome AS equipa_casa, 
            ef.nome AS equipa_fora 
        FROM jogo j
        JOIN equipa ec ON j.id_equipa_casa = ec.id_equipa
        JOIN equipa ef ON j.id_equipa_fora = ef.id_equipa
        ORDER BY j.data;
    '''
    cursor.execute(query_partidas)
    partidas = cursor.fetchall()
    
    if not partidas:
        print("Nenhuma partida encontrada na base de dados.")
        return

    # 2. Imprimir as partidas numeradas (o teu truque do enumerate!)
    print("\n--- ESCOLHA A PARTIDA ---")
    for idx, (id_jogo, data, casa, fora) in enumerate(partidas, start=1):
        print(f"{idx} - {data}: {casa} vs {fora}")
        
    try:
        # 3. Pedir a escolha
        escolha = int(input("\nDigite o número da partida para ver os marcadores: "))
        
        if 1 <= escolha <= len(partidas):
            # Extrair o ID verdadeiro e uma descrição amigável do jogo
            id_jogo_real = partidas[escolha - 1][0]
            jogo_desc = f"{partidas[escolha - 1][2]} vs {partidas[escolha - 1][3]}"
            
            # 4. Fazer a query para buscar os jogadores que marcaram golos nesse jogo específico
            query_golos = '''
                SELECT j.nome, g.minuto 
                FROM golo g
                JOIN jogador j ON g.id_jogador = j.id_jogador
                WHERE g.id_jogo = ?
                ORDER BY g.minuto;
            '''
            cursor.execute(query_golos, (id_jogo_real,))
            golos = cursor.fetchall()
            
            print(f"\n--- MARCADORES DA PARTIDA: {jogo_desc} ---")
            if not golos:
                print("Não houve golos registados nesta partida.")
            else:
                for nome_jogador, minuto in golos:
                    print(f" {nome_jogador} Marcou aos {minuto}' minutos")
        else:
            print(" O número escolhido não está na lista.")
            
    except ValueError:
        print(" Por favor, introduza um número inteiro válido.")


def jogadores_mais_5_golos(cursor):
    """Agrupa os golos por jogador e mostra os que têm mais de 5, por ordem decrescente."""
    query = '''
        SELECT j.nome, COUNT(g.id_golo) AS total_golos
        FROM jogador j
        JOIN golo g ON j.id_jogador = g.id_jogador
        GROUP BY j.id_jogador
        HAVING total_golos > 5
        ORDER BY total_golos DESC;
    '''
    cursor.execute(query)
    artilheiros = cursor.fetchall()
    
    print("\n--- ARTILHEIROS (MAIS DE 5 GOLOS) ---")
    if not artilheiros:
        print("Neste momento, ainda não há jogadores com mais de 5 golos no campeonato.")
    else:
        for nome, golos in artilheiros:
            print(f" {nome} | Total de Golos: {golos}")

def usuarios_consultas_periodo(cursor):
    """Pede um período de datas e lista os utilizadores que fizeram consultas nesse intervalo."""
    print("\n--- FILTRO DE CONSULTAS POR PERÍODO ---")
    print("Por favor, insira as datas no formato AAAA-MM-DD (ex: 2026-01-01)")
    
    data_inicio = input("Data de início: ").strip()
    data_fim = input("Data de fim: ").strip()
    
    # Juntamos as 3 tabelas: consulta, utilizador e tipo_consulta
    # Usamos o BETWEEN para filtrar as datas corretamente
    query = '''
        SELECT u.conta, c.data_hora, tc.descricao 
        FROM consulta c
        JOIN utilizador u ON c.id_utilizador = u.id_utilizador
        JOIN tipo_consulta tc ON c.id_tipo = tc.id_tipo
        WHERE c.data_hora BETWEEN ? AND ?
        ORDER BY c.data_hora;
    '''
    
    # Adicionamos as horas para garantir que apanha o dia inicial todo e o dia final todo
    cursor.execute(query, (f"{data_inicio} 00:00:00", f"{data_fim} 23:59:59"))
    consultas = cursor.fetchall()
    
    if not consultas:
        print(f"\nNão foram encontradas consultas registadas entre {data_inicio} e {data_fim}.")
    else:
        print(f"\n--- CONSULTAS ENTRE {data_inicio} E {data_fim} ---")
        for conta, data_hora, tipo in consultas:
            print(f"Data/Hora: {data_hora} |  Utilizador: {conta} |  Tipo: {tipo}")

def listar_partidas_placar(cursor):
    """Lista as partidas apenas com os nomes dos times e o placar exato."""
    query = '''
        SELECT ec.nome AS equipa_casa, ef.nome AS equipa_fora, j.golos_casa, j.golos_fora
        FROM jogo j
        JOIN equipa ec ON j.id_equipa_casa = ec.id_equipa
        JOIN equipa ef ON j.id_equipa_fora = ef.id_equipa
        ORDER BY j.data;
    '''
    cursor.execute(query)
    partidas = cursor.fetchall()
    
    print("\n--- PLACAR DE TODAS AS PARTIDAS ---")
    if not partidas:
        print("Nenhuma partida encontrada.")
    else:
        for casa, fora, golos_casa, golos_fora in partidas:
            print(f" {casa} {golos_casa} x {golos_fora} {fora}")


def golos_por_partida_detalhado(cursor):
    """Lista as partidas para escolha e exibe os golos com jogador e respetiva equipa."""
    cursor.execute('''
        SELECT j.id_jogo, j.data, ec.nome, ef.nome 
        FROM jogo j
        JOIN equipa ec ON j.id_equipa_casa = ec.id_equipa
        JOIN equipa ef ON j.id_equipa_fora = ef.id_equipa
        ORDER BY j.data;
    ''')
    partidas = cursor.fetchall()
    
    if not partidas:
        print("Nenhuma partida encontrada.")
        return

    print("\n--- ESCOLHA A PARTIDA PARA VER OS GOLOS ---")
    for idx, (id_jogo, data, casa, fora) in enumerate(partidas, start=1):
        print(f"{idx} - {data} | {casa} vs {fora}")
        
    try:
        escolha = int(input("\nDigite o número da partida: "))
        if 1 <= escolha <= len(partidas):
            id_jogo_real = partidas[escolha - 1][0]
            
            # Query que junta Golo + Jogador + Equipa
            query_golos = '''
                SELECT jog.nome, e.nome, g.minuto 
                FROM golo g
                JOIN jogador jog ON g.id_jogador = jog.id_jogador
                JOIN equipa e ON jog.id_equipa = e.id_equipa
                WHERE g.id_jogo = ?
                ORDER BY g.minuto;
            '''
            cursor.execute(query_golos, (id_jogo_real,))
            golos = cursor.fetchall()
            
            print("\n--- DETALHE DOS GOLOS ---")
            if not golos:
                print("Zero golos nesta partida.")
            else:
                for nome_jog, nome_equipa, minuto in golos:
                    print(f"⏱ {minuto}' |  {nome_jog} (Clube: {nome_equipa})")
        else:
            print(" Número inválido.")
    except ValueError:
        print(" Digite um número inteiro.")


def pesquisar_jogador_curinga(cursor):
    """Pesquisa jogadores usando um padrão (curinga/LIKE) e mostra os seus dados e equipa."""
    print("\n--- PESQUISA DE JOGADOR (CURINGA) ---")
    termo = input("Digite uma parte do nome do jogador (ex: 'Silva', 'João', 'a'): ").strip()
    
    query = '''
        SELECT j.nome, j.posicao, j.idade, e.nome AS equipa
        FROM jogador j
        JOIN equipa e ON j.id_equipa = e.id_equipa
        WHERE j.nome LIKE ?
        ORDER BY j.nome;
    '''
    # O "%" de cada lado significa: "pode ter qualquer coisa antes e qualquer coisa depois"
    cursor.execute(query, (f"%{termo}%",))
    jogadores = cursor.fetchall()
    
    if not jogadores:
        print(f"Não foram encontrados jogadores com '{termo}' no nome.")
    else:
        print(f"\nResultados para '{termo}':")
        for nome, posicao, idade, equipa in jogadores:
            print(f" {nome} | {posicao} | {idade} anos | Time: {equipa}")


def historico_consultas_usuarios(cursor):
    """Lista os utilizadores e o respetivo histórico de consultas (tipo e custo)."""
    query = '''
        SELECT u.conta, tc.descricao, tc.custo, c.data_hora
        FROM utilizador u
        JOIN consulta c ON u.id_utilizador = c.id_utilizador
        JOIN tipo_consulta tc ON c.id_tipo = tc.id_tipo
        ORDER BY u.conta, c.data_hora;
    '''
    cursor.execute(query)
    historico = cursor.fetchall()
    
    print("\n--- HISTÓRICO DE CONSULTAS DOS UTILIZADORES ---")
    if not historico:
        print("Ainda não há consultas registadas no sistema.")
    else:
        for conta, tipo, custo, data_hora in historico:
            print(f"Usuário: {conta} |  Tipo: {tipo} |  Custo: {custo}€ |  Data: {data_hora}")