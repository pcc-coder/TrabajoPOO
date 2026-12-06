import datetime
from MenuLogin.GestionAdmin import gestion_admin
from ClasesDAO import EmpleadoDAO, ProyectoDAO, UsuarioDAO, AdministradorDAO, DepartamentoDAO, ProyectoAsignadoDAO, RegistroTiempoDAO
from MenuLogin.Login import inicio_sesion


def login_sistema():
    usuario = inicio_sesion()
    if usuario is None:
        print("No fue posible iniciar sesión. Por favor, intente nuevamente.")
        return

    elif usuario["tipo_usuario"] != "Administrador":
        menu_usuario()
        return
    
    elif usuario["tipo_usuario"] == "Administrador":
        gestion_admin()
        return