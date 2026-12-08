from Conexion import Conectar
from ClasesDTO import EmpleadoDTO, ProyectoDTO, DepartamentoDTO
from datetime import datetime
from pathlib import Path
from fpdf import FPDF, XPos, YPos

class EmpleadoDAO:
    
    def insertar_empleado(self, empleado) -> bool:
        try:
            sql = "INSERT INTO empleados (nombre, direccion, numero_telefono, fecha_inicio, correo_electronico, salario, id_departamento) VALUES (%s, %s, %s, %s, %s, %s, %s)"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql, (empleado.Nombre, empleado.Direccion, empleado.Numero_Telefono, empleado.Fecha_Inicio, empleado.Correo_Electronico, empleado.Salario, empleado.Id_Departamento))
            conx.commit()
            empleado.Id_Empleado = cursor.lastrowid   # ID generado por AUTO_INCREMENT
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
            cursor.execute(sql, (id_empleado,))

            empleado = cursor.fetchone()
            if cursor.rowcount == 0:
                conx.close()
                return {}
            conx.close()

            if isinstance(empleado, dict):
                return empleado
            return {}
            
        except Exception as e:
            print(e)
            return {}
        
    def actualizar_empleado(self, empleado) -> bool:
        try:
            sql = "UPDATE empleados SET nombre = COALESCE(%s, nombre), direccion = COALESCE(%s, direccion), numero_telefono = COALESCE(%s, numero_telefono), fecha_inicio = COALESCE(%s, fecha_inicio), correo_electronico = COALESCE(%s, correo_electronico), salario = COALESCE(%s, salario), id_departamento = COALESCE(%s, id_departamento) WHERE id_empleado = %s"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql,(empleado.Nombre, empleado.Direccion, empleado.Numero_Telefono, empleado.Fecha_Inicio, empleado.Correo_Electronico, empleado.Salario, empleado.Id_Departamento, empleado.Id_Empleado))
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
            cursor.execute(sql, (id_empleado,))
            if cursor.rowcount == 0:
                conx.close()
                return False
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False

    def listar_empleados(self) -> list:
        try:
            sql = "SELECT id_empleado, nombre, direccion, numero_telefono, correo_electronico, fecha_inicio, salario, id_departamento FROM empleados"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql)

            empleados = cursor.fetchall()
            if cursor.rowcount == 0:
                conx.close()
                return list()
            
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
            sql = "INSERT INTO usuarios (id_empleado, nombre_user, contrasena_user, tipo_usuario) VALUES (%s, %s, %s, %s)"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql, (usuario.Id_Empleado, usuario.Nombre_user, usuario.Contrasena_user, usuario.Tipo_usuario))
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False

    def cambiar_contrasena(self, nombre_usuario, nueva_contrasena) -> bool:
        try:
            sql = "UPDATE usuarios SET contrasena_user = %s WHERE nombre_user = %s"
            conx = Conectar()
            cursor = conx.cursor()
            # Se revisa que el usuario exista antes, porque si la contraseña es la misma el UPDATE cambia 0 filas
            cursor.execute("SELECT 1 FROM usuarios WHERE nombre_user = %s", (nombre_usuario,))
            if cursor.rowcount == 0:
                conx.close()
                return False
            cursor.execute(sql, (nueva_contrasena, nombre_usuario))
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False

    def actualizar_tipo_usuario(self, nombre_usuario, tipo_usuario) -> bool:
        try:
            sql = "UPDATE usuarios SET tipo_usuario = %s WHERE nombre_user = %s"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute("SELECT 1 FROM usuarios WHERE nombre_user = %s", (nombre_usuario,))
            if cursor.rowcount == 0:
                conx.close()
                return False
            cursor.execute(sql, (tipo_usuario, nombre_usuario))
            conx.commit()
            conx.close()
            return True
        
        except Exception as e:
            print(e)
            return False

    def eliminar_usuario(self, nombre_usuario) -> bool:
        try:
            sql = "DELETE FROM usuarios WHERE nombre_user = %s"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql, (nombre_usuario,))
            if cursor.rowcount == 0:
                conx.close()
                return False
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False

    def listar_usuarios(self) -> list:
        try:
            sql = "SELECT nombre_user FROM usuarios"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql)
            lista_usuarios = list(cursor.fetchall())
            if cursor.rowcount == 0:
                conx.close()
                return list()
            
            conx.close()

            return lista_usuarios

        except Exception as e:
            print(e)
            return list()

    def tiene_usuario(self, id_empleado) -> bool:
        try:
            sql = "SELECT * FROM usuarios WHERE id_empleado = %s"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql, (id_empleado,))
            existe = cursor.fetchone() is not None
            conx.close()
            return existe
        except Exception as e:
            print(e)
            return False

