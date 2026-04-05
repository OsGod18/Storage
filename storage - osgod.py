inventario = {}
import time

#PROYECTO FINALIZADO CON 12 POMODOROS DE 30 MINUTOS CADA UNO



#Mensaje de inicio.
def inicio():
    nombre = input("Ingrese su nombre para iniciar: ")
    print(f"Bienvenido {nombre.capitalize()} al software de STORAGE.")
    time.sleep(0.8)
    print("---")
    time.sleep(0.8)
    print("En este software, tendras diferentes opciones con las cuales puedes interactuar y agilizar los procesos de tu negocio.")
    time.sleep(2.2)
    print("---")
    time.sleep(0.6)
    print("Iniciando software..")
    print(".")
    time.sleep(1)
    print("..")
    time.sleep(1)
    print("...")
    time.sleep(2)
    menu(nombre)


#funcion para reciclar mensaje de espera
def mensaje_espera():
    print("-------")
    print("Verificando el estado del inventario...")
    print(".")
    time.sleep(0.5)
    print("..")
    time.sleep(0.5)
    print("...")
    time.sleep(1.5)

#funcion para reciclar el mensaje de salida
def mensaje_salida(nombre):
    time.sleep(1)
    print("-------")
    print(f"{nombre.capitalize()}, ELEJISTE la opcion 'salir'")
    time.sleep(0.2)
    print("Regresando al menu anterior..")
    print(".")
    time.sleep(0.3)
    print("..")
    time.sleep(0.3)
    print("...")
    time.sleep(0.7)



#FUNCION DEL MENU
def menu(nombre):
    #UBICACION: menu principal
    print(f"Te ubicas en el menu principal de STORAGE {nombre.capitalize()}")
    while True:
        time.sleep(2)
        print("-------")#OPCIONES
        print("¿Que deseas hacer?: \n1.Agregar producto \n2.Mostrar inventario \n3.Buscar producto por nombre \n4.Calcular valor total del inventario \n5.Modificar caracteristicas de producto \n6.Eliminar productos del inventario \n7.Salir")
        
        try:
            time.sleep(1.5)
            print("-------")
            opcion = int(input("Ingresa una opcion: "))
            
            if opcion == 1:
                agregar_producto(nombre)
            elif opcion == 2:
                mostrar_producto(nombre)
            elif opcion == 3:
                buscar_producto(nombre)
            elif opcion == 4:
                calcular_total_inventario(nombre)
            elif opcion == 5:
                modificar_producto(nombre)
            elif opcion == 6:
                eliminar_producto(nombre)
            elif opcion == 7:
                print("Elejiste la opcion 'salir")
                time.sleep(0.2)
                print("Finalizando ejecucion..")
                print(".")
                time.sleep(0.3)
                print("..")
                time.sleep(0.3)
                print("...")
                time.sleep(0.7)
                break
            else: #EXCEPCION DE ERROR: opcion fuera de rango
                print("-------")
                print("Opcion NO valida. Elije de nuevo")
            
        except ValueError:
            print("-------")
            print("Simbolo no valido, Intente de nuevo.")


