'''

Welcome to GDB Online.
GDB online is an online compiler and debugger tool for C, C++, Python, Java, PHP, Ruby, Perl,
C#, OCaml, VB, Swift, Pascal, Fortran, Haskell, Objective-C, Assembly, HTML, CSS, JS, SQLite, Prolog.
Code, Compile, Run and Debug online from anywhere in world.

'''
# lista de categorias
categorias = ["Açougue", "Limpeza", "Padaria", "Mercearia"]

#percorre cada categoria usando for 
for categoria in categorias:

    print(f"\nCategoria: {categoria}")
    
    soma = 0
    quantidade = 0
    
    #recebe os preços usando while
    while True:
        preço = float(input("Digite o preço do produto: "))
        
        #encerra se for 0 ou negativo
        if preço <= 0: 
            break 
        
        soma += preço 
        quantidade += 1
        
    #calcula a média 
    if quantidade > 0:
        media = soma / quantidade
        print(f"Média de preços da categoria {categoria}: R$ {media:.2f}")
    else: 
        print("Nenhum preço válido foi informado")
        
