from hashlib import sha256
from Conexion import Conectar
from ClasesDTO import UsuarioDTO
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

def inicio_sesion() -> dict:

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

    nom_user = hasheador(input_nom_user)
    pass_user = hasheador(input_pass_user)

    sql = "SELECT nombre_usuario, contrasena_user, tipo_usuario FROM Usuario WHERE nombre_usuario = %s"
    try:
        conx = Conectar()
        cursor = conx.cursor(dictionary=True)
        try:
            cursor.execute(sql, (nom_user,))
        except Exception as e:
            print(e)
            return {}

        resultado = cursor.fetchone()
        if not resultado or not isinstance(resultado, dict):
            print("El usuario no existe. Intente nuevamente.")
            return {}

        cursor.close()
        conx.close()

    except Exception as e:
        print(e)
        return {}


    if nom_user == resultado["nombre_usuario"] and pass_user == resultado["contrasena_usuario"]:
        print("Inicio de sesión exitoso")
        return resultado
    
    else:
        print("Los datos ingresados son incorrectos. Intente nuevamente.")
        return {}