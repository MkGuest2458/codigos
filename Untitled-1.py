def aluguel(preco_hora, preco_dia):
    while True:
        tempo = input("Deseja alugar por horas ou por dias? 0 para encerrar \n 1 - Horas \n 2 - Dias \n\n")
        if tempo == "1":
            horas = int(input("Quantas horas deseja alugar o carro? \n"))
            valor = horas * preco_hora
        elif tempo == "2":
            dias = int(input("Quantos dias deseja alugar o carro? \n"))
            valor = dias * preco_dia
        elif tempo == "0":
            print("Encerrando...")
            return
        else:
            print("Entrada inválida. Tente novamente.")
            continue

        print(f"O valor total do aluguel é R$ {valor},00")
        confirmar = input("Deseja confirmar o aluguel? s/n \n")
        if confirmar == "s":
            print("Aluguel confirmado! Obrigado por escolher a Evandrin Locadora Online!")
        else:
            print("Aluguel cancelado. Volte sempre!")
        break


def escolher_modelo(categoria, modelos, preco_hora, preco_dia):
    while True:
        print(f"Qual modelo de {categoria} deseja alugar? 0 para voltar ao menu principal")
        for i, modelo in enumerate(modelos, 1):
            print(f"{i} - {modelo}")
        escolha = input("\n")
        if escolha == "0":
            print("Voltando ao menu principal...")
            return
        elif escolha.isdigit() and 1 <= int(escolha) <= len(modelos):
            print(f"Você escolheu o {modelos[int(escolha)-1]}")
            aluguel(preco_hora, preco_dia)
            break
        else:
            print("Modelo inválido. Tente novamente.")


def main():
    print("---- BEM VINDO A LOCADORA ONLINE EVANDRIN ----")
    print("Aqui você pode alugar o carro dos seus sonhos!")
    print("⚠ PREÇO VARIA POR CATEGORIA ⚠\n")
    print("Preço por hora:\n SUV - R$ 50,00\n SEDAN - R$ 20,00\n HATCH - R$ 15,00\n PICKUP - R$ 40,00\n")
    print("Preço por dia:\n SUV - R$ 300,00\n SEDAN - R$ 170,00\n HATCH - R$ 150,00\n PICKUP - R$ 250,00\n")

    while True:
        categoria = input("Categorias: \n\n 0 - Sair \n 1 - SUV \n 2 - SEDAN \n 3 - HATCH \n 4 - PICKUP \n\n ")
        if categoria == "0":
            print("Encerrando...")
            break
        elif categoria == "1":
            escolher_modelo("SUV",
                            ["Volkswagen T-Cross", "Hyundai Creta", "Jeep Compass", "Honda HR-V",
                             "Volkswagen Tiguan", "Toyota RAV4", "Corolla Cross"],
                            50, 300)
        elif categoria == "2":
            escolher_modelo("SEDAN",
                            ["Toyota Corolla", "Honda Civic", "Volkswagen Jetta", "Ford Focus",
                             "Chevrolet Cruze", "Nissan Sentra", "Hyundai Elantra"],
                            20, 170)
        elif categoria == "3":
            escolher_modelo("HATCH",
                            ["Volkswagen Gol", "Fiat Uno", "Ford Ka", "Chevrolet Onix",
                             "Hyundai HB20", "Renault Sandero", "Nissan March"],
                            15, 150)
        elif categoria == "4":
            escolher_modelo("PICKUP",
                            ["Ford Ranger", "Chevrolet S10", "Toyota Hilux", "Volkswagen Amarok",
                             "Nissan Frontier", "Mitsubishi L200", "Fiat Toro"],
                            40, 250)
        else:
            print("Categoria inválida. Tente novamente...")


if __name__ == "__main__":
    main()
