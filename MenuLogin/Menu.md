# Menu.py

Función `login_sistema()`: punto de entrada del programa. Llama a `inicio_sesion()` y, según el tipo de usuario, abre el menú de administrador o el menú de empleado. Si el inicio de sesión falla, vuelve a pedirlo.

```mermaid
flowchart TD
    A([login_sistema]) --> B["usuario = inicio_sesion()<br/>(Login.py)"]
    B --> C{"¿usuario es None<br/>o está vacío?"}
    C -- Sí --> D["'No fue posible iniciar sesión.'"] --> A
    C -- No --> E{"tipo_usuario"}
    E -- Empleado --> F["menu_usuario(usuario)<br/>(MenuUsuario.py)"]
    E -- Administrador --> G["gestion_admin()<br/>(GestionAdmin.py)"]
    F --> Z([Fin])
    G --> Z
```

## Relación entre los archivos

```mermaid
flowchart LR
    Menu["Menu.py<br/>login_sistema()"] --> Login["Login.py<br/>inicio_sesion()"]
    Menu --> Admin["GestionAdmin.py<br/>gestion_admin()"]
    Menu --> Usuario["MenuUsuario.py<br/>menu_usuario(usuario)"]
    Usuario -. "usa leer_decimal(), hashear()" .-> Admin
    Login --> BD[("bd_echotech")]
    Admin --> DAO["ClasesDAO.py"]
    Usuario --> DAO
    Admin --> DTO["ClasesDTO.py"]
    Usuario --> DTO
    DAO --> BD
```
