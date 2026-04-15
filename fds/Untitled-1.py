COMIDA = int(input("Ingrese el total de la comida: 1000"))
BEBIDA_SA = int(input("Ingrese el total de la bebida sin alcohol: 500"))
BEBIDA_CA = int(input("Ingrese el total de la bebida con alcohol: 500"))
INVITADOS = int(input("Ingrese el total de invitados: 10"))
INVITADOS_CA = int(input("Ingrese el total de invitados que beben alcohol: 2"))
IMPORTE = COMIDA/INVITADOS+BEBIDAS_SA/INVITADOS
EXTRA = BEBIDA_CA/INVITADOS_CA
print("El importe que debe abonar cada invitado es e : 150.0", importe)
print("El importe extra por el consumo de alcohol: 250.0")
