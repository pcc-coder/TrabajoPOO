from hashlib import sha256
from Conexion import Conectar
from ClasesDTO import UsuarioDTO
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

def inicio_sesion() -> dict | None:

    input_nom_user = input("Ingrese su nombre de usuario: ")
    input_pass_user = input("Ingrese la contraseña: ")

    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )

    public_key = private_key.public_key()

    def hasheador(frase: str) -> str:
        dato = frase.encode()
        dato_hash = sha256(string=dato, usedforsecurity=True).hexdigest()
        return dato_hash

    nom_user = input_nom_user
    pass_user = hasheador(input_pass_user)

    sql = "SELECT id_empleado, nombre_user, contrasena_user, tipo_usuario FROM usuarios WHERE nombre_user = %s"
    try:
        conx = Conectar()
        cursor = conx.cursor(dictionary=True)
        cursor.execute(sql, (nom_user,))
        resultado = cursor.fetchone()

        if not resultado or not isinstance(resultado, dict):
            print("El usuario no existe. Intente nuevamente.")
            conx.close()
            return {}

        cursor.close()
        conx.close()

    except Exception as e:
        print(e)
        return {}


    if nom_user == resultado["nombre_user"] and pass_user == resultado["contrasena_user"]:
        print("Inicio de sesión exitoso")
        return {
            "id_empleado": resultado["id_empleado"],
            "nombre_user": resultado["nombre_user"],
            "tipo_usuario": resultado["tipo_usuario"]
        }
    
    else:
        print("Los datos ingresados son incorrectos. Intente nuevamente.")
        return {}