class ProyectoDAO:
    
    def insertar_proyecto(self, proyecto) -> bool:
        try:
            sql = "INSERT INTO proyectos (nombre, descripcion, fecha_inicio) VALUES (%s, %s, %s)"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql, (proyecto.Nombre_Proyecto, proyecto.Descripcion, proyecto.Fecha_Inicio_Proyecto))
            conx.commit()
            proyecto.Id_Proyecto = cursor.lastrowid
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False

    def listar_proyectos(self) -> list:
        try:
            sql = "SELECT id_proyecto, nombre, descripcion, fecha_inicio FROM proyectos"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql)
            proyectos = cursor.fetchall()
            if cursor.rowcount == 0:
                conx.close()
                return list()
            
            lista_proyectos = list()

            for per in proyectos:
                try:
                    proyecto = ProyectoDTO(per[0], per[1], per[2], per[3])
                    lista_proyectos.append(proyecto)
                except Exception as e:
                    print(e)

            conx.close()

            return lista_proyectos
        
        except Exception as e:
            print(e)
            return list()

    def obtener_proyecto(self, id_proyecto) -> ProyectoDTO | None:
        try:
            sql = "SELECT id_proyecto, nombre, descripcion, fecha_inicio FROM proyectos WHERE id_proyecto = %s"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql, (id_proyecto,))
            proyecto = cursor.fetchone()
            if cursor.rowcount == 0:
                conx.close()
                return None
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
            sql = "UPDATE proyectos SET nombre = COALESCE(%s, nombre), descripcion = COALESCE(%s, descripcion), fecha_inicio = COALESCE(%s, fecha_inicio) WHERE id_proyecto = %s"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql, (proyecto.Nombre_Proyecto, proyecto.Descripcion, proyecto.Fecha_Inicio_Proyecto, proyecto.Id_Proyecto))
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
            cursor.execute(sql, (id_proyecto,))
            if cursor.rowcount == 0:
                conx.close()
                return False
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False

class ProyectoAsignadoDAO:
    
    def asignar_empleado_proyecto(self, id_empleado, id_proyecto) -> bool:
        try:
            sql = "INSERT INTO proyectos_asignados (id_empleado, id_proyecto) VALUES (%s, %s)"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql, (id_empleado, id_proyecto))
            conx.commit()
            conx.close()
            return True
        except Exception as e:
            print(e)
            return False
            
    def eliminar_empleado_proyecto(self, id_empleado, id_proyecto) -> bool:
        try:
            sql = "DELETE FROM proyectos_asignados WHERE id_empleado = %s AND id_proyecto = %s"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql, (id_empleado, id_proyecto))
            if cursor.rowcount == 0:
                conx.close()
                return False
            conx.commit()
            conx.close()
            return True
        except Exception as e:
            print(e)
            return False
        
    def listar_empleados_por_proyecto(self, id_proyecto) -> list:
        try:
            sql = "SELECT id_empleado FROM proyectos_asignados WHERE id_proyecto = %s"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql, (id_proyecto,))
            empleados = cursor.fetchall()
            if cursor.rowcount == 0:
                conx.close()
                return list()
            conx.close()
            return empleados
        except Exception as e:
            print(e)
            return list()

    def listar_proyectos_por_empleado(self, id_empleado) -> list:
        try:
            sql = "SELECT id_proyecto FROM proyectos_asignados WHERE id_empleado = %s"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql, (id_empleado,))
            proyectos = cursor.fetchall()
            if cursor.rowcount == 0:
                conx.close()
                return list()
            conx.close()
            return proyectos
        except Exception as e:
            print(e)
            return list()

