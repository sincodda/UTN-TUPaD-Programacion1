# TPintegradorRepetitivas-Condicionales-Secuenciales.py
# Autor: Marcos Borquez
# Fecha: 26/04/2026



### Ejercicio 1

# Validar nombre
# Solicito y valido el nombre del cliente (solo letras)
while True:
    nombre = input("Nombre del cliente: ")
    if nombre.isalpha():  # Verifica que solo contenga letras
        break
    else:
        print("Error: solo letras.")

# Solicito y valido la cantidad de productos 
while True:
    cantidad = input("Cantidad de productos: ")
    if cantidad.isdigit() and int(cantidad) > 0:
        cantidad = int(cantidad)
        break
    else:
        print("Error: número válido mayor a 0.")

# Inicializo acumuladores
total_sin_desc = 0
total_con_desc = 0

# Recorro cada producto
for i in range(1, cantidad + 1):

# Valido elprecio
    while True:
        precio = input(f"Producto {i} - Precio: ")
        if precio.isdigit():
            precio = int(precio)
            break
        else:
            print("Error: número válido.")

# Valido descuento 
    while True:
        desc = input("¿Tiene descuento? (S/N): ").lower()
        if desc in ["s", "n"]:
            break
        else:
            print("Error: ingresar S o N.")

# Suma al total sin descuento
    total_sin_desc += precio

# Aplico descuento si corresponde
    if desc == "s":
        precio *= 0.9  # 10% de descuento

# Suma al total final
    total_con_desc += precio

# Calculos finales
ahorro = total_sin_desc - total_con_desc
promedio = total_con_desc / cantidad

# Resultados
print(f"Total sin descuentos: ${total_sin_desc}")
print(f"Total con descuentos: ${total_con_desc:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")




### Ejercicio 2

# Credenciales fijas
usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0
acceso = False  # Bandera para saber si ingresó correctamente

# Permite hasta 3 intentos de login
while intentos < 3:
    usuario = input(f"Intento {intentos+1}/3 - Usuario: ")
    clave = input("Clave: ")

# Verifico credenciales
    if usuario == usuario_correcto and clave == clave_correcta:
        acceso = True
        print("Acceso concedido.")
        break
    else:
        print("Error: credenciales invalidas.")
        intentos += 1

# Si no accede, bloquea
if not acceso:
    print("Cuenta bloqueada.")
else:
# Menu repetitivo
    while True:
        print("\n1) Estado 2) Cambiar clave 3) Mensaje 4) Salir")

        opcion = input("Opción: ")

# Valido número
        if not opcion.isdigit():
            print("Error: ingrese un numero válido.")
            continue

        opcion = int(opcion)

# Validorango
        if opcion < 1 or opcion > 4:
            print("Error: opcion fuera de rango.")
            continue

# Opciones del menú
        if opcion == 1:
            print(" Inscripto")

        elif opcion == 2:
# Cambio de clave
            nueva = input("Nueva clave:")
            confirmar = input("Confirmar clave: ")

            if len(nueva) < 6:
                print("Error: minimo 6 caracteres.")
            elif nueva != confirmar:
                print("Error: no coinciden.")
            else:
                clave_correcta = nueva
                print("Clave cambiada.")

        elif opcion == 3:
            print("¡Segui aprendiendo, vas muy bien!")

        elif opcion == 4:
            print("Saliendo...")
            break
        
        
        
        
        
### Ejercicio 3

# Variables que representan los turnos 
lunes1 = lunes2 = lunes3 = lunes4 = ""
martes1 = martes2 = martes3 = ""

# Validacion del operador
while True:
    operador = input("Nombre operador: ")
    if operador.isalpha():
        break
    else:
        print("Error: solo letras.")

# Menu principal
while True:
    print("\n1.Reservar 2.Cancelar 3.Ver día 4.Resumen 5.Salir")
    op = input("Opción: ")

# Validacion de número
    if not op.isdigit():
        print("Error")
        continue

    op = int(op)

# --- RESERVAR ---
    if op == 1:
        dia = input("Día (1=Lunes,2=Martes): ")

        if dia == "1":
            nombre = input("Paciente: ")

