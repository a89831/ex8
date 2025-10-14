#!/usr/bin/env python3
 
if __name__ == "__main__":
 
    print("=== Conversor Universal ===\n")
    print("1) Unidades métricas (comprimento)")
    print("2) Unidades volumétricas")
 
    op1 = int(input("> "))
 
    # -----------------------------
    # CONVERSÕES DE COMPRIMENTO
    # -----------------------------
    if op1 == 1:
        print("\nEscolha a conversão:")
        print("1) m -> km")
        print("2) km -> m")
        print("3) m -> mm")
        print("4) mm -> m")
 
        op2 = int(input("> "))
 
        if op2 == 1:
            x = float(input("m = "))
            print(f"km = {x / 1000}")
        elif op2 == 2:
            x = float(input("km = "))
            print(f"m = {x * 1000}")
        elif op2 == 3:
            x = float(input("m = "))
            print(f"mm = {x * 1000}")
        elif op2 == 4:
            x = float(input("mm = "))
            print(f"m = {x / 1000}")
        else:
            print("Opção incorreta.")
 
    # -----------------------------
    # CONVERSÕES DE VOLUME
    # -----------------------------
    elif op1 == 2:
        print("\nEscolha a conversão:")
        print("1) l -> ml")
        print("2) ml -> l")
 
        op2 = int(input("> "))
 
        if op2 == 1:
            x = float(input("l = "))
            print(f"ml = {x * 1000}")
        elif op2 == 2:
            x = float(input("ml = "))
            print(f"l = {x / 1000}")
        else:
            print("Opção incorreta.")
 
    else:
        print("Opção incorreta.")