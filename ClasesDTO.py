from datetime import datetime, date
import re
from Conexion import Conectar

class EmpleadoDTO:
    _id_empleado : int   
    _nombre : str
    _direccion : str
    _numero_telefono : str
    _correo_electronico : str
    _fecha_inicio : date
    _salario : int
    _id_departamento : int

    def __init__(self, id_empleado : int, nombre : str, direccion : str, 
                    numero_telefono : str,  correo_electronico : str, fecha_inicio : str, salario : int, id_departamento : int):
        self.Id_Empleado = id_empleado
        self.Nombre = nombre
        self.Direccion = direccion
        self.Numero_Telefono = numero_telefono
        self.Correo_Electronico = correo_electronico
        self.Fecha_Inicio = fecha_inicio
        self.Salario = salario
        self.Id_Departamento = id_departamento

    @property 
    def Id_Empleado(self) -> int:
        return self._id_empleado
    
    @Id_Empleado.setter 
    def Id_Empleado(self, id_empleado: int) -> None:
        if id_empleado <= 0 :
            raise Exception('El id debe ser mayor a 0')
        else:
            self._id_empleado = id_empleado
            
    @property 
    def Nombre(self) -> str:
        return self._nombre
                
    @Nombre.setter 
    def Nombre(self, nombre: str) -> None:
        if len(nombre) < 2 : 
            raise Exception('El nombre no es valido')
        else:
            self._nombre = nombre            

    @property 
    def Direccion(self) -> str:
        return self._direccion
                        
    @Direccion.setter 
    def Direccion(self, direccion: str) -> None:
        if len(direccion) < 2 : 
            raise Exception('La dirección no es valida')
        else:
            self._direccion = direccion

    @property 
    def Correo_Electronico(self) -> str:
        return self._correo_electronico
                                    
    @Correo_Electronico.setter 
    def Correo_Electronico(self, correo_electronico: str) -> None:
        if not isinstance(correo_electronico, str):
            raise TypeError("El correo electrónico debe ser una cadena de texto")

        patron = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

        if not re.match(patron, correo_electronico):
            raise ValueError("Correo electrónico inválido")

        self._correo_electronico = correo_electronico

    @property 
    def Fecha_Inicio(self) -> date:
        return self._fecha_inicio
                                        
    @Fecha_Inicio.setter
    def Fecha_Inicio(self, fecha_inicio: str):
        try:
            self._fecha_inicio = datetime.strptime(fecha_inicio, "%Y-%m-%d").date()
        except ValueError:
            raise ValueError("La fecha debe tener el formato YYYY-MM-DD")
    
    @property 
    def Salario(self) -> int:
        return self._salario
    
    @Salario.setter 
    def Salario(self, salario: int) -> None:
        if salario < 0 :
            raise Exception('El salario debe ser mayor a 0')
        else:
            self._salario = salario  

    @property 
    def Id_Departamento(self) -> int:
        return self._id_departamento

    @Id_Departamento.setter 
    def Id_Departamento(self, id_departamento: int) -> None:
        if id_departamento <= 0 :
            raise Exception('El id departamento debe ser mayor a 0')
        else:
            self._id_departamento = id_departamento

    @property
    def Numero_Telefono(self) -> str:
        return self._numero_telefono

    @Numero_Telefono.setter
    def Numero_Telefono(self, numero_telefono: str) -> None:
        if not isinstance(numero_telefono, str):
            raise TypeError("Ingrese el número en formato +56 9 1234 5678 o +56912345678")

        patron = r'^\+56\s?9\s?\d{4}\s?\d{4}$|^\+569\d{8}$'

        if not re.match(patron, numero_telefono):
            raise ValueError("Número de teléfono inválido")

        self._numero_telefono = numero_telefono