class RegistroTiempoDAO:
    
    def registrar_tiempo(self, registro) -> bool:
        try:
            sql = "INSERT INTO registros_tiempo (id_empleado, id_proyecto, descripcion, fecha, horas_trabajadas) VALUES (%s, %s, %s, %s, %s)"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql, (registro.Id_Empleado, registro.Id_Proyecto, registro.Descripcion, registro.Fecha, registro.Horas_trabajadas))
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False
        
    def listar_registros_por_empleado(self, id_empleado) -> list:
        try:
            sql = "SELECT id_empleado, id_proyecto, fecha, horas_trabajadas, descripcion FROM registros_tiempo WHERE id_empleado = %s ORDER BY fecha"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql, (id_empleado,))
            registros = cursor.fetchall()
            if cursor.rowcount == 0:
                conx.close()
                return list()
            conx.close()
            return registros
        except Exception as e:
            print(e)
            return list()
        
    def listar_registros_por_proyecto(self, id_proyecto) -> list:
        try:
            sql = "SELECT id_empleado, id_proyecto, fecha, horas_trabajadas, descripcion FROM registros_tiempo WHERE id_proyecto = %s ORDER BY fecha"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql, (id_proyecto,))
            registros = cursor.fetchall()
            if cursor.rowcount == 0:
                conx.close()
                return list()
            conx.close()
            return registros
        except Exception as e:
            print(e)
            return list()
        
    def listar_registros_por_fecha(self, fecha) -> list:
        try:
            sql = "SELECT id_empleado, id_proyecto, fecha, horas_trabajadas, descripcion FROM registros_tiempo WHERE fecha = %s"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql, (fecha,))
            registros = cursor.fetchall()
            if cursor.rowcount == 0:
                conx.close()
                return list()
            conx.close()
            return registros
        except Exception as e:
            print(e)
            return list()

