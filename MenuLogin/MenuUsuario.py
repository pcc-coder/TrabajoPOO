from datetime import datetime

from ClasesDTO import UsuarioDTO, EmpleadoDTO, ProyectoDTO, AdministradorDTO, DepartamentoDTO, ProyectoAsignadoDTO, RegistroTiempoDTO
from ClasesDAO import AdministradorDAO, UsuarioDAO, EmpleadoDAO, ProyectoDAO, DepartamentoDAO, ProyectoAsignadoDAO, RegistroTiempoDAO
from MenuLogin.GestionAdmin import leer_entero, hashear, leer_decimal, gestion_admin

def otra_accion_usuario(seccion: str, usuario: dict) -> None:
    respuesta = input("¿Quiere realizar otra acción? (s/n)")
    if respuesta.lower() == "s":
        menu_usuario(usuario)
    elif respuesta.lower() == "n":
        print(f"Saliendo de la gestión de {seccion}.")
    else:
        print("Respuesta no válida. Por favor, ingrese 's' para sí o 'n' para no.")
        otra_accion_usuario(seccion, usuario)

def menu_usuario(usuario):
    print("""Seleccione una opción:
            1. Actualizar datos personales
            2. Ver proyectos asignados
            3. Registrar tiempo trabajado
            4. Ver departamento asignado
            5. Cambiar contraseña
            6. Salir""")

    opcion = input("Ingrese el número de la opción deseada: ")  

    if opcion == "1":

        empleado_dao = EmpleadoDAO()
        empleado_id = usuario["id_empleado"]
        empleado = empleado_dao.obtener_empleados(empleado_id)

        if empleado:

            print("Deje el campo vacío (Enter) para mantener el valor actual.")
            nombre = input(f"Ingrese el nuevo nombre del empleado: ")
            direccion = input(f"Ingrese la nueva dirección del empleado: ")
            telefono = input(f"Ingrese el nuevo número de teléfono del empleado: ")
            correo = input(f"Ingrese el nuevo correo electrónico del empleado: ")
            fecha_inicio = empleado["fecha_inicio"]
            salario = empleado["salario"]
            departamento = empleado["id_departamento"]

            if nombre == "":
                nombre = empleado["nombre"]
            if direccion == "":
                direccion = empleado["direccion"]
            if telefono == "":
                telefono = empleado["numero_telefono"]
            if correo == "":
                correo = empleado["correo_electronico"]

            try:
                empleado = EmpleadoDTO(empleado_id, nombre, direccion, telefono, correo, fecha_inicio, salario, departamento)
            except Exception as e:
                print(e)
                otra_accion_usuario("empleados", usuario)
                return

            if empleado_dao.actualizar_empleado(empleado):
                print("Empleado actualizado exitosamente.")
                otra_accion_usuario("empleados", usuario)
            else:
                print("Error al actualizar el empleado. Por favor, intente nuevamente.")
                otra_accion_usuario("empleados", usuario)
        else:
            print("Empleado no encontrado.")
            otra_accion_usuario("empleados", usuario)

    elif opcion == "2":

        asignado_dao = ProyectoAsignadoDAO()
        proyecto_dao = ProyectoDAO()

        id_empleado = usuario["id_empleado"]
        proyectos = asignado_dao.listar_proyectos_por_empleado(id_empleado)

        if proyectos:
            print(f"Proyectos asignados al empleado {id_empleado}:")
            for (id_proyecto,) in proyectos:
                proyecto = proyecto_dao.obtener_proyecto(id_proyecto)
                nombre = proyecto.Nombre_Proyecto if proyecto else "(no encontrado)"
                print(f"  ID: {id_proyecto} | {nombre}")
        else:
            print("El empleado no tiene proyectos asignados.")
        otra_accion_usuario("proyectos", usuario)

    elif opcion == "3":

        registro_dao = RegistroTiempoDAO()

        fecha = input("Ingrese la fecha (YYYY-MM-DD, Enter para hoy): ")
        if fecha == "":
            fecha = datetime.today().strftime("%Y-%m-%d")

        try:
            id_proyecto = int(input("Ingrese el ID del proyecto: "))
        except ValueError:
            print("Error: El ID del proyecto debe ser un número entero.")
            otra_accion_usuario("registros de tiempo", usuario)
            return

        if ProyectoDAO().obtener_proyecto(id_proyecto) is None:
            print("El proyecto no existe.")
            otra_accion_usuario("registros de tiempo", usuario)
            return

        try:
            registro = RegistroTiempoDTO(
                fecha,
                leer_decimal("Ingrese las horas trabajadas: "),
                input("Ingrese una descripción del trabajo realizado: "),
                usuario["id_empleado"],
                id_proyecto)
        except Exception as e:
            print(e)
            otra_accion_usuario("registros de tiempo", usuario)
            return

        if registro_dao.registrar_tiempo(registro):
            print("Tiempo registrado exitosamente.")
        else:
            print("Ocurrió un error al registrar el tiempo.")
        otra_accion_usuario("registros de tiempo", usuario)

    elif opcion == "4":

        departamento_dao = DepartamentoDAO()
        empleado = EmpleadoDAO().obtener_empleados(usuario["id_empleado"])
        departamento = departamento_dao.obtener_departamento(empleado["id_departamento"])
        if departamento:
            print(f"Departamento encontrado: {departamento.Nombre_Dept}")
        else:
            print("Departamento no encontrado.")
        otra_accion_usuario("departamentos", usuario)

    elif opcion == "5":

        usuario_dao = UsuarioDAO()
        nombre_user = usuario["nombre_user"]
        nueva_contrasena = input("Ingrese la nueva contraseña: ")
        if len(nueva_contrasena) < 8:
            print("La contraseña debe tener al menos 8 caracteres.")
            otra_accion_usuario("usuarios", usuario)
            return

        if usuario_dao.cambiar_contrasena(nombre_user, hashear(nueva_contrasena)):
            print("Contraseña actualizada exitosamente.")
        else:
            print("Ocurrió un error al cambiar la contraseña.")
        otra_accion_usuario("usuarios", usuario)

    elif opcion == "6":
        print("Saliendo del sistema...")
        return

    else:
        print("Opción no válida. Por favor, intente nuevamente.")
        menu_usuario(usuario)