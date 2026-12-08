from datetime import datetime, date
import re
from Conexion import Conectar


def _convertir_fecha(valor) -> date:
    # Acepta un string 'YYYY-MM-DD' (desde el menú) o un date (desde la base de datos)
    if isinstance(valor, datetime):
        return valor.date()
    if isinstance(valor, date):
        return valor
    try:
        return datetime.strptime(valor, "%Y-%m-%d").date()
    except (ValueError, TypeError):
        raise ValueError("La fecha debe tener el formato YYYY-MM-DD")


def _validar_id(valor: int, mensaje: str) -> int:
    if not isinstance(valor, int) or valor <= 0:
        raise ValueError(mensaje)
    return valor


class EmpleadoDTO:
    _id_empleado : int | None
    _nombre : str
    _direccion : str
    _numero_telefono : str
    _correo_electronico : str
    _fecha_inicio : date
    _salario : int
    _id_departamento : int

    def __init__(self, id_empleado : int | None, nombre : str, direccion : str,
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
    def Id_Empleado(self) -> int | None:
        return self._id_empleado

    @Id_Empleado.setter
    def Id_Empleado(self, id_empleado: int | None) -> None:
        if id_empleado is None:
            self._id_empleado = None
        else:
            self._id_empleado = _validar_id(id_empleado, 'El id debe ser mayor a 0')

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
    def Fecha_Inicio(self, fecha_inicio) -> None:
        self._fecha_inicio = _convertir_fecha(fecha_inicio)

    @property
    def Salario(self) -> int:
        return self._salario

    @Salario.setter
    def Salario(self, salario: int) -> None:
        if salario < 0 :
            raise Exception('El salario no puede ser negativo')
        else:
            self._salario = salario

    @property
    def Id_Departamento(self) -> int:
        return self._id_departamento

    @Id_Departamento.setter
    def Id_Departamento(self, id_departamento: int) -> None:
        self._id_departamento = _validar_id(id_departamento, 'El id departamento debe ser mayor a 0')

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
    def Nombre_user(self) -> str:
        return self._nombre_user

    @Nombre_user.setter
    def Nombre_user(self, nombre_user: str) -> None:
        if len(nombre_user) < 5 :
            raise Exception('El nombre de usuario debe tener al menos 5 caracteres')
        else:
            self._nombre_user = nombre_user

    @property
    def Contrasena_user(self) -> str:
        return self._contrasena_user

    @Contrasena_user.setter
    def Contrasena_user(self, contrasena_user: str) -> None:
        if len(contrasena_user) != 64:
            raise Exception ("Ocurrió un error al generar la contraseña. Por favor, intente nuevamente.")
        else:
            self._contrasena_user = contrasena_user

    @property
    def Tipo_usuario(self) -> str:
        return self._tipo_usuario

    @Tipo_usuario.setter
    def Tipo_usuario(self, tipo_usuario: str) -> None:
        if tipo_usuario.upper() not in ["ADMINISTRADOR", "EMPLEADO"]:
            raise Exception('El tipo de usuario no es valido')
        else:
            self._tipo_usuario = tipo_usuario.capitalize()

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
    def Fecha(self, fecha) -> None:
        self._fecha = _convertir_fecha(fecha)

    @property
    def Horas_trabajadas(self) -> float:
        return self._horas_trabajadas

    @Horas_trabajadas.setter
    def Horas_trabajadas(self, horas_trabajadas : float) -> None:
        if horas_trabajadas <= 0 :
            raise Exception('Las horas trabajadas deben ser mayor a 0')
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
    def Id_Empleado(self) -> int:
        return self._id_empleado

    @Id_Empleado.setter
    def Id_Empleado(self, id_empleado: int) -> None:
        self._id_empleado = _validar_id(id_empleado, 'El id empleado debe ser mayor a 0')

    @property
    def Id_Proyecto(self) -> int:
        return self._id_proyecto

    @Id_Proyecto.setter
    def Id_Proyecto(self, id_proyecto: int) -> None:
        self._id_proyecto = _validar_id(id_proyecto, 'El id proyecto debe ser mayor a 0')

class DepartamentoDTO:
    _id_departamento : int
    _nombre_dept : str
    _gerente_asociado : int | None

    def __init__(self, id_departamento : int, nombre_dept : str, gerente_asociado : int | None):

        self.Id_Departamento = id_departamento
        self.Nombre_Dept = nombre_dept
        self.Gerente_Asociado = gerente_asociado

    @property
    def Id_Departamento(self) -> int:
        return self._id_departamento

    @Id_Departamento.setter
    def Id_Departamento(self, id_departamento: int) -> None:
        self._id_departamento = _validar_id(id_departamento, 'El id departamento debe ser mayor a 0')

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
    def Gerente_Asociado(self) -> int | None:
        return self._gerente_asociado

    @Gerente_Asociado.setter
    def Gerente_Asociado(self, gerente_asociado: int | None) -> None:
        # None = departamento sin gerente (permitido por la base de datos)
        if gerente_asociado is None:
            self._gerente_asociado = None
        else:
            self._gerente_asociado = _validar_id(gerente_asociado, 'El gerente asociado no es valido')

class ProyectoAsignadoDTO:
    _id_proyecto : int
    _id_empleado : int

    def __init__(self, id_proyecto_pa : int, id_empleado_pa : int):

        self.Id_Proyecto = id_proyecto_pa
        self.Id_Empleado = id_empleado_pa

    @staticmethod
    def _existe(sql: str, valor: int) -> bool:
        conx = Conectar()
        cursor = conx.cursor()
        try:
            cursor.execute(sql, (valor,))
            return cursor.fetchone() is not None
        finally:
            cursor.close()
            conx.close()

    @property
    def Id_Proyecto(self) -> int:
        return self._id_proyecto

    @Id_Proyecto.setter
    def Id_Proyecto(self, valor: int) -> None:
        if not isinstance(valor, int):
            raise TypeError("El id_proyecto debe ser un entero")

        if not self._existe("SELECT id_proyecto FROM proyectos WHERE id_proyecto = %s", valor):
            raise ValueError("El proyecto no existe")

        self._id_proyecto = valor

    @property
    def Id_Empleado(self) -> int:
        return self._id_empleado

    @Id_Empleado.setter
    def Id_Empleado(self, valor: int) -> None:
        if not isinstance(valor, int):
            raise TypeError("El id_empleado debe ser un entero")

        if not self._existe("SELECT id_empleado FROM empleados WHERE id_empleado = %s", valor):
            raise ValueError("El empleado no existe")

        self._id_empleado = valor

class AdministradorDTO(EmpleadoDTO):

    def __init__(self, id_empleado : int, nombre : str, direccion : str,
                        numero_telefono : str,  correo_electronico : str, fecha_inicio : str,
                        salario : int, id_departamento : int):
        super().__init__(id_empleado, nombre, direccion, numero_telefono, correo_electronico, fecha_inicio, salario, id_departamento)

class ProyectoDTO:
    _id_proyecto : int | None
    _nombre_proyecto : str
    _descripcion : str
    _fecha_inicio_proyecto : date

    def __init__(self, id_proyecto : int | None, nombre_proyecto : str, descripcion : str, fecha_inicio_pr : str | date):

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
    def Fecha_Inicio_Proyecto(self) -> date:
        return self._fecha_inicio_proyecto

    @Fecha_Inicio_Proyecto.setter
    def Fecha_Inicio_Proyecto(self, valor: str | date) -> None:
        self._fecha_inicio_proyecto = _convertir_fecha(valor)
