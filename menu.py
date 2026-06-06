from Crud.Select.select_queries import listar_todas_equipas, mostrar_jogadores_por_equipa, exibir_partidas, listar_usuarios, jogadores_golo_partida , jogadores_mais_5_golos , usuarios_consultas_periodo
from Crud.Select.select_queries import listar_todas_equipas, mostrar_jogadores_por_equipa, exibir_partidas, listar_usuarios
from Crud.Select.select_queries import partidas_por_local, jogadores_golo_partida, jogadores_mais_5_golos, usuarios_consultas_periodo
from Crud.Select.select_queries import listar_partidas_placar, golos_por_partida_detalhado, pesquisar_jogador_curinga, historico_consultas_usuarios
from Crud.Select.select_queries import partidas_por_local

def menu_consultas_basicas(cursor):
    """Submenu para as consultas básicas."""
    while True:
        print('''
            *** 1. CONSULTAS BÁSICAS ***
            1- Liste todos os times da liga
            2- Mostre os jogadores de um time
            3- Exiba as partidas realizadas
            4- Liste todos os usuários
            5- Voltar ao Menu Principal
                ''')
        try:
            opc = int(input("Escolha uma opção (1 a 5)\n=> "))
            match opc:
                case 1:
                    listar_todas_equipas(cursor)
                    input("\nPressione Enter para continuar...")
                case 2:
                    mostrar_jogadores_por_equipa(cursor)
                    input("\nPressione Enter para continuar...")
                case 3:
                    exibir_partidas(cursor)
                    input("\nPressione Enter para continuar...")
                case 4:
                    listar_usuarios(cursor)
                    input("\nPressione Enter para continuar...")
                case 5:
                    break 
                case _:
                    print("Escolha uma opção válida.")
        except ValueError:
            print("Por favor, introduza um número válido.")

def menu_filtragem_ordenacao(cursor):
    """Submenu para filtragem e ordenação."""
    while True:
        print('''
            *** 2. FILTRAGEM E ORDENAÇÃO ***
            1- Partidas em um determinado local
            2- Jogadores que marcaram gols numa partida específica
            3- Jogadores com mais de 5 gols (Ordem Decrescente)
            4- Usuários que realizaram consultas num período
            5- Voltar ao Menu Principal
                ''')
        try:
            opc = int(input("Escolha uma opção (1 a 5)\n=> "))
            match opc:
                case 1:
                    partidas_por_local(cursor)
                    input("\nPressione Enter para continuar...")
                case 2:
                    jogadores_golo_partida(cursor)
                    input("\nPressione Enter para continuar...")
                case 3:
                    jogadores_mais_5_golos(cursor)
                    input("\nPressione Enter para continuar...")
                case 4:
                    usuarios_consultas_periodo(cursor)
                    input("\nPressione Enter para continuar...")
                case 5:
                    break 
                case _:
                    print("Escolha uma opção válida.")
        except ValueError:
            print("Por favor, introduza um número válido.")

def menu(cursor):
    """O Menu Principal que faz a ponte para os submenus."""
    while True:
        print('''
            ********** MENU PRINCIPAL **********
            1- Consultas Básicas
            2- Filtragem e Ordenação
            3- Consultas Avançadas
            4- Sair
                ''')
        try:
            opc = int(input("Escolha uma opção (1 a 4)\n=> "))
            match opc:
                case 1:
                    menu_consultas_basicas(cursor)
                case 2:
                    menu_filtragem_ordenacao(cursor)
                case 3:
                    menu_consultas_avancadas(cursor)
                case 4:
                    print("Saindo...")
                    break
                case _:
                    print("Escolha uma opção válida.")
        except ValueError:
            print("Por favor, introduza um número válido.")

        
def menu_consultas_avancadas(cursor):
    """Submenu para as consultas avançadas e relatórios."""
    while True:
        print('''
            *** 3. CONSULTAS AVANÇADAS ***
            1- Mostrar placar de todas as partidas
            2- Gols de uma partida específica (com nome do time)
            3- Pesquisar jogador por nome (Filtro Curinga)
            4- Histórico de consultas por usuário (Tipo e Custo)
            5- Voltar ao Menu Principal
                ''')
        try:
            opc = int(input("Escolha uma opção (1 a 5)\n=> "))
            match opc:
                case 1:
                    listar_partidas_placar(cursor)
                    input("\nPressione Enter para continuar...")
                case 2:
                    golos_por_partida_detalhado(cursor)
                    input("\nPressione Enter para continuar...")
                case 3:
                    pesquisar_jogador_curinga(cursor)
                    input("\nPressione Enter para continuar...")
                case 4:
                    historico_consultas_usuarios(cursor)
                    input("\nPressione Enter para continuar...")
                case 5:
                    break 
                case _:
                    print("Escolha uma opção válida.")
        except ValueError:
            print("Por favor, introduza um número válido.")