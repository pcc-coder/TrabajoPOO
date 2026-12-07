from ClasesDAO import EmpleadoDAO, ProyectoDAO, AdministradorDAO, DepartamentoDAO, ProyectoAsignadoDAO, RegistroTiempoDAO
from MenuLogin.Login import inicio_sesion
from datetime import datetime
from ClasesDTO import EmpleadoDTO, UsuarioDTO, AdministradorDTO, ProyectoDTO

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
            5. Salir""")
        
        opcion_emp = input("Ingrese el número de la opción deseada: ")
        empleado_dao = EmpleadoDAO()
        
        if opcion_emp == "1":

            print(empleado_dao.listar_empleados())

            respuesta = input("¿Quiere realizar otra acción? (s/n)")

            if respuesta.lower() == "s":
                gestion_admin()
            else:
                print("Saliendo de la gestión de empleados.")
                return

        elif opcion_emp == "2":

            empleado = EmpleadoDTO
            empleado.Nombre = input("Ingrese el nombre del empleado: ")
            empleado.Direccion = input("Ingrese la dirección del empleado: ")
            empleado.Numero_Telefono = input("Ingrese el número de teléfono del empleado: ")
            empleado.Fecha_Inicio = datetime.today().strftime("%Y-%m-%d")
            empleado.Correo_Electronico = input("Ingrese el correo electrónico del empleado: ")
            empleado.Salario = int(input("Ingrese el salario del empleado: "))
            empleado.Id_Departamento = int(input("Ingrese el departamento del empleado: "))

            if empleado_dao.insertar_empleado(empleado):
                print("Empleado agregado exitosamente.")
                respuesta = input("¿Quiere realizar otra acción? (s/n)")
                if respuesta.lower() == "s":
                    gestion_admin()
                else:
                    print("Saliendo de la gestión de empleados.")
                    return
            else:
                print("Error al agregar el empleado. Por favor, intente nuevamente.")
                gestion_admin()

        elif opcion_emp == "3":

            empleado_id = int(input("Ingrese el ID del empleado a actualizar: "))
            empleado = empleado_dao.obtener_empleados(empleado_id)

            if empleado:

                nombre = input(f"Ingrese el nuevo nombre del empleado: ")
                direccion = input(f"Ingrese la nueva dirección del empleado: ")
                telefono = input(f"Ingrese el nuevo número de teléfono del empleado: ")
                correo = input(f"Ingrese el nuevo correo electrónico del empleado: ")
                salario = int(input(f"Ingrese el nuevo salario del empleado: "))
                fecha_inicio = input(f"Ingrese la nueva fecha de inicio del empleado (YYYY-MM-DD): ")
                departamento = int(input(f"Ingrese el nuevo departamento del empleado: "))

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

                empleado = EmpleadoDTO(empleado_id, nombre, direccion, telefono, correo, fecha_inicio, salario, departamento)

                if empleado_dao.actualizar_empleado(empleado):

                    print("Empleado actualizado exitosamente.")

                    respuesta = input("¿Quiere realizar otra acción? (s/n)")

                    if respuesta.lower() == "s":
                        gestion_admin()
                    else:
                        print("Saliendo de la gestión de empleados.")
                        return
                else:
                    print("Error al actualizar el empleado. Por favor, intente nuevamente.")
                    gestion_admin()
            else:
                print("Empleado no encontrado.")
                respuesta = input("¿Quiere realizar otra acción? (s/n)")
                if respuesta.lower() == "s":
                    gestion_admin()
                else:
                    print("Saliendo de la gestión de empleados.")
                    return
                
        elif opcion_emp == "4":

            empleado_id = int(input("Ingrese el ID del empleado a eliminar: "))
            
            if empleado_dao.eliminar_empleado(empleado_id):
                print("Empleado eliminado exitosamente.")
                respuesta = input("¿Quiere realizar otra acción? (s/n)")
                if respuesta.lower() == "s":
                    gestion_admin()
                else:
                    print("Saliendo de la gestión de empleados.")
                    return
            else:
                print("Error al eliminar el empleado.")
                respuesta = input("¿Quiere realizar otra acción? (s/n)")
                if respuesta.lower() == "s":
                    gestion_admin()
                else:
                    print("Saliendo de la gestión de empleados.")
                    return

        elif opcion_emp == "5":
            print("Saliendo de la gestión de empleados.")
            return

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
        
        if opcion_proy == "1":

            print(proyecto_dao.listar_proyectos())
            
            respuesta = input("¿Quiere realizar otra acción? (s/n)")
            if respuesta.lower() == "s":
                gestion_admin()
            else:
                print("Saliendo de la gestión de proyectos.")
                return

        elif opcion_proy == "2":

            proyecto = ProyectoDTO
            proyecto.Id_Proyecto = int(input("Ingrese el ID del proyecto: "))
            proyecto.Nombre_Proyecto = input("Ingrese el nombre del proyecto: ")
            proyecto.Descripcion = input("Ingrese la descripción del proyecto: ")
            proyecto.Fecha_Inicio_Proyecto = input("Ingrese la fecha de inicio del proyecto (YYYY-MM-DD): ")

            if proyecto_dao.insertar_proyecto(proyecto):
                print("Proyecto agregado exitosamente.")
                respuesta = input("¿Quiere realizar otra acción? (s/n)")
                if respuesta.lower() == "s":
                    gestion_admin()
                else:
                    print("Saliendo de la gestión de proyectos.")
                    return
            else:
                print("Ocurrió un error al agregar el proyecto. Por favor, intente nuevamente.")
                gestion_admin()

        elif opcion_proy == "3":

            proyecto_id = int(input("Ingrese el ID del proyecto a editar: "))
            proyecto = proyecto_dao.obtener_proyecto(proyecto_id)

            if proyecto:
            
                nombre_proyecto = input(f"Ingrese el nuevo nombre del proyecto: ")
                descripcion = input(f"Ingrese la nueva descripción del proyecto: ")
                fecha_inicio_proyecto = input(f"Ingrese la nueva fecha de inicio del proyecto (YYYY-MM-DD): ")

                if nombre_proyecto == "":
                    nombre_proyecto = proyecto.Nombre_Proyecto
                if descripcion == "":
                    descripcion = proyecto.Descripcion
                if fecha_inicio_proyecto == "":
                    fecha_inicio_proyecto = proyecto.Fecha_Inicio_Proyecto

                proyecto = ProyectoDTO(proyecto_id, nombre_proyecto, descripcion, fecha_inicio_proyecto)
                
                if proyecto_dao.actualizar_proyecto(proyecto):
                    print("Proyecto actualizado exitosamente.")
                else:
                    print("Ocurrió un error al actualizar el proyecto. Por favor, intente nuevamente.")
                    gestion_admin()
            
            else:
                print("Proyecto no encontrado.")
                respuesta = input("¿Quiere realizar otra acción? (s/n)")
                if respuesta.lower() == "s":
                    gestion_admin()
                else:
                    print("Saliendo de la gestión de proyectos.")
                    return

        elif opcion_proy == "4":
            proyecto_id = int(input("Ingrese el ID del proyecto a eliminar: "))
            if proyecto_dao.eliminar_proyecto(proyecto_id):
                print("Proyecto eliminado exitosamente.")
            else:
                print("Ocurrió un error al eliminar el proyecto. Por favor, intente nuevamente.")
                gestion_admin()

        elif opcion_proy == "5":
            print("Saliendo de la gestión de proyectos.")
            return

        elif opcion_proy == "6":

        elif opcion_proy == "7":

        elif opcion_proy == "8":

        elif opcion_proy == "9":
            print("Saliendo de la gestión de proyectos.")
            return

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

    elif opcion == "4":

        print("""Seleccione una opción:
            1. Ver lista de administradores
            2. Asignar administrador
            3. Eliminar administrador
            4. Volver al menú principal""")

    elif opcion == "5":

        print("""Seleccione una opción:
            1. Ver lista de departamentos
            2. Agregar departamento
            3. Actualizar departamento
            4. Eliminar departamento
            5. Volver al menú principal""")

    elif opcion == "6":

        print("""Seleccione una opción:
            1. Registrar tiempo en proyecto
            2. Listar registros de tiempo por empleado
            3. Listar registros de tiempo por proyecto
            4. Ver registros de tiempo por fecha
            5. Volver al menú principal""")

    elif opcion == "7":

        id_empleado = int(input("Ingrese el ID del empleado para generar el informe: "))
        informe = AdministradorDAO().generar_informe(id_empleado)
        AdministradorDAO().generar_informe_pdf(informe)