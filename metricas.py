#!/usr/bin/env python3
 
# ---------------------------------------

# Funções de conversão

# ---------------------------------------
 
def converter_metros_para_km(valor):

    return valor / 1000
 
def converter_km_para_metros(valor):

    return valor * 1000
 
def converter_metros_para_mm(valor):

    return valor * 1000
 
def converter_mm_para_metros(valor):

    return valor / 1000
 
def converter_litros_para_ml(valor):

    return valor * 1000
 
def converter_ml_para_litros(valor):

    return valor / 1000
 
 
# ---------------------------------------

# Menus de conversão

# ---------------------------------------
 
def menu_comprimento():

    print("\nEscolha a conversão:")

    print("1) m -> km")

    print("2) km -> m")

    print("3) m -> mm")

    print("4) mm -> m")
 
    opcao = int(input("> "))
 
    if opcao == 1:

        x = float(input("m = "))

        print(f"km = {converter_metros_para_km(x)}")

    elif opcao == 2:

        x = float(input("km = "))

        print(f"m = {converter_km_para_metros(x)}")

    elif opcao == 3:

        x = float(input("m = "))

        print(f"mm = {converter_metros_para_mm(x)}")

    elif opcao == 4:

        x = float(input("mm = "))

        print(f"m = {converter_mm_para_metros(x)}")

    else:

        print("Opção incorreta.")
 
 
def menu_volume():

    print("\nEscolha a conversão:")

    print("1) l -> ml")

    print("2) ml -> l")
 
    opcao = int(input("> "))
 
    if opcao == 1:

        x = float(input("l = "))

        print(f"ml = {converter_litros_para_ml(x)}")

    elif opcao == 2:

        x = float(input("ml = "))

        print(f"l = {converter_ml_para_litros(x)}")

    else:

        print("Opção incorreta.")
 
 
# ---------------------------------------

# Programa principal

# ---------------------------------------
 
def main():

    print("=== Conversor Universal ===\n")

    print("1) Unidades métricas (comprimento)")

    print("2) Unidades volumétricas")
 
    op = int(input("> "))
 
    if op == 1:

        menu_comprimento()

    elif op == 2:

        menu_volume()

    else:

        print("Opção incorreta.")
 
 
# ---------------------------------------

# Execução do programa

# ---------------------------------------
 
if __name__ == "__main__":

    main()

 
# metricas.py
 
def converter_metros_para_km(valor):

    return valor / 1000
 
def converter_km_para_metros(valor):

    return valor * 1000
 
def converter_metros_para_mm(valor):

    return valor * 1000
 
def converter_mm_para_metros(valor):

    return valor / 1000
 
 
def menu_comprimento():

    print("\n=== Conversões Métricas ===")

    print("1) m -> km")

    print("2) km -> m")

    print("3) m -> mm")

    print("4) mm -> m")
 
    opcao = int(input("> "))
 
    if opcao == 1:

        x = float(input("m = "))

        print(f"km = {converter_metros_para_km(x)}")

    elif opcao == 2:

        x = float(input("km = "))

        print(f"m = {converter_km_para_metros(x)}")

    elif opcao == 3:

        x = float(input("m = "))

        print(f"mm = {converter_metros_para_mm(x)}")

    elif opcao == 4:

        x = float(input("mm = "))

        print(f"m = {converter_mm_para_metros(x)}")

    else:

        print("Opção incorreta.")

 