class UsuarioDTO(EmpleadoDTO):
    _nombre_user : str
    _contrasena_user : str
    _tipo_usuario : str

    def __init__(self, id_empleado : int, nombre : str, direccion : str, 
                    numero_telefono : str,  correo_electronico : str, fecha_inicio : str, salario : int, id_departamento : int, 
                    nombre_user : str, contrasena_user: str, tipo_usuario : str ):
        super().__init__(id_empleado, nombre, direccion, numero_telefono, correo_electronico, fecha_inicio, salario, id_departamento)
        self.Nombre_user = nombre_user
        self.Contrasena_user = contrasena_user
        self.Tipo_usuario = tipo_usuario

    @property 
    def Nombre(self) -> str:
        return self._nombre
                    
    @Nombre.setter 
    def Nombre(self, nombre: str) -> None:
        if len(nombre) < 2 : 
            raise Exception('El nombre no es valido')
        else:
            self._nombre = nombre    

    @property 
    def Tipo_usuario(self) -> str:
            return self._tipo_usuario

    @Tipo_usuario.setter 
    def Tipo_usuario(self, tipo_usuario: str) -> None:
                if tipo_usuario.upper() not in ["ADMINISTRADOR", "EMPLEADO"]: 
                    raise Exception('El tipo de usuario no es valido')
                else:
                    self._tipo_usuario = tipo_usuario

class Registro_tiempoDTO:
    _fecha : date
    _horas_trabajadas : float
    _descripcion : str
    _id_empleado : int
    _id_proyecto : int

    def __init__(self, fecha : str, horas_trabajadas : float, descripcion : str, 
                    id_empleado_rt : int, id_proyecto_rt : int):
        self.Fecha = fecha
        self.Horas_trabajadas = horas_trabajadas
        self.Descripcion = descripcion
        self.Id_Empleado = id_empleado_rt
        self.Id_Proyecto = id_proyecto_rt

    @property 
    def Fecha(self) -> date:
        return self._fecha
                                            
    @Fecha.setter
    def Fecha(self, fecha: str):
        try:
            self._fecha = datetime.strptime(fecha, "%Y-%m-%d").date()
        except ValueError:
            raise ValueError("La fecha debe tener el formato YYYY-MM-DD")

    @property 
    def Horas_trabajadas(self) -> float:
        return self._horas_trabajadas
            
    @Horas_trabajadas.setter 
    def Horas_trabajadas(self, horas_trabajadas : float) -> None:
        if horas_trabajadas <= 0 :
            raise Exception('Las horas trabajadas deben ser mayor o igual a 0')
        else:
            self._horas_trabajadas = horas_trabajadas

    @property 
    def Descripcion(self) -> str:
        return self._descripcion
                                        
    @Descripcion.setter 
    def Descripcion(self, descripcion: str) -> None:
        if len(descripcion) < 2 : 
            raise Exception('La descripcion no es valida')
        else:
            self._descripcion = descripcion

    @property 
    def RT_Id_Empleado(self) -> int:
        return self._id_empleado
            
    @RT_Id_Empleado.setter 
    def RT_Id_Empleado(self, id_empleado: int) -> None:
        if id_empleado < 0 :
            raise Exception('El id debe ser mayor a 0')
        else:
            self._id_empleado = id_empleado

    @property 
    def Id_Proyecto(self) -> int:
        return self._id_proyecto
            
    @Id_Proyecto.setter 
    def Id_Proyecto(self, id_proyecto: int) -> None:
        if id_proyecto < 0 :
            raise Exception('El id debe ser mayor a 0')
        else:
            self._id_proyecto = id_proyecto
    
class DepartamentoDTO:  
    _id_departamento : int
    _nombre_dept : str
    _gerente_asociado : int

    def __init__(self, id_departamento : int, nombre_dept : str, gerente_asociado : int):

        self.Id_departamento = id_departamento
        self.Nombre_Dept = nombre_dept
        self.Gerente_Asociado = gerente_asociado

    @property 
    def Id_Departamento(self) -> int:
        return self._id_departamento
        
    @Id_Departamento.setter 
    def Id_Departamento(self, id_departamento: int) -> None:
        if id_departamento < 0 :
            raise Exception('El id departamento debe ser mayor a 0')
        else:
            self._id_departamento = id_departamento

    @property 
    def Nombre_Dept(self) -> str:
        return self._nombre_dept
                    
    @Nombre_Dept.setter 
    def Nombre_Dept(self, nombre: str) -> None:
        if len(nombre) < 2 : 
            raise Exception('El nombre no es valido')
        else:
            self._nombre_dept = nombre    
    
    @property 
    def Gerente_Asociado(self) -> int:
        return self._gerente_asociado
                    
    @Gerente_Asociado.setter 
    def Gerente_Asociado(self, gerente_asociado: int) -> None:
        if gerente_asociado < 0 : 
            raise Exception('El gerente asociado no es valido')
        else:
            self._gerente_asociado = gerente_asociado    

