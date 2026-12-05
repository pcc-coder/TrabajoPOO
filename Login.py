from ClasesDTO import UsuarioDAO
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

def Inicio_Sesion() -> bool:

    nom_user = input("Ingrese su nombre de usuario: ")
    pass_user = input("Ingrese la contraseña: ")

    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )

    public_key = private_key.public_key()
    
    nom_user_decrypt = public_key.encrypt(
        nom_user.encode(),
        UsuarioDAO._nombre_usuario,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    pass_user_decrypt = public_key.encrypt(
        pass_user.encode(),
        UsuarioDAO._contrasena_user,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    if nom_user == nom_user_decrypt and pass_user == pass_user_decrypt:
        print("Inicio de sesión exitoso")
        return True
    
    else:
        print("Los datos ingresados son incorrectos. Intente nuevamente.")
        return False