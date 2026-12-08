from ClasesDAO import EmpleadoDAO, ProyectoDAO, UsuarioDAO, AdministradorDAO, DepartamentoDAO, ProyectoAsignadoDAO, RegistroTiempoDAO
from MenuLogin.Login import inicio_sesion
from datetime import datetime
from hashlib import sha256
from ClasesDTO import EmpleadoDTO, UsuarioDTO, AdministradorDTO, ProyectoDTO, DepartamentoDTO, ProyectoAsignadoDTO, RegistroTiempoDTO


# ---------- Funciones de apoyo ----------

def leer_entero(mensaje: str, permitir_vacio: bool = False):
    while True:
        valor = input(mensaje).strip()
        if valor == "" and permitir_vacio:
            return None
        try:
            return int(valor)
        except ValueError:
            print("Debe ingresar un número entero.")

def leer_decimal(mensaje: str) -> float:
    while True:
        try:
            return float(input(mensaje).replace(",", "."))
        except ValueError:
            print("Debe ingresar un número (ej: 4.5).")

def hashear(texto: str) -> str:
    return sha256(texto.encode()).hexdigest()

def otra_accion(seccion: str) -> None:
    respuesta = input("¿Quiere realizar otra acción? (s/n)")
    if respuesta.lower() == "s":
        gestion_admin()
    elif respuesta.lower() == "n":
        print(f"Saliendo de la gestión de {seccion}.")
    else:
        print("Respuesta no válida. Por favor, ingrese 's' para sí o 'n' para no.")
        otra_accion(seccion)



