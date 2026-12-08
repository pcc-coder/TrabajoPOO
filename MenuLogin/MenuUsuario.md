# MenuUsuario.py

Menú para usuarios de tipo **Empleado**. Recibe el diccionario `usuario` que devuelve `inicio_sesion()`, así que todas las opciones trabajan con el empleado que inició sesión (no se piden IDs de empleado ni nombre de usuario).

## Menú principal

```mermaid
flowchart TD
    A(["menu_usuario(usuario)"]) --> B[/"Elegir opción"/]
    B --> O1["1. Actualizar datos personales"]
    B --> O2["2. Ver proyectos asignados"]
    B --> O3["3. Registrar tiempo trabajado"]
    B --> O4["4. Ver departamento asignado"]
    B --> O5["5. Cambiar contraseña"]
    B --> O6["6. Salir"] --> FIN(["'Saliendo del sistema...'"])
    B --> OX["Otra opción"] --> OXM["'Opción no válida.'"] --> A
    O1 & O2 & O3 & O4 & O5 --> OA["otra_accion_usuario(seccion, usuario)"]
```

## otra_accion_usuario

```mermaid
flowchart TD
    A(["otra_accion_usuario(seccion, usuario)"]) --> B[/"¿Quiere realizar otra acción? (s/n)"/]
    B --> C{"Respuesta"}
    C -- s --> D["menu_usuario(usuario)"]
    C -- n --> E(["'Saliendo de la gestión de ...'"])
    C -- otra --> F["'Respuesta no válida.'"] --> A
```

## 1. Actualizar datos personales

Solo se pueden cambiar nombre, dirección, teléfono y correo. Fecha de inicio, salario y departamento se mantienen (los cambia el administrador).

```mermaid
flowchart TD
    A(["Opción 1"]) --> B[("obtener_empleados(usuario['id_empleado'])")]
    B --> C{"¿Existe?"}
    C -- No --> N["'Empleado no encontrado.'"] --> OA
    C -- Sí --> D[/"Pedir nombre, dirección,<br/>teléfono y correo<br/>(Enter = mantener)"/]
    D --> E["Campos vacíos toman el valor actual"]
    E --> F{"¿EmpleadoDTO válido?"}
    F -- No --> G["Mostrar error de validación"] --> OA
    F -- Sí --> H[("actualizar_empleado")]
    H --> I{"¿OK?"}
    I -- Sí --> J["'Empleado actualizado exitosamente.'"] --> OA
    I -- No --> K["'Error al actualizar el empleado.'"] --> M(["menu_usuario(usuario)"])
    OA(["otra_accion_usuario"])
```

## 2. Ver proyectos asignados

```mermaid
flowchart TD
    A(["Opción 2"]) --> B[("listar_proyectos_por_empleado(id_empleado)")]
    B --> C{"¿Tiene proyectos?"}
    C -- No --> D["'El empleado no tiene proyectos asignados.'"]
    C -- Sí --> E["Por cada proyecto:<br/>obtener_proyecto y mostrar ID y nombre"]
    D --> OA(["otra_accion_usuario"])
    E --> OA
```

## 3. Registrar tiempo trabajado

```mermaid
flowchart TD
    A(["Opción 3"]) --> B[/"Pedir fecha (Enter = hoy)"/]
    B --> C[/"Pedir ID del proyecto"/]
    C --> D{"¿Es un número entero?"}
    D -- No --> E["'El ID del proyecto debe ser un número entero.'"] --> OA
    D -- Sí --> F[("obtener_proyecto(id_proyecto)")]
    F --> G{"¿Existe?"}
    G -- No --> H["'El proyecto no existe.'"] --> OA
    G -- Sí --> I[/"Pedir horas y descripción"/]
    I --> J{"¿RegistroTiempoDTO válido?<br/>(fecha, horas > 0, descripción)"}
    J -- No --> K["Mostrar error de validación"] --> OA
    J -- Sí --> L[("registrar_tiempo")]
    L --> M{"¿OK?"}
    M -- Sí --> N["'Tiempo registrado exitosamente.'"] --> OA
    M -- No --> P["'Ocurrió un error al registrar el tiempo.'"] --> OA
    OA(["otra_accion_usuario"])
```

## 4. Ver departamento asignado

```mermaid
flowchart TD
    A(["Opción 4"]) --> B[("obtener_empleados(usuario['id_empleado'])")]
    B --> C[("obtener_departamento(empleado['id_departamento'])")]
    C --> D{"¿Existe?"}
    D -- Sí --> E["'Departamento encontrado: nombre'"]
    D -- No --> F["'Departamento no encontrado.'"]
    E --> OA(["otra_accion_usuario"])
    F --> OA
```

## 5. Cambiar contraseña

```mermaid
flowchart TD
    A(["Opción 5"]) --> B[/"Pedir nueva contraseña"/]
    B --> C{"¿Tiene al menos<br/>8 caracteres?"}
    C -- No --> D["'La contraseña debe tener al menos 8 caracteres.'"] --> OA
    C -- Sí --> E[("cambiar_contrasena(usuario['nombre_user'],<br/>hashear(contraseña))")]
    E --> F{"¿OK?"}
    F -- Sí --> G["'Contraseña actualizada exitosamente.'"] --> OA
    F -- No --> H["'Ocurrió un error al cambiar la contraseña.'"] --> OA
    OA(["otra_accion_usuario"])
```
