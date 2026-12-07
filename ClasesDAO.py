from Conexion import Conectar
from ClasesDTO import EmpleadoDTO, UsuarioDTO, ProyectoDTO, DepartamentoDTO, ProyectoAsignadoDTO, Registro_tiempoDTO, AdministradorDTO
import csv
from datetime import datetime
from pathlib import Path
from fpdf import FPDF, XPos, YPos

class EmpleadoDAO:
    
    def insertar_empleado(self, empleado) -> bool:
        try:
            sql = "INSERT INTO empleados (id_empleado, nombre, direccion, numero_telefono, fecha_inicio, correo, salario, id_departamento) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"
            conx = Conectar()
            cursor = conx.cursor()
            
            try:
                cursor.execute(sql, (empleado.Id_Empleado, empleado.Nombre, empleado.Direccion, empleado.Numero_Telefono, empleado.Fecha_Inicio, empleado.Correo_Electronico, empleado.Salario, empleado.Id_Departamento))
            except Exception as e:
                print(e)
            conx.commit()
            conx.close()
            return True
            
        except Exception as e:
            print(e)
            return False

    def obtener_empleados(self, id_empleado) -> dict:
        try:
            sql = "SELECT * FROM empleados WHERE id_empleado = %s"
            conx = Conectar()
            cursor = conx.cursor(dictionary=True)
            try:
                cursor.execute(sql, (id_empleado,))
            except Exception as e:
                print(e)

            empleado = {}
            empleado = cursor.fetchone()
            conx.close()

            if isinstance(empleado, dict):
                return empleado
        
        except Exception as e:
            print(e)
            return {}
        
    def actualizar_empleado(self, empleado) -> bool:
        try:
            sql = "UPDATE empleados SET nombre = COALESCE(%s, nombre), direccion = COALESCE(%s, direccion), numero_telefono = COALESCE(%s, numero_telefono), fecha_inicio = COALESCE(%s, fecha_inicio), correo = COALESCE(%s, correo), salario = COALESCE(%s, salario), id_departamento = COALESCE(%s, id_departamento) WHERE id_empleado = %s"
            conx = Conectar()
            cursor = conx.cursor()

            try:
                cursor.execute(sql,(empleado.Nombre, empleado.Direccion, empleado.Numero_Telefono, empleado.Fecha_Inicio, empleado.Correo_Electronico, empleado.Salario, empleado.Id_Departamento, empleado.Id_Empleado))
            except Exception as e:
                print(e)
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False

    def eliminar_empleado(self, id_empleado:int) -> bool:
        try:
            sql = "DELETE FROM empleados WHERE id_empleado = %s"
            conx = Conectar()
            cursor = conx.cursor()

            try:
                cursor.execute(sql, (id_empleado,))
            except Exception as e:
                print(e)
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False

    def listar_empleados(self) -> list:
        try:
            # Columnas explícitas, en el mismo orden que el constructor de EmpleadoDTO
            sql = "SELECT id_empleado, nombre, direccion, numero_telefono, correo, fecha_inicio, salario, id_departamento FROM empleados"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql)
            except Exception as e:
                print(e)
                
            empleados = cursor.fetchall()
            lista_empleados = list()

            for per in empleados:
                try:
                    empleado = EmpleadoDTO(per[0], per[1], per[2], per[3], per[4], per[5], per[6], per[7])
                    lista_empleados.append(empleado)
                except Exception as e:
                    print(e)

            conx.close()

            return lista_empleados
        
        except Exception as e:
            print(e)
            return list()

class UsuarioDAO:

    def asignar_usuario(self, usuario) -> bool:
        try:
            sql = "INSERT INTO usuarios (id_empleado, nombre_usuario, contrasena_usuario, tipo_usuario) VALUES (%s, %s, %s, %s)"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql, (usuario.Id_Empleado, usuario.Nombre_user, usuario.Contrasena_user, usuario.Tipo_usuario))
            except Exception as e:
                print(e)
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False

    def cambiar_contrasena(self, nombre_usuario, nueva_contrasena) -> bool:
        try:
            sql = "UPDATE usuarios SET contrasena_usuario = %s WHERE nombre_usuario = %s"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql, (nueva_contrasena, nombre_usuario))
            except Exception as e:
                print(e)
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False

    def actualizar_tipo_usuario(self, nombre_usuario, tipo_usuario) -> bool:
        try:
            sql = "UPDATE usuarios SET tipo_usuario = %s WHERE nombre_usuario = %s"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql, (tipo_usuario, nombre_usuario))
            except Exception as e:
                print(e)
            conx.commit()
            conx.close()
            return True
        
        except Exception as e:
            print(e)
            return False

    def eliminar_usuario(self, nombre_usuario) -> bool:
        try:
            sql = "DELETE FROM usuarios WHERE nombre_usuario = %s"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql, (nombre_usuario,))
            except Exception as e:
                print(e)
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False

    def listar_usuarios(self) -> list:
        try:
            sql = "SELECT nombre_usuario FROM usuarios"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql)
            except Exception as e:
                print(e)
                
            lista_usuarios = list()
            lista_usuarios = list(cursor.fetchall())

            conx.close()

            return lista_usuarios
        
        except Exception as e:
            print(e)
            return list()

