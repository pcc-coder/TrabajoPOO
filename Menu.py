import datetime

from ClasesDAO import EmpleadoDAO, ProyectoDAO, UsuarioDAO, AdministradorDAO, DepartamentoDAO, ProyectoAsignadoDAO, RegistroTiempoDAO
from Login import inicio_sesion

def gestion_admin():
    usuario = inicio_sesion()
    if usuario is None:
        print("No fue posible iniciar sesión. Por favor, intente nuevamente.")
        return

    elif usuario["tipo_usuario"] != "Administrador":
        print("Acceso denegado. Solo los administradores pueden acceder a esta sección.")
        return
    
    elif usuario["tipo_usuario"] == "Administrador":
        i = 1
        while i>0:
            if i == 1:
                print("""Seleccione una opción:
                        1. Gestionar Empleados
                        2. Gestionar Proyectos
                        3. Gestionar Usuarios
                        4. Gestionar Administradores
                        5. Gestionar Departamentos
                        6. Gestionar Proyectos Asignados
                        7. Gestionar Registros de Tiempo
                        8. Generar Informes
                        9. Salir""")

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
                    
                    if opcion_emp == "1":
                        print(EmpleadoDAO.listar_empleados())

                    elif opcion_emp == "2":

                        empleado = []
                        empleado.append(input("Ingrese el nombre del empleado: "))
                        empleado.append(input("Ingrese la dirección del empleado: "))
                        empleado.append(input("Ingrese el número de teléfono del empleado: "))
                        empleado.append(datetime.datetime.today().strftime("%Y-%m-%d"))
                        empleado.append(input("Ingrese el correo electrónico del empleado: "))
                        empleado.append(float(input("Ingrese el salario del empleado: ")))
                        empleado.append(input("Ingrese el departamento del empleado: "))

                        if EmpleadoDAO.insertar_empleado(empleado):
                            print("Empleado agregado exitosamente.")
                        else:
                            print("Error al agregar el empleado. Por favor, intente nuevamente.")

                    elif opcion_emp == "3":
                        empleado_id = int(input("Ingrese el ID del empleado a actualizar: "))
                        empleado = EmpleadoDAO.obtener_empleados(empleado_id)
                        if empleado:
                            if EmpleadoDAO.actualizar_empleado(empleado):
                                print("Empleado actualizado exitosamente.")
                            else:
                                print("Error al actualizar el empleado. Por favor, intente nuevamente.")
                        else:
                            print("Empleado no encontrado.")

                    elif opcion_emp == "4":
                        empleado_id = int(input("Ingrese el ID del empleado a eliminar: "))
                        if EmpleadoDAO.eliminar_empleado(empleado_id):
                            print("Empleado eliminado exitosamente.")
                        else:
                            print("Error al eliminar el empleado. Por favor, intente nuevamente.")

                    elif opcion_emp == "5":
                        print("Saliendo de la gestión de empleados.")
                        i=0

                    else:
                        print("Opción inválida. Por favor, seleccione una opción válida.")

                elif opcion == "2":

                    print("""Seleccione una opción:
                        1. Ver lista de proyectos
                        2. Agregar proyecto
                        3. Editar proyecto
                        4. Eliminar proyecto
                        5. Salir""")                
                    
                    opcion_proy = input("Ingrese el número de la opción deseada: ")
                    
                    if opcion_proy == "1":
                        print(ProyectoDAO.listar_proyectos())

                    elif opcion_proy == "2":

                        proyecto = []
                        proyecto.append(input("Ingrese el nombre del proyecto: "))
                        proyecto.append(input("Ingrese la descripción del proyecto: "))
                        proyecto.append(input("Ingrese la fecha de inicio del proyecto (YYYY-MM-DD): "))

                        if ProyectoDAO.insertar_proyecto(proyecto):
                            print("Proyecto agregado exitosamente.")
                        else:
                            print("Ocurrió un error al agregar el proyecto. Por favor, intente nuevamente.")

                    elif opcion_proy == "3":
                        proyecto_id = int(input("Ingrese el ID del proyecto a editar: "))
                        proyecto = ProyectoDAO.obtener_proyecto(proyecto_id)
                        if proyecto:
                            if ProyectoDAO.actualizar_proyecto(proyecto):
                                print("Proyecto actualizado exitosamente.")
                            else:
                                print("Ocurrió un error al actualizar el proyecto. Por favor, intente nuevamente.")
                        else:
                            print("Proyecto no encontrado.")

                    elif opcion_proy == "4":
                        proyecto_id = int(input("Ingrese el ID del proyecto a eliminar: "))
                        if ProyectoDAO.eliminar_proyecto(proyecto_id):
                            print("Proyecto eliminado exitosamente.")
                        else:
                            print("Ocurrió un error al eliminar el proyecto. Por favor, intente nuevamente.")

                elif opcion == "3":
                   