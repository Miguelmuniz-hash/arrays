lista_espera = []
while True:
    print("1 - Adicionar um cliente no fim da fila")
    print("2 - Chamar o próximo cliente")
    print("3 - Desistência (remover por nome)")
    print("4 - Mostrar a fila de espera atual")
    print("5 - Fechar o restaurante e encerrar")
    escolha = input("Escolha uma opção: ")
    
    if escolha == "1":
        nome = input("Digite o nome do cliente: ")
        lista_espera.append(nome)
        print(f"Cliente {nome} adicionado com sucesso!")
       
    elif escolha == "2":
        proximo = lista_espera.pop(0)
        print(f"Próximo cliente chamado é: {proximo}")
        
    elif escolha == "3":
        nome_remover = input("Digite o nome do cliente que desistiu: ")
        if nome_remover in lista_espera:
            lista_espera.remove(nome_remover)
            print(f"Cliente {nome_remover} removido da fila.")
        

    elif escolha == "4":
        print(f"Fila de espera atual: {lista_espera}")
    
    elif escolha == "5":
        print("Parabéns, restaurante fechado com sucesso1")
        break

    

    
    

   