class ProyectoDAO:
    
    def insertar_proyecto(self, proyecto) -> bool:
        try:
            sql = "INSERT INTO proyectos (id_proyecto, nombre_proyecto, descripcion_proyecto, fecha_inicio) VALUES (%s, %s, %s, %s)"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql, (proyecto.Id_Proyecto, proyecto.Nombre_Proyecto, proyecto.Descripcion, proyecto.Fecha_Inicio_Proyecto))
            except Exception as e:
                print(e)
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False

    def listar_proyectos(self) -> list:
        try:
            sql = "SELECT id_proyecto, nombre_proyecto, descripcion_proyecto, fecha_inicio FROM proyectos"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql)
            except Exception as e:
                print(e)
                
            proyectos = cursor.fetchall()
            lista_proyectos = list()

            for per in proyectos:
                try:
                    proyecto = ProyectoDTO(per[0], per[1], per[2], per[3])
                    lista_proyectos.append(proyecto)
                except Exception as e:
                    print(e)

            conx.commit()
            conx.close()

            return lista_proyectos
        
        except Exception as e:
            print(e)
            return list()

    def obtener_proyecto(self, id_proyecto) -> ProyectoDTO:
        try:
            sql = "SELECT id_proyecto, nombre_proyecto, descripcion_proyecto, fecha_inicio FROM proyectos WHERE id_proyecto = %s"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql, (id_proyecto,))
            except Exception as e:
                print(e)
                
            proyecto = cursor.fetchone()
            conx.close()

            if proyecto is not None:
                return ProyectoDTO(proyecto[0], proyecto[1], proyecto[2], proyecto[3])
            else:
                return None
        
        except Exception as e:
            print(e)
            return None
    
    def actualizar_proyecto(self, proyecto) -> bool:
        try:
            sql = "UPDATE proyectos SET nombre_proyecto = COALESCE(%s, nombre_proyecto), descripcion_proyecto = COALESCE(%s, descripcion_proyecto), fecha_inicio = COALESCE(%s, fecha_inicio) WHERE id_proyecto = %s"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql, (proyecto.Nombre_Proyecto, proyecto.Descripcion, proyecto.Fecha_Inicio_Proyecto, proyecto.Id_Proyecto))
            except Exception as e:
                print(e)
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False
        
    def eliminar_proyecto(self, id_proyecto) -> bool:
        try:
            sql = "DELETE FROM proyectos WHERE id_proyecto = %s"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql, (id_proyecto,))
            except Exception as e:
                print(e)
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False

class ProyectoAsignadoDAO:
    
    def asignar_empleado_proyecto(self, id_empleado, id_proyecto) -> bool:
        try:
            sql = "INSERT INTO proyecto_asignado (id_empleado, id_proyecto) VALUES (%s, %s)"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql, (id_empleado, id_proyecto))
            except Exception as e:
                print(e)
            conx.commit()
            conx.close()
            return True
        except Exception as e:
            print(e)
            return False
            
    def eliminar_empleado_proyecto(self, id_empleado, id_proyecto) -> bool:
        try:
            sql = "DELETE FROM proyecto_asignado WHERE id_empleado = %s AND id_proyecto = %s"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql, (id_empleado, id_proyecto))
            except Exception as e:
                print(e)
            conx.commit()
            conx.close()
            return True
        except Exception as e:
            print(e)
            return False
        
    def listar_empleados_por_proyecto(self, id_proyecto) -> list:
        try:
            sql = "SELECT id_empleado FROM proyecto_asignado WHERE id_proyecto = %s"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql, (id_proyecto,))
            except Exception as e:
                print(e)
            empleados = cursor.fetchall()
            conx.close()
            return empleados
        except Exception as e:
            print(e)
            return list()

    def listar_proyectos_por_empleado(self, id_empleado) -> list:
        try:
            sql = "SELECT id_proyecto FROM proyecto_asignado WHERE id_empleado = %s"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql, (id_empleado,))
            except Exception as e:
                print(e)
            proyectos = cursor.fetchall()
            conx.close()
            return proyectos
        except Exception as e:
            print(e)
            return list()