def gestion_admin():
    print("""Seleccione una opción:
            1. Gestionar Empleados
            2. Gestionar Proyectos
            3. Gestionar Usuarios
            4. Gestionar Administradores
            5. Gestionar Departamentos
            6. Gestionar Registros de Tiempo
            7. Generar Informe por empleado
            8. Salir""")

    opcion = input("Ingrese el número de la opción deseada: ")

    if opcion == "1":

        print("""Gestión de Empleados
            Seleccione una opción:
            1. Ver lista de empleados
            2. Agregar empleado
            3. Actualizar información de un empleado
            4. Eliminar empleado
            5. Volver al menú principal""")

        opcion_emp = input("Ingrese el número de la opción deseada: ")
        empleado_dao = EmpleadoDAO()

        if opcion_emp == "1":

            empleados = empleado_dao.listar_empleados()

            if empleados:
                for emp in empleados:
                    print(f"ID: {emp.Id_Empleado} | {emp.Nombre} | {emp.Correo_Electronico} | {emp.Numero_Telefono} | "
                          f"Inicio: {emp.Fecha_Inicio} | Salario: {emp.Salario} | Depto: {emp.Id_Departamento}")
            else:
                print("No hay empleados registrados.")

            otra_accion("empleados")

        elif opcion_emp == "2":

            try:
                empleado = EmpleadoDTO(
                    None,   # el ID lo genera la base de datos
                    input("Ingrese el nombre del empleado: "),
                    input("Ingrese la dirección del empleado: "),
                    input("Ingrese el número de teléfono del empleado (+56912345678): "),
                    input("Ingrese el correo electrónico del empleado: "),
                    datetime.today().strftime("%Y-%m-%d"),
                    int(input("Ingrese el salario del empleado: ")),
                    int(input("Ingrese el ID del departamento del empleado: ")))
            except Exception as e:
                print(e)
                otra_accion("empleados")
                return

            if empleado_dao.insertar_empleado(empleado):
                print(f"Empleado agregado exitosamente con ID {empleado.Id_Empleado}.")
                otra_accion("empleados")
            else:
                print("Error al agregar el empleado. Por favor, intente nuevamente.")
                otra_accion("empleados")

        elif opcion_emp == "3":

            try:
                empleado_id = int(input("Ingrese el ID del empleado a actualizar: "))
            except ValueError:
                print("El ID debe ser un número entero.")
                otra_accion("empleados")
                return
            empleado = empleado_dao.obtener_empleados(empleado_id)

            if empleado:

                print("Deje el campo vacío (Enter) para mantener el valor actual.")
                nombre = input(f"Ingrese el nuevo nombre del empleado: ")
                direccion = input(f"Ingrese la nueva dirección del empleado: ")
                telefono = input(f"Ingrese el nuevo número de teléfono del empleado: ")
                correo = input(f"Ingrese el nuevo correo electrónico del empleado: ")
                salario = leer_entero(f"Ingrese el nuevo salario del empleado: ", permitir_vacio=True)
                fecha_inicio = input(f"Ingrese la nueva fecha de inicio del empleado (YYYY-MM-DD): ")
                departamento = leer_entero(f"Ingrese el nuevo departamento del empleado: ", permitir_vacio=True)

                if nombre == "":
                    nombre = empleado["nombre"]
                if direccion == "":
                    direccion = empleado["direccion"]
                if telefono == "":
                    telefono = empleado["numero_telefono"]
                if correo == "":
                    correo = empleado["correo_electronico"]
                if fecha_inicio == "":
                    fecha_inicio = empleado["fecha_inicio"]
                if salario is None:
                    salario = empleado["salario"]
                if departamento is None:
                    departamento = empleado["id_departamento"]

                try:
                    empleado = EmpleadoDTO(empleado_id, nombre, direccion, telefono, correo, fecha_inicio, salario, departamento)
                except Exception as e:
                    print(e)
                    otra_accion("empleados")
                    return

                if empleado_dao.actualizar_empleado(empleado):
                    print("Empleado actualizado exitosamente.")
                    otra_accion("empleados")
                else:
                    print("Error al actualizar el empleado. Por favor, intente nuevamente.")
                    otra_accion("empleados")
            else:
                print("Empleado no encontrado.")
                otra_accion("empleados")

        elif opcion_emp == "4":

            try:
                empleado_id = int(input("Ingrese el ID del empleado a eliminar: "))
            except ValueError:
                print("El ID debe ser un número entero.")
                otra_accion("empleados")
                return

            if not empleado_dao.obtener_empleados(empleado_id):
                print("Empleado no encontrado.")
                otra_accion("empleados")
                return

            if RegistroTiempoDAO().listar_registros_por_empleado(empleado_id):
                print("No se puede eliminar: el empleado tiene registros de tiempo asociados.")
                otra_accion("empleados")
                return

            if ProyectoAsignadoDAO().listar_proyectos_por_empleado(empleado_id):
                print("No se puede eliminar: el empleado tiene proyectos asignados. Desasígnelo primero.")
                otra_accion("empleados")
                return

            if UsuarioDAO().tiene_usuario(empleado_id):
                print("No se puede eliminar: el empleado tiene un usuario. Elimine el usuario primero.")
                otra_accion("empleados")
                return

            if empleado_dao.eliminar_empleado(empleado_id):
                print("Empleado eliminado exitosamente.")
            else:
                print("Error al eliminar el empleado.")
            otra_accion("empleados")

        elif opcion_emp == "5":
            gestion_admin()

        else:
            print("Opción inválida. Por favor, seleccione una opción válida.")
            gestion_admin()

    elif opcion == "2":

        print("""Seleccione una opción:
            1. Ver lista de proyectos
            2. Agregar proyecto
            3. Editar proyecto
            4. Eliminar proyecto
            5. Asignar proyecto a empleado
            6. Ver proyectos asignados a un empleado
            7. Ver empleados asignados a un proyecto
            8. Desasignar a un empleado de un proyecto
            9. Volver al menú principal""")

        opcion_proy = input("Ingrese el número de la opción deseada: ")
        proyecto_dao = ProyectoDAO()
        asignado_dao = ProyectoAsignadoDAO()

        if opcion_proy == "1":

            proyectos = proyecto_dao.listar_proyectos()

            if proyectos:
                for proy in proyectos:
                    print(f"ID: {proy.Id_Proyecto} | {proy.Nombre_Proyecto} | Inicio: {proy.Fecha_Inicio_Proyecto} | {proy.Descripcion}")
            else:
                print("No hay proyectos registrados.")

            otra_accion("proyectos")

        elif opcion_proy == "2":

            try:
                proyecto = ProyectoDTO(
                    None,   # el ID lo genera la base de datos
                    input("Ingrese el nombre del proyecto: "),
                    input("Ingrese la descripción del proyecto: "),
                    input("Ingrese la fecha de inicio del proyecto (YYYY-MM-DD): "))
            
            except Exception as e:
                print(e)
                otra_accion("proyectos")
                return

            if proyecto_dao.insertar_proyecto(proyecto):
                print(f"Proyecto agregado exitosamente con ID {proyecto.Id_Proyecto}.")
                otra_accion("proyectos")
            else:
                print("Ocurrió un error al agregar el proyecto. Por favor, intente nuevamente.")
                otra_accion("proyectos")

        elif opcion_proy == "3":

            try:
                proyecto_id = int(input("Ingrese el ID del proyecto a editar: "))
            except ValueError:
                print("El ID debe ser un número entero.")
                otra_accion("proyectos")
                return
            proyecto = proyecto_dao.obtener_proyecto(proyecto_id)

            if proyecto:

                print("Deje el campo vacío (Enter) para mantener el valor actual.")
                nombre_proyecto = input(f"Ingrese el nuevo nombre del proyecto: ")
                descripcion = input(f"Ingrese la nueva descripción del proyecto: ")
                fecha_inicio_proyecto = input(f"Ingrese la nueva fecha de inicio del proyecto (YYYY-MM-DD): ")

                if nombre_proyecto == "":
                    nombre_proyecto = proyecto.Nombre_Proyecto
                if descripcion == "":
                    descripcion = proyecto.Descripcion
                if fecha_inicio_proyecto == "":
                    fecha_inicio_proyecto = proyecto.Fecha_Inicio_Proyecto

                try:
                    proyecto = ProyectoDTO(proyecto_id, nombre_proyecto, descripcion, fecha_inicio_proyecto)
                except Exception as e:
                    print(e)
                    otra_accion("proyectos")
                    return

                if proyecto_dao.actualizar_proyecto(proyecto):
                    print("Proyecto actualizado exitosamente.")
                    otra_accion("proyectos")
                else:
                    print("Ocurrió un error al actualizar el proyecto. Por favor, intente nuevamente.")
                    otra_accion("proyectos")

            else:
                print("Proyecto no encontrado.")
                otra_accion("proyectos")

        elif opcion_proy == "4":

            try:
                proyecto_id = int(input("Ingrese el ID del proyecto a eliminar: "))
            except ValueError:
                print("El ID debe ser un número entero.")
                otra_accion("proyectos")
                return

            if proyecto_dao.obtener_proyecto(proyecto_id) is None:
                print("Proyecto no encontrado.")
                otra_accion("proyectos")
                return

            if RegistroTiempoDAO().listar_registros_por_proyecto(proyecto_id):
                print("No se puede eliminar: el proyecto tiene registros de tiempo asociados.")
                otra_accion("proyectos")
                return

            if ProyectoAsignadoDAO().listar_empleados_por_proyecto(proyecto_id):
                print("No se puede eliminar: el proyecto tiene empleados asignados. Desasígnelos primero.")
                otra_accion("proyectos")
                return

            if proyecto_dao.eliminar_proyecto(proyecto_id):
                print("Proyecto eliminado exitosamente.")
                otra_accion("proyectos")
            else:
                print("Ocurrió un error al eliminar el proyecto. Por favor, intente nuevamente.")
                otra_accion("proyectos")

        elif opcion_proy == "5":

            try:
                id_proyecto = int(input("Ingrese el ID del proyecto: "))
                id_empleado = int(input("Ingrese el ID del empleado a asignar: "))
            except ValueError:
                print("El ID debe ser un número entero.")
                otra_accion("proyectos")
                return

            try:
                # El DTO valida que el proyecto y el empleado existan
                asignacion = ProyectoAsignadoDTO(id_proyecto, id_empleado)
            except Exception as e:
                print(f"No se pudo asignar: {e}")
                otra_accion("proyectos")
                return

            if asignado_dao.asignar_empleado_proyecto(asignacion.Id_Empleado, asignacion.Id_Proyecto):
                print("Empleado asignado al proyecto exitosamente.")
            else:
                print("Ocurrió un error al asignar el empleado.")
            otra_accion("proyectos")

        elif opcion_proy == "6":

            try:
                id_empleado = int(input("Ingrese el ID del empleado: "))
            except ValueError:
                print("El ID debe ser un número entero.")
                otra_accion("proyectos")
                return
            proyectos = asignado_dao.listar_proyectos_por_empleado(id_empleado)

            if proyectos:
                print(f"Proyectos asignados al empleado {id_empleado}:")
                for (id_proyecto,) in proyectos:
                    proyecto = proyecto_dao.obtener_proyecto(id_proyecto)
                    nombre = proyecto.Nombre_Proyecto if proyecto else "(no encontrado)"
                    print(f"  ID: {id_proyecto} | {nombre}")
            else:
                print("El empleado no tiene proyectos asignados.")
            otra_accion("proyectos")

        elif opcion_proy == "7":

            try:
                id_proyecto = int(input("Ingrese el ID del proyecto: "))
            except ValueError:
                print("El ID debe ser un número entero.")
                otra_accion("proyectos")
                return
            empleados = asignado_dao.listar_empleados_por_proyecto(id_proyecto)

            if empleados:
                empleado_dao = EmpleadoDAO()
                print(f"Empleados asignados al proyecto {id_proyecto}:")
                for (id_empleado,) in empleados:
                    empleado = empleado_dao.obtener_empleados(id_empleado)
                    nombre = empleado["nombre"] if empleado else "(no encontrado)"
                    print(f"  ID: {id_empleado} | {nombre}")
            else:
                print("El proyecto no tiene empleados asignados.")
            otra_accion("proyectos")

        elif opcion_proy == "8":

            try:
                id_proyecto = int(input("Ingrese el ID del proyecto: "))
                id_empleado = int(input("Ingrese el ID del empleado a desasignar: "))
            except ValueError:
                print("El ID debe ser un número entero.")
                otra_accion("proyectos")
                return

            if asignado_dao.eliminar_empleado_proyecto(id_empleado, id_proyecto):
                print("Empleado desasignado del proyecto exitosamente.")
            else:
                print("Ocurrió un error al desasignar el empleado.")
            otra_accion("proyectos")

        elif opcion_proy == "9":
            gestion_admin()

        else:
            print("Opción inválida. Por favor, seleccione una opción válida.")
            gestion_admin()

    elif opcion == "3":

        print("""Seleccione una opción:
            1. Ver lista de usuarios
            2. Asignar usuario
            3. Cambiar contraseña de usuario
            4. Cambiar tipo de usuario
            5. Eliminar usuario
            6. Volver al menú principal""")

        opcion_user = input("Ingrese el número de la opción deseada: ")
        usuario_dao = UsuarioDAO()

        if opcion_user == "1":

            usuarios = usuario_dao.listar_usuarios()

            if usuarios:
                # Solo la contraseña se guarda hasheada; el nombre de usuario va tal cual
                for (nombre_usuario,) in usuarios:
                    print(f"  {nombre_usuario}")
            else:
                print("No hay usuarios registrados.")
            otra_accion("usuarios")

        elif opcion_user == "2":

            try:
                id_empleado = int(input("Ingrese el ID del empleado al que se le asignará el usuario: "))
            except ValueError:
                print("El ID debe ser un número entero.")
                otra_accion("usuarios")
                return
            empleado = EmpleadoDAO().obtener_empleados(id_empleado)

            if not empleado:
                print("Empleado no encontrado.")
                otra_accion("usuarios")
                return

            nombre_user = input("Ingrese el nombre de usuario: ")
            contrasena_user = input("Ingrese la contraseña: ")
            if len(contrasena_user) < 8:
                print("La contraseña debe tener al menos 8 caracteres.")
                otra_accion("usuarios")
                return
            tipo_usuario = input("Ingrese el tipo de usuario (Administrador/Empleado): ")

            try:
                usuario = UsuarioDTO(id_empleado, empleado["nombre"], empleado["direccion"], empleado["numero_telefono"],
                                     empleado["correo_electronico"], empleado["fecha_inicio"], empleado["salario"], empleado["id_departamento"],
                                     nombre_user, hashear(contrasena_user), tipo_usuario)
            except Exception as e:
                print(e)
                otra_accion("usuarios")
                return

            if usuario_dao.asignar_usuario(usuario):
                print("Usuario asignado exitosamente.")
            else:
                print("Ocurrió un error al asignar el usuario.")
            otra_accion("usuarios")

        elif opcion_user == "3":

            nombre_user = input("Ingrese el nombre de usuario: ")
            nueva_contrasena = input("Ingrese la nueva contraseña: ")
            if len(nueva_contrasena) < 8:
                print("La contraseña debe tener al menos 8 caracteres.")
                otra_accion("usuarios")
                return

            if usuario_dao.cambiar_contrasena(nombre_user, hashear(nueva_contrasena)):
                print("Contraseña actualizada exitosamente.")
            else:
                print("Ocurrió un error al cambiar la contraseña.")
            otra_accion("usuarios")

        elif opcion_user == "4":

            nombre_user = input("Ingrese el nombre de usuario: ")
            tipo_usuario = input("Ingrese el nuevo tipo de usuario (Administrador/Empleado): ")

            if tipo_usuario.upper() not in ["ADMINISTRADOR", "EMPLEADO"]:
                print("El tipo de usuario no es valido.")
            elif usuario_dao.actualizar_tipo_usuario(nombre_user, tipo_usuario.capitalize()):
                print("Tipo de usuario actualizado exitosamente.")
            else:
                print("Ocurrió un error al cambiar el tipo de usuario.")
            otra_accion("usuarios")

        elif opcion_user == "5":

            nombre_user = input("Ingrese el nombre de usuario a eliminar: ")

            if usuario_dao.eliminar_usuario(nombre_user):
                print("Usuario eliminado exitosamente.")
            else:
                print("Ocurrió un error al eliminar el usuario.")
            otra_accion("usuarios")

        elif opcion_user == "6":
            gestion_admin()

        else:
            print("Opción inválida. Por favor, seleccione una opción válida.")
            gestion_admin()

    elif opcion == "4":

        print("""Seleccione una opción:
            1. Ver lista de administradores
            2. Asignar administrador
            3. Eliminar administrador
            4. Volver al menú principal""")

        opcion_adm = input("Ingrese el número de la opción deseada: ")
        admin_dao = AdministradorDAO()

        if opcion_adm == "1":

            admins = admin_dao.listar_admins()

            if admins:
                for id_empleado, nombre, nombre_user in admins:
                    print(f"  ID empleado: {id_empleado} | {nombre} | Usuario: {nombre_user}")
            else:
                print("No hay administradores registrados.")
            otra_accion("administradores")

        elif opcion_adm == "2":

            try:
                id_empleado = int(input("Ingrese el ID del empleado a asignar como administrador: "))
            except ValueError:
                print("El ID debe ser un número entero.")
                otra_accion("administradores")
                return

            if not EmpleadoDAO().obtener_empleados(id_empleado):
                print("Empleado no encontrado.")
            elif admin_dao.asignar_admin(id_empleado):
                print("Administrador asignado exitosamente.")
            else:
                print("No se pudo asignar: el empleado debe tener un usuario (Gestionar Usuarios > Asignar usuario).")
            otra_accion("administradores")

        elif opcion_adm == "3":

            try:
                id_empleado = int(input("Ingrese el ID del administrador a eliminar: "))
            except ValueError:
                print("El ID debe ser un número entero.")
                otra_accion("administradores")
                return

            if admin_dao.eliminar_admin(id_empleado):
                print("Administrador eliminado exitosamente.")
            else:
                print("No se pudo eliminar: ese empleado no es administrador.")
            otra_accion("administradores")

        elif opcion_adm == "4":
            gestion_admin()

        else:
            print("Opción inválida. Por favor, seleccione una opción válida.")
            gestion_admin()

    elif opcion == "5":

        print("""Seleccione una opción:
            1. Ver lista de departamentos
            2. Agregar departamento
            3. Actualizar departamento
            4. Eliminar departamento
            5. Volver al menú principal""")

        opcion_dep = input("Ingrese el número de la opción deseada: ")
        departamento_dao = DepartamentoDAO()

        if opcion_dep == "1":

            departamentos = departamento_dao.listar_departamentos()

            if departamentos:
                for dep in departamentos:
                    print(f"ID: {dep.Id_Departamento} | {dep.Nombre_Dept} | Gerente (ID empleado): {dep.Gerente_Asociado if dep.Gerente_Asociado else '(sin gerente)'}")
            else:
                print("No hay departamentos registrados.")
            otra_accion("departamentos")

        elif opcion_dep == "2":

            try:
                departamento = DepartamentoDTO(
                    int(input("Ingrese el ID del departamento: ")),
                    input("Ingrese el nombre del departamento: "),
                    leer_entero("Ingrese el ID del gerente del departamento (Enter si aún no tiene): ", permitir_vacio=True))
            except Exception as e:
                print(e)
                otra_accion("departamentos")
                return

            if departamento_dao.agregar_departamento(departamento):
                print("Departamento agregado exitosamente.")
            else:
                print("Ocurrió un error al agregar el departamento.")
            otra_accion("departamentos")

        elif opcion_dep == "3":

            try:
                id_departamento = int(input("Ingrese el ID del departamento a actualizar: "))
            except ValueError:
                print("El ID debe ser un número entero.")
                otra_accion("departamentos")
                return
            actual = None
            departamento = departamento_dao.obtener_departamento(id_departamento)
            if departamento:
                actual = DepartamentoDTO(departamento.Id_Departamento, departamento.Nombre_Dept, departamento.Gerente_Asociado)
            else:
                print("Departamento no encontrado.")
                otra_accion("departamentos")
                return

            if actual:

                print("Deje el campo vacío (Enter) para mantener el valor actual.")
                nombre_dept = input("Ingrese el nuevo nombre del departamento: ")
                gerente = leer_entero("Ingrese el ID del nuevo gerente: ", permitir_vacio=True)

                if nombre_dept == "":
                    nombre_dept = actual.Nombre_Dept
                if gerente is None:
                    gerente = actual.Gerente_Asociado

                try:
                    departamento = DepartamentoDTO(id_departamento, nombre_dept, gerente)
                except Exception as e:
                    print(e)
                    otra_accion("departamentos")
                    return

                if departamento_dao.actualizar_departamento(departamento):
                    print("Departamento actualizado exitosamente.")
                else:
                    print("Ocurrió un error al actualizar el departamento.")
            else:
                print("Departamento no encontrado.")
            otra_accion("departamentos")

        elif opcion_dep == "4":

            try:
                id_departamento = int(input("Ingrese el ID del departamento a eliminar: "))
            except ValueError:
                print("El ID debe ser un número entero.")
                otra_accion("departamentos")
                return

            if departamento_dao.obtener_departamento(id_departamento) is None:
                print("Departamento no encontrado.")
                otra_accion("departamentos")
                return

            if departamento_dao.tiene_empleados(id_departamento):
                print("No se puede eliminar: el departamento tiene empleados. Cámbielos de departamento primero.")
                otra_accion("departamentos")
                return

            if departamento_dao.eliminar_departamento(id_departamento):
                print("Departamento eliminado exitosamente.")
            else:
                print("Ocurrió un error al eliminar el departamento.")
            otra_accion("departamentos")

        elif opcion_dep == "5":
            gestion_admin()

        else:
            print("Opción inválida. Por favor, seleccione una opción válida.")
            gestion_admin()

    elif opcion == "6":

        print("""Seleccione una opción:
            1. Registrar tiempo en proyecto
            2. Listar registros de tiempo por empleado
            3. Listar registros de tiempo por proyecto
            4. Ver registros de tiempo por fecha
            5. Volver al menú principal""")

        opcion_reg = input("Ingrese el número de la opción deseada: ")
        registro_dao = RegistroTiempoDAO()

        if opcion_reg == "1":

            fecha = input("Ingrese la fecha (YYYY-MM-DD, Enter para hoy): ")
            if fecha == "":
                fecha = datetime.today().strftime("%Y-%m-%d")

            try:
                registro = RegistroTiempoDTO(
                    fecha,
                    leer_decimal("Ingrese las horas trabajadas: "),
                    input("Ingrese una descripción del trabajo realizado: "),
                    int(input("Ingrese el ID del empleado: ")),
                    int(input("Ingrese el ID del proyecto: ")))
            except Exception as e:
                print(e)
                otra_accion("registros de tiempo")
                return

            if registro_dao.registrar_tiempo(registro):
                print("Tiempo registrado exitosamente.")
            else:
                print("Ocurrió un error al registrar el tiempo.")
            otra_accion("registros de tiempo")

        elif opcion_reg == "2":

            try:
                id_empleado = int(input("Ingrese el ID del empleado: "))
            except ValueError:
                print("El ID debe ser un número entero.")
                otra_accion("registros de tiempo")
                return
            registros = registro_dao.listar_registros_por_empleado(id_empleado)

            if registros:
                for id_empleado, id_proyecto, fecha_reg, horas, descripcion in registros:
                    print(f"  Empleado: {id_empleado} | Proyecto: {id_proyecto} | Fecha: {fecha_reg} | Horas: {horas} | {descripcion}")
            else:
                print("No hay registros para ese empleado.")
            otra_accion("registros de tiempo")

        elif opcion_reg == "3":

            try:
                id_proyecto = int(input("Ingrese el ID del proyecto: "))
            except ValueError:
                print("El ID debe ser un número entero.")
                otra_accion("registros de tiempo")
                return
            registros = registro_dao.listar_registros_por_proyecto(id_proyecto)

            if registros:
                for id_empleado, id_proyecto, fecha_reg, horas, descripcion in registros:
                    print(f"  Empleado: {id_empleado} | Proyecto: {id_proyecto} | Fecha: {fecha_reg} | Horas: {horas} | {descripcion}")
            else:
                print("No hay registros para ese proyecto.")
            otra_accion("registros de tiempo")

        elif opcion_reg == "4":

            fecha = input("Ingrese la fecha (YYYY-MM-DD): ")

            try:
                fecha = datetime.strptime(fecha, "%Y-%m-%d").date()
            except ValueError:
                print("La fecha debe tener el formato YYYY-MM-DD")
                otra_accion("registros de tiempo")
                return

            registros = registro_dao.listar_registros_por_fecha(fecha)

            if registros:
                for id_empleado, id_proyecto, fecha_reg, horas, descripcion in registros:
                    print(f"  Empleado: {id_empleado} | Proyecto: {id_proyecto} | Fecha: {fecha_reg} | Horas: {horas} | {descripcion}")
            else:
                print("No hay registros para esa fecha.")
            otra_accion("registros de tiempo")

        elif opcion_reg == "5":
            gestion_admin()

        else:
            print("Opción inválida. Por favor, seleccione una opción válida.")
            gestion_admin()

    elif opcion == "7":

        id_empleado = input("Ingrese el ID del empleado para generar el informe: ")
        admin_dao = AdministradorDAO()

        try:
            informe = admin_dao.generar_informe(int(id_empleado))
        except ValueError:
            print("El ID del empleado debe ser un número entero.")
            otra_accion("informes")
            return
        except Exception as e:
            print(f"Ocurrió un error al generar el informe: {e}")
            otra_accion("informes")
            return

        if informe:
            ruta = admin_dao.generar_informe_pdf(informe)
            if ruta:
                print(f"Informe generado en: {ruta}")
            else:
                print("Ocurrió un error al generar el PDF.")
        else:
            print("No se pudo generar el informe.")
        otra_accion("informes")

    elif opcion == "8":
        print("Saliendo del sistema.")
        return

    else:
        print("Opción inválida. Por favor, seleccione una opción válida.")
        gestion_admin()
