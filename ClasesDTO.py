class EmpleadoDTO:
    _id_empleado : int   
    _nombre : str
    _direccion : str
    _numero_telefono : str
    _correo_electronico : str
    _fecha_inicio : str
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
            if id_empleado < 0 :
                raise Exception('El id debe ser mayor a 0')
            else:
                self._id = id_empleado
                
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
                raise Exception('El nombre no es valido')
            else:
                self._nombre = nombre 

        @property 
        def Correo(self) -> str:
            return self._correo_electronico
                                        
        @Correo.setter 
        def Correo(self, correo_electronico: str) -> None:
            if len(correo_electronico) < 2 : 
                raise Exception('El correo no es valido')
            else:
                self._correo_electronico = correo_electronico

        @property 
        def Fecha_Inicio(self) -> str:
            return self._fecha_inicio
                                            
        @Fecha_Inicio.setter 
        def Fecha_Inicio(self, fecha_inicio: str) -> None:
                if len(fecha_inicio) < 0 : 
                    raise Exception('La fecha de inicio no es valida')
                else:
                    self._fecha_inicio = fecha_inicio     

        @property 
        def Salario(self) -> int:
            return self._salario
        
        @Salario.setter 
        def Salario(self, salario: int) -> None:
            if salario < 0 :
                raise Exception('El salario debe ser mayor a 0')
            else:
                self._salario = salario  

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

class Registro_TiempoDTO:
    _fecha : int   
    _horas_trabajadas : float
    _descripcion : str
    _id_empleado : int
    _id_proyecto : int

    def __init__(self, fecha : str, horas_trabajadas : float, descripcion : str, 
                  id_empleado : int, id_proyecto : int):
        self.Fecha = fecha
        self.Horas_trabajadas = horas_trabajadas
        self.Descripcion = descripcion
        self.Id_Empleado = id_empleado
        self.Id_Proyecto = id_proyecto

class DepartamentoDTO:  
    _id_departamento : int
    _nombre : str
    _gerente_asociado : int

    def __init__(self, id_departamento : int, nombre : str, genrente_asociado : EmpleadoDTO):

        self.Id_departamento = id_departamento
        self.Nombre = nombre
        self.Gerente_Asociado = genrente_asociado

class ProyectoAsignadoDTO:
    _id_proyecto : int
    _id_empleado : int

    def __init__(self, id_proyecto : int, id_empleado : int): 

        self.Id_proyecto = id_proyecto
        self.Id_empleado = id_empleado

class AdministradorDTO(UsuarioDTO):

    def __init__(self, id_empleado : int, nombre : str, direccion : str, 
                      numero_telefono : str,  correo_electronico : str, fecha_inicio : str, 
                      salario : int, id_departamento : int):          
        super().__init__(id_empleado, nombre, direccion, numero_telefono, correo_electronico, fecha_inicio, salario, id_departamento)

class ProyectoDTO:
    _id_proyecto : int
    _nombre : str
    _descripcion : str
    _fecha_inicio : str

    def __init__(self, id_proyecto : int, nombre : str, descripcion : str, fecha_inicio : str):
              
            self.Id_Proyecto = id_proyecto
            self.Nombre = nombre
            self.Descripcion = descripcion
            self.Fecha_Inicio = fecha_inicio
            