# Verifico duplicados
            if nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4:
                print("Ya existe.")
# Guarda en primer lugar libre
            elif lunes1 == "":
                lunes1 = nombre
            elif lunes2 == "":
                lunes2 = nombre
            elif lunes3 == "":
                lunes3 = nombre
            elif lunes4 == "":
                lunes4 = nombre
            else:
                print("Sin cupo.")

        elif dia == "2":
            nombre = input("Paciente: ")

            if nombre == martes1 or nombre == martes2 or nombre == martes3:
                print("Ya existe.")
            elif martes1 == "":
                martes1 = nombre
            elif martes2 == "":
                martes2 = nombre
            elif martes3 == "":
                martes3 = nombre
            else:
                print("Sin cupo.")

# --- CANCELAR ---
    elif op == 2:
        dia = input("Día: ")
        nombre = input("Paciente: ")

# Busca y elimina el turno
        if dia == "1":
            if lunes1 == nombre: lunes1 = ""
            elif lunes2 == nombre: lunes2 = ""
            elif lunes3 == nombre: lunes3 = ""
            elif lunes4 == nombre: lunes4 = ""
        elif dia == "2":
            if martes1 == nombre: martes1 = ""
            elif martes2 == nombre: martes2 = ""
            elif martes3 == nombre: martes3 = ""

# --- VER AGENDA ---
    elif op == 3:
        dia = input("Día: ")

# Muestra turnos o libre
        if dia == "1":
            print(lunes1 or "(libre)")
            print(lunes2 or "(libre)")
            print(lunes3 or "(libre)")
            print(lunes4 or "(libre)")
        elif dia == "2":
            print(martes1 or "(libre)")
            print(martes2 or "(libre)")
            print(martes3 or "(libre)")

# --- RESUMEN ---
    elif op == 4:
        # Cuenta turnos ocupados
        ocupados_lunes = sum([lunes1!="",lunes2!="",lunes3!="",lunes4!=""])
        ocupados_martes = sum([martes1!="",martes2!="",martes3!=""])

        print("Lunes:", ocupados_lunes)
        print("Martes:", ocupados_martes)

# --- SALIR ---
    elif op == 5:
        break   
    
    
    
    
### Ejercicio 4

# Variables iniciales del juego
energia = 100
tiempo = 12
cerraduras = 0
alarma = False
codigo = ""
racha = 0  # Cuenta cuantas veces seguidas se fuerza la cerradura

# Valido el nombre del agente
while True:
    nombre = input("Agente: ")
    if nombre.isalpha():
        break
    else:
        print("Error: solo se permiten letras.")

# El juego continua mientras haya energia, tiempo y no se abran las 3 cerraduras
while energia > 0 and tiempo > 0 and cerraduras < 3 and not (alarma and tiempo <= 3):

    # Muestra el estado actual del jugador
    print(f"\nAgente: {nombre}")
    print(f"Energía: {energia} | Tiempo: {tiempo} | Cerraduras abiertas: {cerraduras} | Alarma: {alarma}")

# Meu de acciones
    print("1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")

# Validacion de opcion
    opcion = input("Opción: ")

    if not opcion.isdigit():
        print("Error: ingrese un número válido.")
        continue

    opcion = int(opcion)

    if opcion < 1 or opcion > 3:
        print("Error: opción fuera de rango.")
        continue

# OPCION 1: Forzar cerradura
    if opcion == 1:
        racha += 1  # Aumenta la racha de forzar seguido
        energia -= 20
        tiempo -= 2

# Regla anti-spam: al tercer intento seguido no abre y activa alarma
        if racha == 3:
            alarma = True
            print("La cerradura se trabó. Se activó la alarma.")
            continue

# Si la energia es menor a 40, aparece riesgo de alarma
        if energia < 40:
            while True:
                riesgo = input("Riesgo de alarma. Ingrese un número del 1 al 3: ")
                if riesgo.isdigit() and int(riesgo) >= 1 and int(riesgo) <= 3:
                    riesgo = int(riesgo)
                    break
                else:
                    print("Error: ingrese un número entre 1 y 3.")

            if riesgo == 3:
                alarma = True
                print("Se activó la alarma.")

