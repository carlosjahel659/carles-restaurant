#Sistema de colas retroalimentado
#IMPORTAR BIBLIOTECAS
import math
def simular_sistemas():
    print("====== Simulador de colas retroalimentado =====")
    #1. ENTRADA DE DATOS
    md=int(input("Ingresa la cantidad de mesas ocupadas: "))
    #LISTA DE OCUPANTES POR MESA
    asientos_por_mesa=[]
    for i in range (1,md+1):
        asientos=int(input(f"Asientos ocupados en la mesa {i}="))
        asientos_por_mesa.append(asientos)
    #COLA ACTUAL
    cola_act=sum(asientos_por_mesa)
    #PARAMETROS DE OPERACION
    #CANTIDAD DE SERVIDORES
    c=int(input("Ingresa el número de meseros disponibles(c): "))
    #TASA DE LLEGADA
    lamb=float(input("Ingresar la tasa de llegada de clientes por hora(lambda): "))
    #TASA DE SERVICIO
    mu=float(input("Ingresa la tasa de servicio por hora (mu): "))
    #BUCLE DE RETROALIMENTACION
    while True:
        print("\n"+"="*55)
        print(f"ESTADO ACTUAL: {md} mesas ocupadas - {cola_act} clientes en mesa")
        print(f"Parametros ---> meseros(c): {c} Llegada (Lambda): {lamb} Servicio(mu): {mu}")
        print("="*55)
        #FACTOR DE OCUPACIÓN
        fo=lamb/(c*mu)
        #MODELO DE 1 SERVIDOR (M/M/1)
        print("\n --- Referencia con 1 mesero (M/M/1)")
        if lamb<mu:
            lq=(lamb**2)/(mu*(mu-lamb))
            wq=lq/lamb
            print(f"Clientes en cola(Lq): {lq:.2f} Clientes")
            print(f"Tiempo en cola (Wq): {wq*60:.2f} minutos")
        else:
            print("Con un solo mesero el sistema colapsa(lambda>=mu)")

        #MODELO DE MULTIPLES SERVIDORES
        print(f"\n --- Resultados con {c} meseros (M/M/{c})")
        if fo<1:
            print(f"Estado del sistema: operando estable al {fo*100:.2f}%")
            #PROBABILIDAD DE SISTEMA VACIO
            suma=sum(((lamb/mu)**x)/math.factorial(x) for x in range (c))
            po=1/(suma+(((lamb/mu)**c)/math.factorial(c))*((c*mu)/(c*mu-lamb)))
            print(f"Probabilidad de Sistema vacio(P0): {po*100:.2f}%")
            #Clientes y tiempo promedio en cola (Lq y Wq)
            lq=(po*((lamb/mu)**c)*fo)/(math.factorial(c)*(1-fo)**2)
            wqq=lq/lamb
            print(f"Clientes en cola(Lq): {lq:.2f} Clientes")
            print(f"Tiempo promedio en cola(Wq): {wqq*60:.2f} minutos")
            #retroalimentacion segun ocupacion
            if fo > 0.8:
                print("\n Retroalimentacion: Alerta de congestion (>80%), se recomienda aumentar meseros")
            else:
                print("\n Retroalimentacion: El sistema opera en un rango saludable (<80%)")
        else:
            meseros_min = math.floor(lamb / mu) + 1
            print(f"Estado: ¡SISTEMA COLAPSADO! Ocupacion al {fo * 100:.2f}% (p >= 100%)")
            print(
                f"Retroalimentacion: La fila crecera infinitamente, "
                f"necesitas {meseros_min} meseros para estabilizarlo"
            )

        #menu de Retroalimentacion
        print("\n Deseas retroalimentacion del sistema ajustando algun parametro?")
        print("1. cambiar numero de meseros (c)")
        print("2. cambiar tasa de llegada (lambda) o de servicio (mu)")
        print("3. actualizar mesas ocupadas y comensales")
        print("4. finalizar simulacion")

        opcion = int(input("Selecciona una opcion (1-4): "))
        if opcion == 1:
            c = int(input("Nuevo numero de meseros (c): "))
        elif opcion == 2:
            lamb = float(input("Nueva tasa de llegada (lambda): "))
            mu = float(input("Nueva tasa de servicio (mu): "))
        elif opcion == 3:
            md = int(input("Nueva cantidad de mesas ocupadas: "))
            asientos_por_mesa = [int(input(f"Asientos ocupados mesa {i}: ")) for i in range(1, md + 1)]
            cola_act = sum(asientos_por_mesa)
        elif opcion == 4:
            print("Simulacion finalizada")
            break
        else:
            print("Opcion invalida, volviendo a calcular con los mismos datos")

if __name__ == "__main__":
    simular_sistemas()