#FUNCION DE AGREGAR PRODUCTOS
def agregar_producto(nombre):
    while True:
        mensaje_espera()
        #verificamos si el inventario esta lleno
        if len(inventario) >= 10:
            print("INVENTARIO LLENO.")
            time.sleep(1)
            print(f"{nombre.capitalize()}, no se permite agregar mas productos al inventario.")
            time.sleep(2)
            print("Saliendo...")
            break
        #si el inventario no esta lleno...
        else:
            #condicional para imprimir un mensaje mas estetico.
            if len(inventario) != 0:
                print(f"Su inventario tiene {len(inventario)} producto{'s' if len(inventario) != 1 else ''} almacenado{'s' if len(inventario) != 1 else ''}.")
            else:
                print("Su inventario se encuentra vacio")
            
            while True:
                try:
                    print("-------")
                    opcion = int(input("¿Deseas agregar un solo producto(1) o varios productos(2)?: "))
                    
                    #AGREGAR UN SOLO PRODUCTO
                    if opcion == 1:
                        time.sleep(1)
                        print("-------")
                        print("Agregando un solo producto...")
                        time.sleep(1)
                        print("¡Recuerda que solo se pueden almacenar 10 productos como maximo!")
                        print("-------")
                        time.sleep(1)
                        print("Para devolverse al menu anterior, escriba 'salir'.")
                        print("---")
                        time.sleep(1.5)
                        while True:
                            producto = input("Ingrese el nombre del producto: ").lower().strip()
                        
                            #EXCEPCION DE ERROR: nombre del producto con solo digitos
                            if not producto:
                                print("El nombre no puede estar vacío.")
                            elif producto.isdigit():
                                print("No se permite nombres con solo digitos.")
                                time.sleep(1)
                                print("-------")
                                print("Intentando de nuevo...")
                                continue
                            
                            #EXCEPCION DE ERROR: producto existente
                            elif producto in inventario:
                                print("-------")
                                
                                print("El producto se encuentra en el inventario. Intente de nuevo")
                            
                            #SALIR:
                            elif producto == 'salir':
                                mensaje_salida(nombre)
                                return
                            
                            else: #CREACION DEL PRODUCTO
                                inventario[producto] = {}
                                #PEDIMOS LA CANTIDAD DEL PRODUCTO
                                while True:
                                    try:
                                        print("-------")#input para pedir el producto
                                        cantidad = int(input("Ingrese la cantidad del producto: "))
                                        
                                        if cantidad == 0: #EXCEPCION DE ERROR: valor de cantidad igual a 0
                                            print("-------")
                                            print("No se permite un valor NULO")
                                            continue
                                        elif cantidad < 0: #EXCEPCION DE ERROR: valor de cantidad menor a 0(negativo)
                                            print("-------")
                                            print("No se permiten valores NEGATIVOS")
                                            continue
                                        else: #PROCESO CORRECTO
                                            inventario[producto]['cantidad'] = cantidad
                                            print(f"Cantidades agregadas exitosamente: {cantidad}")
                                            break
                                            
                                    except ValueError:
                                        print("-------")
                                        print("Simbolo no valido, Intente de nuevo.")
                                #PEDIMOS EL PRECIO UNITARIO
                                while True:
                                    try:
                                        print("-------")#input para pedir el precio
                                        precio_unitario = int(input("Ingrese el precio como numero entero(sin punto): "))
                                        
                                        #SI EL PRECIO ES 0
                                        if precio_unitario == 0:
                                            print(f"El precio del producto {producto} sera GRATIS, ¿esta seguro de su decision? Si(1) o No(2)")
                                            while True:
                                                try:
                                                    opcion = int(input("Elija su opcion: "))
                                                    
                                                    if opcion == 1:#condicional de producto GRATIS
                                                        print("el precio sera gratis.")
                                                        inventario[producto]['precio'] = precio_unitario
                                                        print(f"El precio de su producto {producto} es GRATIS.")
                                                        return "Volviendo al menu..."
                                                    elif opcion == 2:#regresando menu
                                                        print("Devolviendo a las opciones anteriores...")
                                                        break
                                                    else:#EXCEPCION DE ERROR: rango de opcion no valido
                                                        print("Opcion no valida, intente de nuevo(1 o 2).")
                                                        continue
                                                except ValueError:
                                                    print("-------")
                                                    print("Simbolo no valido, Intente de nuevo.")
                                        #EXCEPCION DE ERROR: precio en valor negativo
                                        elif precio_unitario < 0:
                                            print("No se permiten precios en valores NEGATIVOS")
                                            continue
                                        #PROCESO CORRECTAMENTE HECHO.
                                        else:
                                            inventario[producto]['precio'] = precio_unitario
                                            print(f"El precio de su producto es: {precio_unitario:,}")
                                            break
                                    except ValueError:
                                        print("-------")
                                        print("Simbolo no valido, Intente de nuevo.")
                                
                                #IMPRESION DEL PRODUCTO
                                print("----------")
                                print(f"Producto agregado exitosamente {nombre.capitalize()}..")
                                print(f"Informacion del producto {producto.capitalize()}. \n-Precio: {precio_unitario:,} \n-Cantidad: {cantidad}")
                                return "Saliendo..."
                    elif opcion == 2:
                        time.sleep(1)
                        print("-------")
                        print("Agregando varios productos...")
                        time.sleep(1)
                        print("¡Recuerda que solo se pueden almacenar 10 productos como maximo!")
                        print("-------")
                        time.sleep(1)
                        print("Para devolverse al menu anterior, digite '0'.")
                        print("---")
                        time.sleep(1.5)
                        
                        while True:
                            try:
                                cantidad_productos = int(input("¿Cuantos productos deseas agregar a tu inventario?: "))
                                
                                if cantidad_productos > 10:
                                    print("---")
                                    print("No puedes almacenar mas de 10 productos..")
                                
                                elif cantidad_productos == 0:
                                    mensaje_salida(nombre)
                                    return
                                
                                elif cantidad_productos < 0:
                                    print("---")
                                    print("No se permiten numeros negativos..")
                                else:
                                    print(f"Agregando {cantidad_productos} productos..")
                                    time.sleep(0.5)
                                    print(".")
                                    time.sleep(0.5)
                                    print("..")
                                    time.sleep(0.6)
                                    print("...")
                                    i = 0
                                    for producto in range(cantidad_productos):
                                        
                                        print("-------")
                                        while True:
                                            nombre_producto = input("Ingrese el nombre del producto: ").lower().strip()
                                            if not nombre_producto:
                                                print(" El nombre no puede estar vacío.")
                                            elif nombre_producto.isdigit():
                                                print(" El nombre no puede ser solo números.")
                                            else:
                                                break

                                        print("-------")
                                        while True:
                                            try:
                                                cantidad_producto = int(input("Ingrese la cantidad del producto: "))
                                                if cantidad_producto <= 0:
                                                    print(" La cantidad no puede ser negativa o nula.")
                                                else:
                                                    break
                                            except ValueError:
                                                print(" Debes ingresar un número entero válido.")

                                        print("-------")
                                        while True:
                                            try:
                                                precio_producto = int(input("Ingrese el precio del producto: "))
                                                if precio_producto < 0:
                                                    print(" El precio no puede ser negativo.")
                                                else:
                                                    break
                                            except ValueError:
                                                print(" Debes ingresar un número entero válido.")

                                        inventario[nombre_producto] = {}
                                        inventario[nombre_producto]['cantidad'] = cantidad_producto
                                        inventario[nombre_producto]['precio'] = precio_producto
                                        i += 1
                                        time.sleep(1)
                                        print("---")
                                        print(f"Producto #{i} \n-Nombre: {nombre_producto.capitalize()} \n-Cantidad: {cantidad_producto} \n-Precio: {precio_producto:,}  \nAgregado exitosamente..")
                                        time.sleep(2)
                                    
                                    print("-------")
                                    print("Todos los productos fueron agregados exitosamente.")
                                    print("Regresando al menu anterior..")
                                    print("-------")
                                    time.sleep(1)
                                    return
                                        
                            except ValueError:
                                print("Simbolo NO valido, intentando de nuevo..")
                                
                    else:
                        print("-------")
                        print("Opcion fuera de rango, intentando de nuevo..")
                        continue
                except ValueError:
                    print("Simbolo NO valido, intentando de nuevo...")
            