# Si no hay alarma, se abre una cerradura
        if not alarma:
            cerraduras += 1
            print("Abriste una cerradura.")

# OPCION 2: Hackear panel
    elif opcion == 2:
        racha = 0  # Se corta la racha de forzar
        energia -= 10
        tiempo -= 3

        print("Hackeando panel...")

# Bucle for -muestra 4 pasos de progreso-
        for i in range(1, 5):
            codigo += "A"
            print(f"Paso {i}/4 completado. Código parcial: {codigo}")

# Si el codigo llega a 8 caracteres, abre una cerradura
        if len(codigo) >= 8 and cerraduras < 3:
            cerraduras += 1
            codigo = ""
            print("El hackeo abrió una cerradura.")

# OPCIONN 3: Descansar
    elif opcion == 3:
        racha = 0  # Se corta la racha de forzar

        energia += 15
        tiempo -= 1

# La energia no puede superar 100
        if energia > 100:
            energia = 100

# Si hay alarma, descansar tiene penalizacion extra
        if alarma:
            energia -= 10
            print("La alarma activa te hizo perder energía extra.")

        print("Descansaste y recuperaste energía.")

# Condiciones finales del juego
if cerraduras == 3:
    print("VICTORIA: abriste la bóveda.")
elif alarma and tiempo <= 3:
    print("DERROTA: la alarma bloqueó el sistema.")
else:
    print("DERROTA: te quedaste sin energía o sin tiempo.")
    
    
    
### Ejercicio 5

# Validacion del nombre del gliador
while True:
    nombre = input("Nombre del Gladiador: ")
    if nombre.isalpha():
        break
    else:
        print("Error: Solo se permiten letras.")

# Variables iniciales del combate
vida_jugador = 100
vida_enemigo = 100
pociones = 3

danio_pesado = 15
danio_enemigo = 12

turno_gladiador = True  # Variable booleana 
juego_activo = True     # Controla si el combate continua

print("\n=== INICIO DEL COMBATE ===")

# El combate se repite mientras ambos tengan vida
while juego_activo and vida_jugador > 0 and vida_enemigo > 0:

# Muestra el estado actual del combate
    print(f"\n{nombre} HP: {vida_jugador} vs Enemigo HP: {vida_enemigo}")
    print(f"Pociones restantes: {pociones}")

# Menu del jugador
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")

# Validacion de la opcion elegida
    opcion = input("Opción: ")

    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        print("Error: ingrese un número válido entre 1 y 3.")
        opcion = input("Opción: ")

    opcion = int(opcion)

# OPCION 1: Ataque pesado
    if opcion == 1:
        danio_final = danio_pesado

# Si el enemigo tiene menos de 20 HP, el golpe es critico
        if vida_enemigo < 20:
            danio_final = danio_pesado * 1.5

        vida_enemigo -= danio_final
        print(f"¡Atacaste al enemigo por {danio_final} puntos de daño!")

# OPCION 2: Raafaga veloz
    elif opcion == 2:
        print("¡Inicias una ráfaga de golpes!")

# Bucle for obligatorio: realiza 3 golpes rappidos
        for i in range(3):
            vida_enemigo -= 5
            print("> Golpe conectado por 5 de daño")

# OPCION 3: Curar
    elif opcion == 3:
        if pociones > 0:
            vida_jugador += 30
            pociones -= 1
            print("Usaste una poción y recuperaste 30 puntos de vida.")
        else:
            print("¡No quedan pociones!")

# Si el enemigo sigue vivo, contraataca
    if vida_enemigo > 0:
        vida_jugador -= danio_enemigo
        print(f"¡El enemigo te atacó por {danio_enemigo} puntos de daño!")

# Verifica si el combate debe terminar
    if vida_jugador <= 0 or vida_enemigo <= 0:
        juego_activo = False

# Resultado final
if vida_jugador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")
    
    
    
    
            