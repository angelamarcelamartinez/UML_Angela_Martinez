r1_personas=0
r2_personas=0
r3_personas=0
r4_personas=0
r5_personas=0

tarifa=2000

print("Selecione LA RUTA que desee")
print("--------------------\n")
print("1.LA RUTA 1, PANAMERICANA,CENTRO COMERCIAL AQUA, LA ESTACION, UNIVERSIDAD DE IBAGUE")
print("2.LA RUTA 2, PISCINAS OLIMPICAS,CENTRO COMERCIAL LA QUINTA, CATEDRAL, LA CUN")
print("3.LA RUTA 8, PISCINAS OLIMPICAS,CENTRO COMERCIAL LA QUINTA, CATEDRAL, PANOPTICO")
print("4.LA RUTA 21, MULTICENTRO, MERCACENTRO,SUTIPLAZA, EL SALADO")
print("5.LA RUTA 40, PISCINAS OLIMPICAS,CATEDRAL, CALLE 15,RICAURTE")
print("--------------------\n")
print("6.SALIR")
print("--------------------\n")

opc=int(input("Ingrese una opcion:_"))
while opc !=6:
    match opc:
       case 1:
           print("RUTA 1")
           if r1_personas <=30:
              r1_personas=r1_personas+1
              print(f"Persona subió a Ruta 1 - paga $",tarifa)
           else: 
              print("LA RUTA 1 ESTA LLENA")
       case 2:
           print("RUTA 2")
           if r2_personas<=30:
              r2_personas=r2_personas+1
              print(f"Persona subió a Ruta 2 - paga $",tarifa)
       case 3:
          print("RUTA 8")
          if r3_personas<=30:
             r3_personas=r3_personas+1
             print(f"Persona subió a Ruta 8 - paga $",tarifa)
       case 4:
          print("RUTA 21")
          if r4_personas<=30:
             r4_personas=r4_personas+1
             print(f"Persona subió a Ruta 21 - paga $",tarifa)
       case 5:
          print("RUTA 40")
          if r5_personas<=30:
             r5_personas=r5_personas+1
             print(f"Persona subió a Ruta 40 - paga $",tarifa)
       case _:
          print("opción invalida")
    opc=int(input("Ingrese una opcion:_"))
print("Usted salio")

print("\n===== RESULTADOS =====")
print(f"Ruta 1 -> {r1_personas} personas | Ganancia: ${r1_personas * tarifa}")
print(f"Ruta 2 -> {r2_personas} personas | Ganancia: ${r2_personas * tarifa}")
print(f"Ruta 8 -> {r3_personas} personas | Ganancia: ${r3_personas * tarifa}")
print(f"Ruta 21 -> {r4_personas} personas | Ganancia: ${r4_personas * tarifa}")
print(f"Ruta 40-> {r5_personas} personas | Ganancia: ${r5_personas * tarifa}")
print("\nFin del programa.")