#FUNCION PARA MOSTRAR EL PRODUCTO
def mostrar_producto(nombre):
    mensaje_espera()
    #imprimiendo datos..
    i = 0
    
    #SI EL INVENTARIO NO ESTA VACIO
    if len(inventario) != 0:
        print(f"{nombre.capitalize()}, los productos en tu inventario son los siguientes: ")
        print("-------")
        time.sleep(1)
        for producto, datos in inventario.items():
            i+= 1
            nombre = producto.capitalize()
            cantidad = datos['cantidad']
            precio = datos['precio']
            print(f"Producto#{i}: \nNombre: {nombre} \nCantidad: {cantidad} \nPrecio: {precio:,}")
            print("-------")
            time.sleep(1)
        print("Todos los productos fuerons mostrados de manera exitosa.")
    #SI EL INVENTARIO ESTA VACIO
    else:
        print(f"{nombre.capitalize()}, tu inventario esta VACIO.")
        print("Reabastecelo para mostrarte los productos...")
        time.sleep(1)
        print("-------")
        time.sleep(1)
        print("Volviendo al menu...")
        return
    
#FUNCION PARA BUSCAR EL PRODUCTO
def buscar_producto(nombre):
    mensaje_espera()
    
    #SI EL INVENTARIO ESTA VACIO
    if len(inventario) == 0:
        print(f"{nombre.capitalize()}, tu inventario esta VACIO.")
        time.sleep(2)
        print("-------")
        print("Saliendo...")
        return        
    
    #SI EL INVENTARIO CONTIENE PRODUCTOS
    else:
        print(f"{nombre.capitalize()}, tu inventario tiene {len(inventario)} producto{'s' if len(inventario) > 1 else ''}.")
        time.sleep(1)
        print("Para devolverse al menu anterior, escriba 'salir'")
        print("---")
        time.sleep(1)
        
        while True:
            print("-------")#input para buscar productos
            busqueda = input("¿Que producto deseas buscar?: ").lower().strip()
            
            #EXCEPCION DE ERROR: producto nombrado con digitos
            if busqueda.isdigit():
                print("No existen productos nombrados con digitos.")
                time.sleep(1)
                print("-------")
                print("Intentando de nuevo...")
                continue
            
            #SALIR
            elif busqueda == 'salir':
                mensaje_salida(nombre)
                return
            
            
            else:
                #CONDICIONAL ANIDADO, verificar si el producto esta en el inventario
                if busqueda in inventario:
                    print("-------")
                    print(f"Buscando producto {busqueda.capitalize()}..")
                    print(".")
                    time.sleep(0.5)
                    print("..")
                    time.sleep(0.5)
                    print("...")
                    time.sleep(1.5)
                    
                    #IMPRESION DE LA INFORMACION
                    print("-------")
                    print("Producto ENCONTRADO exitosamente.")
                    print("Imprimiendo la infomarcion del producto...")
                    
                    time.sleep(1)
                    cantidad = inventario[busqueda]['cantidad']
                    precio = inventario[busqueda]['precio']
                    total_producto = precio * cantidad
                    print("-------")
                    print(f"Nombre del producto: {busqueda.capitalize()} \nCantidad: {cantidad} \nPrecio: {precio} \n-- \nValor total: ${total_producto:,}")
                    time.sleep(1)
                    print("-------")
                    print("Informacion impresa exitosamente")
                    time.sleep(1)
                    print("Saliendo...")
                    return
                #EL PRODUCTO NO ESTA DENTRO DEL INVENTARIO
                else:
                    print("-------")
                    print(f"Buscando producto {busqueda.capitalize()}..")
                    print(".")
                    time.sleep(0.5)
                    print("..")
                    time.sleep(0.5)
                    print("...")
                    time.sleep(1.5)
                    print("-------")
                    print("Producto NO encontrado.")
                    time.sleep(1)
                    print("-------")
                    print("Intentando de nuevo...")
                    continue