class ProyectoAsignadoDTO:
    _id_proyecto : int
    _id_empleado : int

    def __init__(self, id_proyecto_pa : int, id_empleado_pa : int): 

        self.Id_proyecto = id_proyecto_pa
        self.Id_empleado = id_empleado_pa

    @property
    def id_proyecto(self):
        return self._id_proyecto

    @id_proyecto.setter
    def id_proyecto(self, valor):

        if not isinstance(valor, int):
            raise TypeError("El id_proyecto debe ser un entero")

        sql = "SELECT id_proyecto FROM Proyecto WHERE id_proyecto = %s"

        conx = Conectar()
        cursor = conx.cursor()
        try:
            cursor.execute(sql, (valor,))
            resultado = cursor.fetchone()
        except Exception as e:
            print(e)

        cursor.close()
        conx.close()

        if not resultado:
            raise ValueError("El proyecto no existe")

        self._id_proyecto = valor

    @property
    def id_empleado(self):
        return self._id_empleado

    @id_empleado.setter
    def id_empleado(self, valor):

        if not isinstance(valor, int):
            raise TypeError("El id_empleado debe ser un entero")

        sql = "SELECT id_empleado FROM Empleado WHERE id_empleado = %s"

        conx = Conectar()
        cursor = conx.cursor()
        try:
            cursor.execute(sql, (valor,))
            resultado = cursor.fetchone()
        except Exception as e:
            print(e)

        cursor.close()
        conx.close()

        if not resultado:
            raise ValueError("El empleado no existe")

        self._id_empleado = valor

class AdministradorDTO(EmpleadoDTO):

    def __init__(self, id_empleado : int, nombre : str, direccion : str, 
                        numero_telefono : str,  correo_electronico : str, fecha_inicio : str, 
                        salario : int, id_departamento : int):          
        super().__init__(id_empleado, nombre, direccion, numero_telefono, correo_electronico, fecha_inicio, salario, id_departamento)

class ProyectoDTO:
    _id_proyecto : int
    _nombre_proyecto : str
    _descripcion : str
    _fecha_inicio_pr : str

    def __init__(self, id_proyecto : int, nombre_proyecto : str, descripcion : str, fecha_inicio_pr : str):
            
        self.Id_Proyecto = id_proyecto
        self.Nombre_Proyecto = nombre_proyecto
        self.Descripcion = descripcion
        self.Fecha_Inicio_Proyecto = fecha_inicio_pr

        @property 
        def Nombre_Proyecto(self) -> str:
            return self._nombre_proyecto
                    
        @Nombre_Proyecto.setter 
        def Nombre_Proyecto(self, nombre_proyecto: str) -> None:
            if len(nombre_proyecto) < 2 : 
                raise Exception('El nombre no es valido')
            else:
                self._nombre_proyecto = nombre_proyecto
    
        @property 
        def Descripcion(self) -> str:
            return self._descripcion
                                            
        @Descripcion.setter 
        def Descripcion(self, descripcion: str) -> None:
            if len(descripcion) < 2 : 
                raise Exception('La descripcion no es valida')
            else:
                self._descripcion = descripcion

        @property 
        def Fecha_Inicio_Proyecto(self) -> str:
            return self._fecha_inicio_proyecto
                                            
        @Fecha_Inicio_Proyecto.setter
        def fecha_inicio(self, valor):
            try:
                self._fecha_inicio_proyecto = datetime.strptime(valor, "%Y-%m-%d").date()
            except ValueError:
                raise ValueError(
                    "La fecha debe tener el formato YYYY-MM-DD")
            