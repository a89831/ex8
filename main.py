#!/usr/bin/env python3
from metricas import menu_comprimento
from volumetricas import menu_volume
 
 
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
 
 
if __name__ == "__main__":
    main()