#FUNCION PARA CALCULAR EL INVENTARIO
def calcular_total_inventario(nombre):
    while True:
        mensaje_espera()
        #SI EL INVENTARIO ESTA VACIO
        if len(inventario) == 0:
            print(f"{nombre.capitalize()}, tu inventario se encuentra VACIO")
            print("NO es posible  hacer un calculo..")
            time.sleep(2)
            print("------")
            print("Saliendo..")
            return
        else:
            print("Productos en el inventario: ")
            total = 0
            for producto, clave in inventario.items():
                cantidad = clave ['cantidad']
                precio = clave['precio']
                total_producto = precio * cantidad
                time.sleep(1.5)
                print("---")
                print(f"-Nombre: {producto.capitalize()} \n-Unidades: {cantidad} \n-Precio: ${precio:,} \n-- \nTotal = ${total_producto:,}")
                total += total_producto
                time.sleep(1.2)
                
            print("------")
            print("Realizando calculo..")
            print(".")
            time.sleep(0.5)
            print("..")
            time.sleep(0.5)
            print("...")
            time.sleep(1.5)
            
            
            print("-------------------")
            print(f"Total del inventario: ${total:,}")
            print("-------------------")
            time.sleep(2)
            print("------")
            print("Saliendo..")
            return

#FUNCION PARA MODIFICAR PRODUCTOS
def modificar_producto(nombre):
    mensaje_espera()
    
    #verificar si el inventario esta lleno
    if len(inventario) != 0:
        print(f"Su inventario tiene {len(inventario)} producto{'s' if len(inventario) != 1 else ""}")
        time.sleep(1)
        print("---")
        print("Para devolverse al menu anterior, escriba 'salir'.")
        print("---")
        time.sleep(1)
        while True:
            #producto a modificar
            print("-------")
            busqueda = input("¿Que producto deseas buscar(PARA MODIFICAR)?: ").lower().strip()
            
            #excepcion de error
            if busqueda.isdigit():
                print("No existen productos nombrados con digitos.")
                time.sleep(1)
                print("-------")
                print("Intentando de nuevo...")
                continue
            #SALIR
            elif busqueda == 'salir':
                mensaje_salida(nombre)
                return
            #si la condicion es verdadera
            elif busqueda in inventario:
                print("-------")
                print(f"Buscando producto {busqueda.capitalize()} para modificar sus caracteristicas..")
                print(".")
                time.sleep(0.5)
                print("..")
                time.sleep(0.5)
                print("...")
                time.sleep(1.5)
                print("-------")
                print("Producto ENCONTRADO exitosamente")
                time.sleep(1)
                
                while True:
                    try:
                        print("-------")#MENU DE MODIFICACION
                        opcion = int(input("¿Que deseas modificar?: \n1.Nombre \n2.Cantidad \n3.Precio \n4.Todas las caracteristicas(n, c, p.) \n5. Salir "))
                        
                        #MODIFICAR NOMBRE
                        if opcion == 1:
                            print("Modificando nombre...")
                            print("--")
                            print("Para volver al menu anterior, escriba 'salir'.")
                            time.sleep(1)
                            while True:
                                print("-------")#input de nuevo nombre
                                nuevo_nombre = input("Ingrese el nuevo nombre del producto: ").lower().strip()
                                
                                #EXCEPCION DE ERROR: solo digitos en nombre
                                if nuevo_nombre.isdigit():
                                    print("No se permiten digitos como nombre.")
                                    continue
                                #SALIR
                                elif nuevo_nombre == 'salir':
                                    time.sleep(2)
                                    print("------")
                                    print("Saliendo..")
                                    break
                                #CONTINUAR PROCESO
                                else:
                                    print("-------")
                                    datos_producto = inventario[busqueda]
                                    # Eliminar el producto anterior
                                    del inventario[busqueda]
                                    # Crear una nueva clave con el nuevo nombre
                                    inventario[nuevo_nombre] = datos_producto

                                    print("Nombre modificado exitosamente...")
                                    print(f"{busqueda} --> {nuevo_nombre}.")
                                    time.sleep(0.5)
                                    print("-------")
                                    print("Regresando....")
                                    break
                        #MODIFICAR CANTIDAD
                        elif opcion == 2:
                            print("Modificando cantidad...")
                            print("--")
                            print("Para volver al menu anterior, digite el numero '0'.")
                            time.sleep(1)
                            while True:
                                try:
                                    print("-------")#input de nuevas cantidades
                                    nueva_cantidad = int(input("Ingrese la nueva cantidad del producto: "))
                                    
                                    #EXCEPCION DE ERROR: numeros negativos
                                    if nueva_cantidad < 0:
                                        print("No se permiten valores negativos.")
                                        continue
                                    #SALIR
                                    elif nueva_cantidad == 0:
                                        mensaje_salida(nombre)
                                        break
                                    #proceso correcto
                                    else:
                                        print("-------")
                                        inventario[busqueda]['cantidad'] = nueva_cantidad
                                        print("Cantidad modificada exitosamente...")
                                        print(f"{inventario[busqueda]['cantidad']} --> {nueva_cantidad}.")
                                        time.sleep(0.5)
                                        print("-------")
                                        print("Regresando....")
                                        break
                                except ValueError:
                                    print("Simbolo NO valido, intente de nuevo.")
                        
                        #MODIFICAR PRECIO
                        elif opcion == 3:        
                            print("Modificando Precio...")
                            print("--")
                            print("Para volver al menu anterior, digite el numero '1'.")
                            time.sleep(1)
                            while True:
                                try:
                                    print("-------")#input del nuevo precio
                                    nuevo_precio = int(input("Ingrese el nuevo precio del producto: "))
                                    
                                    #EXCEPCION DE ERROR: numero negativo
                                    if nuevo_precio < 0:
                                        print("No se permiten valores negativos.")
                                        continue
                                    #PRODUCTO GRATIS
                                    elif nuevo_precio == 0:
                                        print(f"El precio del producto {busqueda} sera GRATIS, ¿esta seguro de su decision? Si(1) o No(2)")
                                        while True:
                                            try:
                                                opcion = int(input("Elija su opcion: "))
                                                
                                                if opcion == 1:
                                                    print("el precio sera gratis.")
                                                    inventario[busqueda]['precio'] = nuevo_precio
                                                    print(f"El precio de su producto {busqueda} es GRATIS.")
                                                    return "Volviendo al menu..."
                                                elif opcion == 2:#saliendo del pequeño menu
                                                    print("Devolviendo a las opciones anteriores...")
                                                    break
                                                #EXCEPCION DE ERROR: opcion fuera de rango
                                                else:
                                                    print("Opcion no valida, intente de nuevo(1 o 2).")
                                                    continue
                                            except ValueError:
                                                print("-------")
                                                print("Simbolo no valido, Intente de nuevo.")
                                    #SALIDA               
                                    elif nuevo_precio == 1:
                                        mensaje_salida(nombre)
                                        break
                                    else:
                                        print("-------")
                                        inventario[busqueda]['precio'] = nuevo_precio
                                        print("Precio modificada exitosamente...")
                                        print(f"{inventario[busqueda]['precio']} --> {nuevo_precio}.")
                                        time.sleep(0.5)
                                        print("-------")
                                        print("Regresando....")
                                        break
                                except ValueError:
                                    print("Simbolo NO valido, intente de nuevo.")
                        #MODIFICAR TODAS LAS CARACTERISTICAS
                        elif opcion == 4:
                            print("-------")
                            print("Modificando todas las caracteristicas...")
                            print(".")
                            time.sleep(0.5)
                            print("..")
                            time.sleep(0.5)
                            print("...")
                            time.sleep(1.5)
                            while True:
                                print("-------")
                                print("Para regresar al menu anterior, escriba 'salir.")
                                #input de nuevo nombre
                                nuevo_nombre = input("Ingrese el nombre del producto: ").strip().lower()
                                #excepcion de error: nombre con solo digitos
                                if nuevo_nombre.isdigit():
                                    print("No se permiten digitos como nombre.")
                                    continue
                                #salir
                                elif nuevo_nombre == 'salir':
                                    mensaje_salida(nombre)
                                    break
                                #PROCESO CORRECTO
                                else:
                                    while True:
                                        try:
                                            print("-------")#input de cantidad
                                            nueva_cantidad = int(input("Ingrese la nueva cantidad del producto: "))
                                            
                                            #excepcion de error: numeros negativos
                                            if nueva_cantidad < 0:
                                                print("No se permiten valores negativos.")
                                                continue
                                            #salir
                                            elif nueva_cantidad == 0:
                                                time.sleep(2)
                                                print("------")
                                                print("Saliendo..")
                                                break
                                            #PROCESO CORRECTO
                                            else:
                                                while True:
                                                    try:
                                                        print("-------")#input del precio
                                                        nuevo_precio = int(input("Ingrese el nuevo precio del producto: "))
                                                        
                                                        #excepcion de error: precio en negativo
                                                        if nuevo_precio < 0:
                                                            print("No se permiten valores negativos.")
                                                            continue
                                                        #CONDICION DE PRECIO GRATIS
                                                        elif nuevo_precio == 0:
                                                            print(f"El precio del producto {busqueda} sera GRATIS, ¿esta seguro de su decision? Si(1) o No(2)")
                                                            while True:
                                                                try:
                                                                    opcion = int(input("Elija su opcion: "))
                                                                    
                                                                    if opcion == 1:
                                                                        print("el precio sera gratis.")
                                                                        inventario[busqueda]['precio'] = nuevo_precio
                                                                        print(f"El precio de su producto {busqueda} es GRATIS.")
                                                                        return "Volviendo al menu..."
                                                                    elif opcion == 2:
                                                                        print("Devolviendo a las opciones anteriores...")
                                                                        break
                                                                    else:
                                                                        print("Opcion no valida, intente de nuevo(1 o 2).")
                                                                        continue
                                                                except ValueError:
                                                                    print("-------")
                                                                    print("Simbolo no valido, Intente de nuevo.")
                                                        #salir
                                                        elif nuevo_precio == 1:
                                                            mensaje_salida(nombre)
                                                            break
                                                        #PROCESO CORRECTO
                                                        else:
                                                            # Eliminar la entrada vieja
                                                            del inventario[busqueda]

                                                            # Crear una nueva con todos los datos actualizados
                                                            inventario[nuevo_nombre] = {
                                                                "cantidad": nueva_cantidad,
                                                                "precio": nuevo_precio
}

                                                            print("------")
                                                            print("Modificando producto...")
                                                            print(".")
                                                            time.sleep(0.5)
                                                            print("..")
                                                            time.sleep(0.5)
                                                            print("...")
                                                            time.sleep(1.5)
                                                            print("------")
                                                            print(f"Producto modificado exitosamente. \nNombre: {nuevo_nombre.capitalize()} \nCantidad: {nueva_cantidad} \nPrecio: {nuevo_precio:,}")
                                                            time.sleep(2)
                                                            print("------")
                                                            print("Saliendo..")
                                                            return
                                                    except ValueError:
                                                        print("Simbolo NO valido, digite el precio del producto.")
                                        except ValueError:
                                            print("Simbolo NO valido, digite la cantidad.")
                        #SALIR
                        elif opcion == 5:
                            mensaje_salida(nombre)
                            return
                    except ValueError:
                        print("-------")
                        print("Simbolo NO valido, intentando de nuevo.")
            else:
                    print("-------")
                    print(f"Buscando producto {busqueda.capitalize()}..")
                    print(".")
                    time.sleep(0.5)
                    print("..")
                    time.sleep(0.5)
                    print("...")
                    time.sleep(1.5)
                    print("-------")
                    print("Producto NO encontrado.")
                    time.sleep(1)
                    print("-------")
                    print("Intentando de nuevo...")
                    continue
        
    else:
        print(f"{nombre.capitalize()}, tu inventario esta Vacio.")
        print("No hay posibilidad de modificar objetos.")
        time.sleep(2)
        print("------")
        print("Saliendo..")
        return

