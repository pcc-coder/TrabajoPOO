from MenuLogin.GestionAdmin import gestion_admin
from MenuLogin.MenuUsuario import menu_usuario
from ClasesDAO import EmpleadoDAO, ProyectoDAO, UsuarioDAO, AdministradorDAO, DepartamentoDAO, ProyectoAsignadoDAO, RegistroTiempoDAO
from MenuLogin.Login import inicio_sesion


def login_sistema():
    usuario = inicio_sesion()
    if usuario is None or usuario == {}:
        print("No fue posible iniciar sesión. Por favor, intente nuevamente.")
        login_sistema()

    elif usuario["tipo_usuario"] == "Empleado":
        menu_usuario(usuario)
        return
    
    elif usuario["tipo_usuario"] == "Administrador":
        gestion_admin()
        return