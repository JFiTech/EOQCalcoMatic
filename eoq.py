"""EOQ Calculator Module

This module provides functions to calculate Economic Order Quantity (EOQ) and related inventory metrics.
It supports basic EOQ, EOQ with discounts, EOQ with shortages, and Economic Production Quantity (EPQ).
The module includes user prompts for input and displays results in a formatted manner.
"""
import math

def show_banner():
    """Prints out the program's name as a banner"""
    print(r"""
    ╔═══════════════════════════════════════════════════════════════════════╗
    ║  ███████╗ ██████╗  ██████╗  ██████╗ █████╗ ██╗      ██████╗ ██████╗   ║
    ║  ██╔════╝██╔═══██╗██╔═══██╗██╔════╝██╔══██╗██║     ██╔════╝██╔═══██╗  ║
    ║  █████╗  ██║   ██║██║   ██║██║     ███████║██║     ██║     ██║   ██║  ║
    ║  ██╔══╝  ██║   ██║██║▄▄ ██║██║     ██╔══██║██║     ██║     ██║   ██║  ║
    ║  ███████╗╚██████╔╝╚██████╔╝╚██████╗██║  ██║███████╗╚██████╗╚██████╔╝  ║
    ║  ╚══════╝ ╚═════╝  ╚══▀▀═╝  ╚═════╝╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚═════╝   ║
    ║                                                                       ║
    ║            ███╗   ███╗ █████╗ ████████╗██╗ ██████╗                    ║
    ║            ████╗ ████║██╔══██╗╚══██╔══╝██║██╔════╝                    ║
    ║            ██╔████╔██║███████║   ██║   ██║██║                         ║
    ║            ██║╚██╔╝██║██╔══██║   ██║   ██║██║                         ║
    ║            ██║ ╚═╝ ██║██║  ██║   ██║   ██║╚██████╗                    ║
    ║            ╚═╝     ╚═╝╚═╝  ╚═╝   ╚═╝   ╚═╝ ╚═════╝                    ║
    ║                                                                       ║
    ║         ██████╗  ██████╗  ██████╗  ██████╗                            ║
    ║         ╚════██╗██╔═████╗██╔═████╗██╔═████╗                           ║
    ║          █████╔╝██║██╔██║██║██╔██║██║██╔██║                           ║
    ║         ██╔═══╝ ████╔╝██║████╔╝██║████╔╝██║                           ║
    ║         ███████╗╚██████╔╝╚██████╔╝╚██████╔╝                           ║
    ║         ╚══════╝ ╚═════╝  ╚═════╝  ╚═════╝                            ║
    ║                                                                       ║
    ╚═══════════════════════════════════════════════════════════════════════╝
    """)

def select_eoq_type_prompt() -> str:
    """Prompts the user to select an EOQ type"""
    print("=" * 50, "\n")

    prompt = "Ingrese el número relacionado a la opción del tipo \
de EOQ que desea calcular:\n"

    options = {1:"EOQ Básico",
                2:"EOQ con descuentos",
                3:"EOQ con faltantes",
                4:"EPQ"}

    print("Opciones: \n")
    for key, value in options.items():
        print(f"{key}. {value}")

    print("\n" + "=" * 50, "\n")

    while True:
        choice = input(prompt)
        if choice not in [str(k) for k in options]:
            print(f"La opción '{choice}' es incorrecta.")
            print("=" * 50, "\n")
            continue
        print(f"Eligió la opción '{choice}'.\n")
        print("=" * 50, "\n")
        return choice

def lead_time_prompt() -> str:
    """Prompts the user for the Lead Time"""
    print("=" * 50, "\n")
    print("¿Desea ingresar el Lead Time (LT)?\n")

    options = {1:"Si",
                2:"No"}

    print("Opciones: ")
    for key, value in options.items():
        print(f"{key}. {value}")

    print("\n" + "=" * 50, "\n")

    while True:
        choice = input("Ingrese el número relacionado a la opción deseada: ")
        if choice not in [str(k) for k in options]:
            print(f"La opción '{choice}' es incorrecta.")
            print("=" * 50, "\n")
            continue
        print(f"Eligió la opción '{choice}'.\n")
        print("=" * 50, "\n")
        return choice

def eoq_basic(D, S, H, lt, d, periodo) -> dict:
    """Calculates the basic EOQ"""
    eoq = math.sqrt((2 * float(D) * float(S)) / float(H))
    # Número de pedidos por año
    N = (float(D) / float(eoq))
    # Tiempo entre pedidos
    T = float(periodo) / float(N)

    if lt is not None:
        # Punto de reorden (ROP)
        rop = float(d) * float(lt)
    else:
        rop = "No aplica"

    return {
        'eoq': eoq,
        'N': N,
        'T': T,
        'rop': rop
    }

def eoq_discounts(D, S, H):
    """Calcualtes the EOQ with discounts"""
    eoq_discount = math.sqrt((2 * D * S) / H)
    pass

def main() -> None:
    show_banner()
    selected_eoq_type = select_eoq_type_prompt()

    print("Variables a ingresar:\n")
    D = input("Ingrese el valor para D (demanda): ")
    S = input("Ingrese el valor para S (costo por pedido): ")
    H = input("Ingrese el valor para H (costo de mantener una unidad en inventario): ")
    periodo = input("Ingrese el valor del periodo: ")

    if selected_eoq_type == "1":
        if lead_time_prompt() == "1":
            lt = input("Ingrese el valor para LT (Lead Time — tiempo de entrega del proveedor): ")
            d = input("Ingrese el valor para d (demanda promedio por periodo): ")
        else:
            lt = None
            d = None

        eoq_return_value = eoq_basic(D, S, H, lt, d, periodo)

        print("=" * 50)
        print(f"EOQ = {eoq_return_value['eoq']:.2f}")
        print(f"Número de pedidos por año = {eoq_return_value['N']:.2f}")
        print(f"Tiempo entre pedidos = {eoq_return_value['T']:.2f}")
        print(f"Punto de reorden (ROP) = {eoq_return_value['rop']}")
        print("=" * 50)

    elif selected_eoq_type == "2":
        eoq_discounts(D, S, H)
    elif selected_eoq_type == "3":
        pass
    else:
        pass

if __name__ == "__main__":
    main()