class RegistroTiempoDAO:
    
    def registrar_tiempo(self, registro) -> bool:
        try:
            sql = "INSERT INTO registro_tiempo (id_empleado, id_proyecto, fecha, horas_trabajadas) VALUES (%s, %s, %s, %s)"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql, (registro.Id_Empleado, registro.Id_Proyecto, registro.Fecha, registro.Horas_trabajadas))
            except Exception as e:
                print(e)
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False
        
    def listar_registros_por_empleado(self, id_empleado) -> list:
        try:
            sql = "SELECT * FROM registro_tiempo WHERE id_empleado = %s"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql, (id_empleado,))
            except Exception as e:
                print(e)
            registros = cursor.fetchall()
            conx.close()
            return registros
        except Exception as e:
            print(e)
            return list()
        
    def listar_registros_por_proyecto(self, id_proyecto) -> list:
        try:
            sql = "SELECT * FROM registro_tiempo WHERE id_proyecto = %s"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql, (id_proyecto,))
            except Exception as e:
                print(e)
            registros = cursor.fetchall()
            conx.close()
            return registros
        except Exception as e:
            print(e)
            return list()
        
    def listar_registros_por_fecha(self, fecha) -> list:
        try:
            sql = "SELECT id_empleado, id_proyecto, fecha, horas_trabajadas FROM registro_tiempo WHERE fecha = %s"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql, (fecha,))
            except Exception as e:
                print(e)
            registros = cursor.fetchall()
            conx.close()
            return registros
        except Exception as e:
            print(e)
            return list()

    def ver_registros(self) -> list:
        try:
            sql = "SELECT * FROM registro_tiempo"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql)
            except Exception as e:
                print(e)
            registros = cursor.fetchall()
            conx.close()
            return registros
        except Exception as e:
            print(e)
            return list()

