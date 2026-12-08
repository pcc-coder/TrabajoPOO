# Login.py

Función `inicio_sesion()`: pide usuario y contraseña, busca el usuario en la base de datos y compara la contraseña hasheada (SHA-256).

Devuelve un diccionario con `id_empleado`, `nombre_user` y `tipo_usuario` si los datos son correctos, o `{}` si no lo son.

```mermaid
flowchart TD
    A([inicio_sesion]) --> B[/"Pedir nombre de usuario y contraseña"/]
    B --> C["Hashear la contraseña con SHA-256"]
    C --> D[("SELECT id_empleado, nombre_user,<br/>contrasena_user, tipo_usuario<br/>FROM usuarios WHERE nombre_user = ?")]
    D --> E{"¿Error de conexión<br/>o de consulta?"}
    E -- Sí --> F["Mostrar el error"] --> R1(["return {}"])
    E -- No --> G{"¿Se encontró<br/>el usuario?"}
    G -- No --> H["'El usuario no existe.'"] --> R2(["return {}"])
    G -- Sí --> I{"¿Nombre y hash de la<br/>contraseña coinciden?"}
    I -- No --> J["'Los datos ingresados son incorrectos.'"] --> R3(["return {}"])
    I -- Sí --> K["'Inicio de sesión exitoso'"]
    K --> R4(["return {id_empleado, nombre_user, tipo_usuario}"])
```