class AdministradorDAO:

    # Los administradores son los usuarios con tipo_usuario = 'Administrador' (no hay tabla aparte)

    def asignar_admin(self, id_empleado) -> bool:
        # Convierte en administrador al usuario del empleado. El empleado debe tener un usuario asignado.
        try:
            sql = "UPDATE usuarios SET tipo_usuario = 'Administrador' WHERE id_empleado = %s"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute("SELECT 1 FROM usuarios WHERE id_empleado = %s", (id_empleado,))
            if cursor.rowcount == 0:
                conx.close()
                return False
            cursor.execute(sql, (id_empleado,))
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False

    def eliminar_admin(self, id_empleado) -> bool:
        # Le quita el rol de administrador: su usuario vuelve a ser de tipo 'Empleado'
        try:
            sql = "UPDATE usuarios SET tipo_usuario = 'Empleado' WHERE id_empleado = %s AND tipo_usuario = 'Administrador'"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql, (id_empleado,))
            if cursor.rowcount == 0:
                conx.close()
                return False
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False

    def listar_admins(self) -> list:
        # Devuelve tuplas (id_empleado, nombre del empleado, nombre de usuario)
        try:
            sql = """SELECT u.id_empleado, e.nombre, u.nombre_user
                     FROM usuarios u
                     JOIN empleados e ON e.id_empleado = u.id_empleado
                     WHERE u.tipo_usuario = 'Administrador'"""
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql)
            admins = cursor.fetchall()
            if cursor.rowcount == 0:
                conx.close()
                return list()
            conx.close()
            return admins
        except Exception as e:
            print(e)
            return list()
        
    def generar_informe(self, id_empleado:int) -> dict:
        try:

            conx = Conectar()
            cursor = conx.cursor()

            sql_empleado = """SELECT e.id_empleado, e.nombre, e.correo_electronico, e.id_departamento, d.nombre, d.gerente_asociado
                        FROM empleados e
                        LEFT JOIN departamentos d ON d.id_departamento = e.id_departamento
                        WHERE e.id_empleado = %s"""
            
            cursor.execute(sql_empleado, (id_empleado,))            
            empleado = cursor.fetchone()
            if cursor.rowcount == 0:
                conx.close()
                return {}
            
            sql_proyectos = """SELECT p.id_proyecto, p.nombre, p.descripcion, p.fecha_inicio
                            FROM proyectos p
                            JOIN proyectos_asignados pa ON pa.id_proyecto = p.id_proyecto
                            WHERE pa.id_empleado = %s"""
            
            cursor.execute(sql_proyectos, (id_empleado,))
            proyectos = cursor.fetchall()
            if cursor.rowcount == 0:
                proyectos = []

            sql_registros = """ SELECT id_proyecto, fecha, horas_trabajadas
                                FROM registros_tiempo
                                WHERE id_empleado = %s
                                ORDER BY fecha"""
                
            cursor.execute(sql_registros, (id_empleado,)) 
            registros = cursor.fetchall()
            if cursor.rowcount == 0:
                registros = []
            conx.close()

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
            sql = "INSERT INTO departamentos (id_departamento, nombre, gerente_asociado) VALUES (%s, %s, %s)"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql, (departamento.Id_Departamento, departamento.Nombre_Dept, departamento.Gerente_Asociado))
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False

    def obtener_departamento(self, id_departamento) -> DepartamentoDTO | None:
        try:
            sql = "SELECT id_departamento, nombre, gerente_asociado FROM departamentos WHERE id_departamento = %s"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql, (id_departamento,))
            departamento = cursor.fetchone()
            if cursor.rowcount == 0:
                conx.close()
                return None
            conx.close()

            if departamento is not None:
                return DepartamentoDTO(departamento[0], departamento[1], departamento[2])
            else:
                return None
        
        except Exception as e:
            print(e)
            return None
        
    def listar_departamentos(self) -> list:
        try:
            sql = "SELECT id_departamento, nombre, gerente_asociado FROM departamentos"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql)
            departamentos = cursor.fetchall()
            if cursor.rowcount == 0:
                conx.close()
                return list()
            lista_departamentos = list()
            for per in departamentos:
                try:
                    departamento = DepartamentoDTO(per[0], per[1], per[2])
                    lista_departamentos.append(departamento)
                except Exception as e:
                    # Se omite solo el departamento inválido; los demás se siguen listando
                    print(f"Departamento {per[0]} omitido: {e}")
            conx.close()
            return lista_departamentos
        except Exception as e:
            print(e)
            return list()
    
    def actualizar_departamento(self, departamento) -> bool:
        try:
            sql = "UPDATE departamentos SET nombre = COALESCE(%s, nombre), gerente_asociado = COALESCE(%s, gerente_asociado) WHERE id_departamento = %s"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql, (departamento.Nombre_Dept, departamento.Gerente_Asociado, departamento.Id_Departamento))
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False

    def tiene_empleados(self, id_departamento) -> bool:
        try:
            sql = "SELECT * FROM empleados WHERE id_departamento = %s LIMIT 1"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql, (id_departamento,))
            existe = cursor.fetchone() is not None
            conx.close()
            return existe
        except Exception as e:
            print(e)
            return False

    def eliminar_departamento(self, id_departamento) -> bool:
        try:
            sql = "DELETE FROM departamentos WHERE id_departamento = %s"
            conx = Conectar()
            cursor = conx.cursor()
            cursor.execute(sql, (id_departamento,))
            if cursor.rowcount == 0:
                conx.close()
                return False
            conx.commit()
            conx.close()
            return True

        except Exception as e:
            print(e)
            return False