class AdministradorDAO:

    def asignar_admin(self, id_empleado) -> bool:
        try:
            sql = "INSERT INTO administradores (id_empleado) VALUES (%s)"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql, (id_empleado,))
            except Exception as e:
                print(e)
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False

    def eliminar_admin(self, id_empleado) -> bool:
        try:
            sql = "DELETE FROM administradores WHERE id_empleado = %s"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql, (id_empleado,))
            except Exception as e:
                print(e)
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False
        
    def listar_admins(self) -> list:
        try:
            sql = "SELECT * FROM administradores"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql)
            except Exception as e:
                print(e)
            admins = cursor.fetchall()
            conx.close()
            return admins
        except Exception as e:
            print(e)
            return list()
        
    def generar_informe(self, id_empleado:int) -> dict:
        # Devuelve un dict con el empleado (incluye su departamento), sus proyectos y sus registros de tiempo
        conx = None
        try:

            registro_informe = {}

            conx = Conectar()
            cursor = conx.cursor()

            sql_empleado = """SELECT e.id_empleado, e.nombre, e.correo, e.id_departamento, d.nombre_departamento, d.gerente
                        FROM empleados e
                        LEFT JOIN departamentos d ON d.id_departamento = e.id_departamento
                        WHERE e.id_empleado = %s"""
            try:
                cursor.execute(sql_empleado, (id_empleado,))
            except Exception as e:
                print(e)

            empleado = cursor.fetchone()

            if empleado is None:
                print(f"No se encontró el empleado con ID {id_empleado}")
                return {}

            sql_proyectos = """SELECT p.id_proyecto, p.nombre_proyecto, p.descripcion_proyecto, p.fecha_inicio
                            FROM proyectos p
                            JOIN proyecto_asignado pa ON pa.id_proyecto = p.id_proyecto
                            WHERE pa.id_empleado = %s"""
            try:
                cursor.execute(sql_proyectos, (id_empleado,))
            except Exception as e:
                print(e)

            proyectos = cursor.fetchall()
            if proyectos is None:
                print(f"No se encontraron proyectos asignados al empleado con ID {id_empleado}")
                return {}

            sql_registros = """ SELECT id_proyecto, fecha, horas_trabajadas
                                FROM registro_tiempo
                                WHERE id_empleado = %s
                                ORDER BY fecha"""
                
            try:
                cursor.execute(sql_registros, (id_empleado,))
            except Exception as e:
                print(e)

            registros = cursor.fetchall()
            conx.close()

            if registros is None:
                print(f"No se encontraron registros para el empleado con ID {id_empleado}")
                return {}

            registro_informe = {
                'empleado' : empleado,
                'proyectos' : proyectos,
                'registros' : registros
            }

            return registro_informe
        except Exception as e:
            print(e)
            return {}


    def generar_informe_pdf(self, registro_informe:dict, carpeta=None):
        try:
            if carpeta is None:
                carpeta = Path.cwd() / "informes"
            else:
                carpeta = Path(carpeta)

            carpeta.mkdir(parents=True, exist_ok=True)

            empleado = registro_informe['empleado']
            proyectos = registro_informe['proyectos']
            registros = registro_informe['registros']

            nombre_archivo = f"Informe_Empleado_{empleado[0]}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
            ruta_archivo = carpeta / nombre_archivo

            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Times", size=12)

            pdf.cell(200, 10, text=f"Informe del Empleado: {empleado[1]}", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='C')
            pdf.cell(200, 10, text=f"Correo: {empleado[2]}", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='C')
            pdf.cell(200, 10, text=f"Departamento: {empleado[4]} (Gerente: {empleado[5]})", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='C')
            pdf.ln(10)

            pdf.cell(200, 10, text="Proyectos y Registros de Tiempo:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

            registros_por_proyecto = {}
            for registro in registros:
                registros_por_proyecto.setdefault(registro[0], []).append(registro)

            with pdf.table(col_widths=(80, 60, 40), text_align=("CENTER", "LEFT", "RIGHT")) as tabla:
                tabla.row(["Proyecto", "Fecha", "Horas Trabajadas"])
                for proyecto in proyectos:
                    regs = registros_por_proyecto.get(proyecto[0], [])
                    fila = tabla.row()
                    fila.cell(str(proyecto[1]), rowspan=max(len(regs), 1))
                    if not regs:
                        fila.cell("Sin registros")
                        fila.cell("")
                        continue
                    for i, registro in enumerate(regs):
                        if i > 0:
                            fila = tabla.row()
                        fila.cell(str(registro[1]))
                        fila.cell(str(registro[2]))

            pdf.output(ruta_archivo)
            return ruta_archivo
        except Exception as e:
            print(e)
            return None
    
class DepartamentoDAO:

    def agregar_departamento(self, departamento) -> bool:
        try:
            sql = "INSERT INTO departamentos (id_departamento, nombre_departamento, gerente) VALUES (%s, %s, %s)"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql, (departamento.Id_Departamento, departamento.Nombre_Dept, departamento.Gerente_Asociado))
            except Exception as e:
                print(e)
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False
        
    def listar_departamentos(self) -> list:
        try:
            sql = "SELECT id_departamento, nombre_departamento, gerente FROM departamentos"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql)
            except Exception as e:
                print(e)
            departamentos = cursor.fetchall()
            lista_departamentos = list()
            for per in departamentos:
                try:
                    departamento = DepartamentoDTO(per[0], per[1], per[2])
                    lista_departamentos.append(departamento)
                except Exception as e:
                    print(e)
            conx.close()
            return lista_departamentos
        except Exception as e:
            print(e)
            return list()
    
    def actualizar_departamento(self, departamento) -> bool:
        try:
            sql = "UPDATE departamentos SET nombre_departamento = COALESCE(%s, nombre_departamento), gerente = COALESCE(%s, gerente) WHERE id_departamento = %s"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql, (departamento.Nombre_Dept, departamento.Gerente_Asociado, departamento.Id_Departamento))
            except Exception as e:
                print(e)
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False
    
    def eliminar_departamento(self, id_departamento) -> bool:
        try:
            sql = "DELETE FROM departamentos WHERE id_departamento = %s"
            conx = Conectar()
            cursor = conx.cursor()
            try:
                cursor.execute(sql, (id_departamento,))
            except Exception as e:
                print(e)
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False