# volumetricas.py
 
def converter_litros_para_ml(valor):
    return valor * 1000
 
def converter_ml_para_litros(valor):
    return valor / 1000
 
 
def menu_volume():
    print("\n=== Conversões Volumétricas ===")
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