#FUNCION PARA ELIMINAR PRODUCTOS:
def eliminar_producto(nombre):
    
    while True:
        mensaje_espera()
        
        if len(inventario) >= 10:
            print("INVENTARIO LLENO.")
            time.sleep(1)
            print(f"{nombre.capitalize()}, no se permite agregar mas productos al inventario.")
            time.sleep(2)
            print("Saliendo...")
            break
        
        else:
            print(f"Te ubicas en la seccion de ELIMINAR productos {nombre.capitalize()}")
            print("-------")
            busqueda = input("¿Que producto deseas buscar(PARA MODIFICAR)?: ").lower().strip()
            
            #excepcion de error
            if busqueda.isdigit():
                print("No existen productos nombrados con digitos.")
                time.sleep(1)
                print("-------")
                print("Intentando de nuevo...")
                continue
            #SALIR
            elif busqueda == 'salir':
                mensaje_salida(nombre)
                return
            #si la condicion es verdadera
            elif busqueda in inventario:
                print("-------")
                print(f"Buscando producto {busqueda.capitalize()} para eliminarlo del inventario..")
                print(".")
                time.sleep(0.5)
                print("..")
                time.sleep(0.5)
                print("...")
                time.sleep(1.5)
                print("-------")
                print("Producto ENCONTRADO exitosamente")
                time.sleep(1)
                
                while True:
                    print("-------")
                    try:
                        opcion = int(input(f"¿Estas seguro de eliminar el producto {busqueda} del inventario?: Si(1) o No(2) "))
                        
                        if opcion == 1:
                            print(f"Eliminando {busqueda} del inventario..")
                            del inventario[busqueda]
                            print(".")
                            time.sleep(0.5)
                            print("..")
                            time.sleep(0.5)
                            print("...")
                            time.sleep(1.5)
                            print("-------")
                            print("Producto ELIMINADO exitosamente")
                            time.sleep(1)
                            return
                        elif opcion == 2:
                            print(f"Cancelaste el proceso de eliminacion {nombre.capitalize()}")
                            print("Saliendo...")
                            return
                        else:   
                            print("Opcion fuera de rango, intentelo de nuevo.")
                            continue
                    except ValueError:
                        print("Simbolo NO valido, intente de nuevo.")

inicio()