quantidade_vendedores = input("Quantos vendedores fazem parte da equipe?")
dias = input("Quantidade de dias que serão analisados:")

total_equipe = 0
melhor_equipe = ""
maior_total = 0
maior_venda_dia = 0


for vendedores in range(quantidade_vendedores):
    nome = input("Digite o nome do vendedor:")

    total_vendedor = 0
    folgas = 0

for dia in range(dias):
    venda = float(input("Informar o valor vendido no dia:"))
    if venda == 0:
     folgas += 1

    elif venda < 0:
       input("Valor invalido ")

    else: total_vendedor += venda
    total_equipe += venda

    if venda > maior_venda_dia:
       
     media = total_vendedor / dias

    if total_vendedor > maior_total:
       maior_total = total_vendedor
       melhor_equipe = nome

    print("\nRELATÓRIO DO VENDEDOR")
    print("Nome:", nome)
    print("Total vendido:", total_vendedor)
    print("Média diária:", media)
    print("Dias de folga:", folgas)
 
    print("RELATÓRIO FINAL DA EQUIPE")
    print("Total vendido pela equipe:", total_equipe)
    print("Melhor vendedor:", melhor_equipe)
    print("Maior venda em um único dia:", maior_venda_dia)
    



