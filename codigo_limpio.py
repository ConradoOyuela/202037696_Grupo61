# diccionario anidado corregido para el ejercicio 3 : Medidor de Flujo Ultrasónico para Hidrocarburos (TUF-2000M)
modbus_tuf = {
    # el resigtro 0x01, se mantiene como clave unica para evitar sobreescribir datos
    "0x01": {
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding"
    },
    #el registro 0x03, se le añade la coma separador aque falta y se procede a cerrar la llave del sub-diccionario
    "0x03": {
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input"
    },
    # el registro 0x09, se reemplazan los corchetes por llaves
    "0x09": {
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding"
    }
}
# procedemos con la programación del Script de Consulta Segura
# hacemos un control numérico para evitar desbordamiento de memoria
MAX_CONSULTAS = 3
contador = 0

print("\n Terminal de mapeo: Medidor TUF-2000M")
print("las direcciones validas son: 0x01, 0x03, 0x09")

# hacemos un ciclo de busqueda controlado
while contador < MAX_CONSULTAS:
    # aqui interqactuamos con el usurio para que ingrese valores
    direccion = input(f"\n[Consulta {contador + 1}/{MAX_CONSULTAS}] Ingrese la direccion hexadecimal (o use 'salir' para finalizar): ").strip()
    
    if direccion.lower() == 'salir':
        print("Finalizando la terminal segura...")
        break

    # ahor hacemos Uso del metodo seguro get
    # Si la direccion no existe entonces se retorna None en lugar de romper el codigo
    registro = modbus_tuf.get(direccion)

    if registro is None:
        # aqui hacemos la consulta erronea controlada
        print(f"Error controlado: La direccion '{direccion}' no esta asignada en el hardware.")
    else:
        # y aqui hacemos la consulta exitosa
        print(f"Registro encontrado [{direccion}]:")
        print(f"  -> Unidad de medida: {registro.get('unit')}")
        print(f"  -> Factor de escala: {registro.get('multiplier')}")
        print(f"  -> Tipo Modbus: {registro.get('modbus_type')}")
        
    contador += 1

if contador == MAX_CONSULTAS:
    print("\n[limite de seguridad alcanzado] finalizando para proteger la memoria de la terminal.")