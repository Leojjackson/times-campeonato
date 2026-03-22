from time import sleep
# Inscrição de times no campeonato

inscritos = []
proximo_id = 1
def cadastrar(id_atual):
    '''

    :param id_atual: mostra o id do cadastro
    :return: retorna o id do time cadastrado

    '''
    novoTime = str(input('Digite o nome do Time: ')).upper()
    try:
        nJogadores = int(input("Quantidade de Jogadores: "))
    except  ValueError:
        print('Por favor, Digite um valor inteiro!')
        return id_atual
    times = {
        'Time': novoTime,
        'Jogadores': nJogadores,
        'Id': id_atual
    }
    inscritos.append(times)
    print(inscritos)
    print()
    print(f'Time {novoTime} cadastrado com sucesso! com id: {id_atual}')

    return id_atual + 1

def listar():
    if len(inscritos) == 0:
        print("\033[31mNão existem times Cadastrados ainda!")
        print("Retornando ao menu principal...\033[m")
        sleep(3)
    else:
        print('-----------TIMES CADASTRADOS-----------')
        for time in inscritos:
            print(f"\033[2;34mID: {time['Id']} | Nome: {time['Time']} | Jogadores: {time['Jogadores']}\033[m")
        print('---------------------------------------')


def deletar():
    if not inscritos:
        print("\033[31mNão há times cadastrados para deletar!\033[m")
        return

    print('-' * 10)
    print(f"Times Cadastrados:")
    for time in inscritos:
        print(f"{time['Id']} -> {time['Time']}")

    print('-' * 10)

    try:
        id_deletar = int(input('Selecione o ( ID ) do TIME a sair do cadastro: '))

        # 1. Criamos uma variável para guardar o time que encontramos
        time_encontrado = None

        # 2. Percorremos a lista para achar o dicionário que tem esse ID
        for time in inscritos:
            if time['Id'] == id_deletar:
                time_encontrado = time
                break # Encontramos, podemos parar o loop

        # 3. Se encontramos, removemos da lista FORA do loop anterior
        if time_encontrado:
            inscritos.remove(time_encontrado)
            print(f"\033[34mO time {time_encontrado['Time']} foi removido com sucesso!\033[m")
        else:
            print("\033[31mID não encontrado!\033[m")

    except ValueError:
        print("\033[31mErro: Digite um número inteiro correspondente ao ID!\033[m")




while True:
        print(f'''
        ------------------------------
        1) Cadastrar um novo time
        2) Listar Os times cadastrados
        3) Deletar um time cadastrado
        4) Sair
        ------------------------------
            ''')

        try:
            opcao = int(input("Escolha uma das opcoes a acima: "))
        except (ValueError):
            print('\033[31mPor favor, Digite um valor inteiro!\033[m')
            sleep(1.2)
        else:
            if opcao == 1:
                proximo_id = cadastrar(proximo_id)
            elif opcao == 2:
                listar()
                sleep(3)
            elif opcao == 3:
                deletar()
            elif opcao == 4:
                print("Finalizando o programa...")

                sleep(1.5)
                print("Até logo!")
                sleep(2.5)
                break
