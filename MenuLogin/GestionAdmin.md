# GestionAdmin.py

Menú para usuarios de tipo **Administrador** (`gestion_admin()`), más las funciones de apoyo que también usa `MenuUsuario.py`.

## Funciones de apoyo

```mermaid
flowchart TD
    subgraph LE["leer_entero(mensaje, permitir_vacio)"]
        LE1[/"Leer texto"/] --> LE2{"¿Vacío y<br/>permitir_vacio?"}
        LE2 -- Sí --> LE3(["return None"])
        LE2 -- No --> LE4{"¿Es entero?"}
        LE4 -- Sí --> LE5(["return int"])
        LE4 -- No --> LE6["'Debe ingresar un número entero.'"] --> LE1
    end
    subgraph LD["leer_decimal(mensaje)"]
        LD1[/"Leer texto<br/>(acepta coma o punto)"/] --> LD2{"¿Es número?"}
        LD2 -- Sí --> LD3(["return float"])
        LD2 -- No --> LD4["'Debe ingresar un número (ej: 4.5).'"] --> LD1
    end
    subgraph HA["hashear(texto)"]
        HA1["SHA-256 → hexadecimal<br/>(64 caracteres)"]
    end
    subgraph OA["otra_accion(seccion)"]
        OA1[/"¿Quiere realizar otra acción? (s/n)"/] --> OA2{"¿'s'?"}
        OA2 -- Sí --> OA3(["gestion_admin()"])
        OA2 -- No --> OA4(["'Saliendo de la gestión de ...'"])
    end
```

## Menú principal

```mermaid
flowchart TD
    A(["gestion_admin()"]) --> B[/"Elegir opción"/]
    B --> S1["1. Gestionar Empleados"]
    B --> S2["2. Gestionar Proyectos"]
    B --> S3["3. Gestionar Usuarios"]
    B --> S4["4. Gestionar Administradores"]
    B --> S5["5. Gestionar Departamentos"]
    B --> S6["6. Gestionar Registros de Tiempo"]
    B --> S7["7. Generar Informe por empleado"]
    B --> S8["8. Salir"] --> FIN(["'Saliendo del sistema.'"])
    B --> SX["Otra opción"] --> SXM["'Opción inválida.'"] --> A
```

En todos los submenús:

- Cada acción termina en `otra_accion(seccion)`.
- Un ID que no es número entero muestra *"El ID debe ser un número entero."* y va a `otra_accion`.
- "Volver al menú principal" y una opción inválida llaman a `gestion_admin()`.

## 1. Gestionar Empleados

```mermaid
flowchart TD
    A(["Empleados"]) --> B{"Opción"}
    B -- "1 Ver lista" --> L[("listar_empleados")] --> L2["Mostrar cada empleado<br/>o 'No hay empleados registrados.'"] --> OA

    B -- "2 Agregar" --> AG[/"Pedir nombre, dirección, teléfono,<br/>correo, salario y departamento<br/>(fecha de inicio = hoy)"/]
    AG --> AG2{"¿EmpleadoDTO válido?"}
    AG2 -- No --> ERR["Mostrar error"] --> OA
    AG2 -- Sí --> AG3[("insertar_empleado<br/>(ID por AUTO_INCREMENT)")]
    AG3 --> AG4["'Empleado agregado exitosamente con ID n.'<br/>o 'Error al agregar el empleado.'"] --> OA

    B -- "3 Actualizar" --> UP[/"Pedir ID"/] --> UP2[("obtener_empleados")]
    UP2 --> UP3{"¿Existe?"}
    UP3 -- No --> NF["'Empleado no encontrado.'"] --> OA
    UP3 -- Sí --> UP4[/"Pedir todos los campos<br/>(Enter = mantener)"/] --> UP5{"¿EmpleadoDTO válido?"}
    UP5 -- No --> ERR
    UP5 -- Sí --> UP6[("actualizar_empleado")] --> UP7["'Empleado actualizado exitosamente.'<br/>o 'Error al actualizar el empleado.'"] --> OA

    B -- "4 Eliminar" --> DE[/"Pedir ID"/] --> DE1{"¿Existe?"}
    DE1 -- No --> NF
    DE1 -- Sí --> DE2{"¿Tiene registros<br/>de tiempo?"}
    DE2 -- Sí --> DB1["'No se puede eliminar: ...registros de tiempo asociados.'"] --> OA
    DE2 -- No --> DE3{"¿Tiene proyectos<br/>asignados?"}
    DE3 -- Sí --> DB2["'No se puede eliminar: ...proyectos asignados.'"] --> OA
    DE3 -- No --> DE4{"¿Tiene usuario?"}
    DE4 -- Sí --> DB3["'No se puede eliminar: ...tiene un usuario.'"] --> OA
    DE4 -- No --> DE5[("eliminar_empleado")] --> DE6["'Empleado eliminado exitosamente.'"] --> OA

    B -- "5 Volver" --> MP(["gestion_admin()"])
    B -- otra --> MP
    OA(["otra_accion('empleados')"])
```

## 2. Gestionar Proyectos

```mermaid
flowchart TD
    A(["Proyectos"]) --> B{"Opción"}
    B -- "1 Ver lista" --> L[("listar_proyectos")] --> OA

    B -- "2 Agregar" --> AG[/"Pedir nombre, descripción<br/>y fecha de inicio"/] --> AG2{"¿ProyectoDTO válido?"}
    AG2 -- No --> ERR["Mostrar error"] --> OA
    AG2 -- Sí --> AG3[("insertar_proyecto<br/>(ID por AUTO_INCREMENT)")] --> OA

    B -- "3 Editar" --> ED[("obtener_proyecto")] --> ED2{"¿Existe?"}
    ED2 -- No --> NF["'Proyecto no encontrado.'"] --> OA
    ED2 -- Sí --> ED3[/"Pedir campos (Enter = mantener)"/] --> ED4{"¿ProyectoDTO válido?"}
    ED4 -- No --> ERR
    ED4 -- Sí --> ED5[("actualizar_proyecto")] --> OA

    B -- "4 Eliminar" --> DE{"¿Existe?"}
    DE -- No --> NF
    DE -- Sí --> DE2{"¿Tiene registros<br/>de tiempo?"}
    DE2 -- Sí --> DB1["'No se puede eliminar: ...registros de tiempo asociados.'"] --> OA
    DE2 -- No --> DE3{"¿Tiene empleados<br/>asignados?"}
    DE3 -- Sí --> DB2["'No se puede eliminar: ...empleados asignados.'"] --> OA
    DE3 -- No --> DE4[("eliminar_proyecto")] --> OA

    B -- "5 Asignar" --> AS[/"Pedir ID proyecto e ID empleado"/] --> AS2{"¿ProyectoAsignadoDTO válido?<br/>(ambos existen)"}
    AS2 -- No --> AS3["'No se pudo asignar: ...'"] --> OA
    AS2 -- Sí --> AS4[("asignar_empleado_proyecto")] --> OA

    B -- "6 Proyectos de un empleado" --> P6[("listar_proyectos_por_empleado<br/>+ obtener_proyecto por cada uno")] --> OA
    B -- "7 Empleados de un proyecto" --> P7[("listar_empleados_por_proyecto<br/>+ obtener_empleados por cada uno")] --> OA
    B -- "8 Desasignar" --> P8[("eliminar_empleado_proyecto")] --> OA

    B -- "9 Volver" --> MP(["gestion_admin()"])
    B -- otra --> MP
    OA(["otra_accion('proyectos')"])
```

## 3. Gestionar Usuarios

```mermaid
flowchart TD
    A(["Usuarios"]) --> B{"Opción"}
    B -- "1 Ver lista" --> L[("listar_usuarios")] --> OA

    B -- "2 Asignar" --> AS[/"Pedir ID del empleado"/] --> AS2[("obtener_empleados")]
    AS2 --> AS3{"¿Existe?"}
    AS3 -- No --> NF["'Empleado no encontrado.'"] --> OA
    AS3 -- Sí --> AS4[/"Pedir nombre de usuario<br/>y contraseña"/] --> AS5{"¿Contraseña de<br/>8+ caracteres?"}
    AS5 -- No --> CORTA["'La contraseña debe tener al menos 8 caracteres.'"] --> OA
    AS5 -- Sí --> AS6[/"Pedir tipo (Administrador/Empleado)"/] --> AS7{"¿UsuarioDTO válido?<br/>(nombre 5+, hash, tipo)"}
    AS7 -- No --> ERR["Mostrar error"] --> OA
    AS7 -- Sí --> AS8[("asignar_usuario<br/>(contraseña hasheada)")] --> OA

    B -- "3 Cambiar contraseña" --> CC[/"Pedir usuario y nueva contraseña"/] --> CC2{"¿8+ caracteres?"}
    CC2 -- No --> CORTA
    CC2 -- Sí --> CC3[("cambiar_contrasena(usuario, hashear(...))")] --> OA

    B -- "4 Cambiar tipo" --> CT[/"Pedir usuario y tipo"/] --> CT2{"¿Administrador<br/>o Empleado?"}
    CT2 -- No --> CT3["'El tipo de usuario no es valido.'"] --> OA
    CT2 -- Sí --> CT4[("actualizar_tipo_usuario")] --> OA

    B -- "5 Eliminar" --> EL[/"Pedir nombre de usuario"/] --> EL2[("eliminar_usuario")] --> OA

    B -- "6 Volver" --> MP(["gestion_admin()"])
    B -- otra --> MP
    OA(["otra_accion('usuarios')"])
```

## 4. Gestionar Administradores

Los administradores se manejan con la columna `usuarios.tipo_usuario` (no hay una tabla aparte).

```mermaid
flowchart TD
    A(["Administradores"]) --> B{"Opción"}
    B -- "1 Ver lista" --> L[("listar_admins<br/>(JOIN usuarios + empleados)")] --> OA

    B -- "2 Asignar" --> AS[/"Pedir ID del empleado"/] --> AS2{"¿Empleado existe?"}
    AS2 -- No --> NF["'Empleado no encontrado.'"] --> OA
    AS2 -- Sí --> AS3[("asignar_admin<br/>tipo_usuario = 'Administrador'")]
    AS3 --> AS4{"¿Tiene usuario?"}
    AS4 -- Sí --> OK1["'Administrador asignado exitosamente.'"] --> OA
    AS4 -- No --> NO1["'No se pudo asignar: el empleado debe tener un usuario...'"] --> OA

    B -- "3 Eliminar" --> EL[/"Pedir ID"/] --> EL2[("eliminar_admin<br/>tipo_usuario = 'Empleado'")]
    EL2 --> EL3{"¿Era administrador?"}
    EL3 -- Sí --> OK2["'Administrador eliminado exitosamente.'"] --> OA
    EL3 -- No --> NO2["'No se pudo eliminar: ese empleado no es administrador.'"] --> OA

    B -- "4 Volver" --> MP(["gestion_admin()"])
    B -- otra --> MP
    OA(["otra_accion('administradores')"])
```

## 5. Gestionar Departamentos

```mermaid
flowchart TD
    A(["Departamentos"]) --> B{"Opción"}
    B -- "1 Ver lista" --> L[("listar_departamentos")] --> L2["Mostrar cada uno<br/>('(sin gerente)' si no tiene)"] --> OA

    B -- "2 Agregar" --> AG[/"Pedir ID, nombre y gerente<br/>(Enter = sin gerente)"/] --> AG2{"¿DepartamentoDTO válido?"}
    AG2 -- No --> ERR["Mostrar error"] --> OA
    AG2 -- Sí --> AG3[("agregar_departamento")] --> OA

    B -- "3 Actualizar" --> UP[("obtener_departamento")] --> UP2{"¿Existe?"}
    UP2 -- No --> NF["'Departamento no encontrado.'"] --> OA
    UP2 -- Sí --> UP3[/"Pedir nombre y gerente<br/>(Enter = mantener)"/] --> UP4{"¿DepartamentoDTO válido?"}
    UP4 -- No --> ERR
    UP4 -- Sí --> UP5[("actualizar_departamento")] --> OA

    B -- "4 Eliminar" --> DE{"¿Existe?"}
    DE -- No --> NF
    DE -- Sí --> DE2{"¿tiene_empleados?"}
    DE2 -- Sí --> DB["'No se puede eliminar: el departamento tiene empleados.'"] --> OA
    DE2 -- No --> DE3[("eliminar_departamento")] --> OA

    B -- "5 Volver" --> MP(["gestion_admin()"])
    B -- otra --> MP
    OA(["otra_accion('departamentos')"])
```

## 6. Gestionar Registros de Tiempo

```mermaid
flowchart TD
    A(["Registros de tiempo"]) --> B{"Opción"}
    B -- "1 Registrar" --> R1[/"Pedir fecha (Enter = hoy), horas,<br/>descripción, ID empleado e ID proyecto"/]
    R1 --> R2{"¿RegistroTiempoDTO válido?"}
    R2 -- No --> ERR["Mostrar error"] --> OA
    R2 -- Sí --> R3[("registrar_tiempo")] --> R4["'Tiempo registrado exitosamente.'<br/>o 'Ocurrió un error al registrar el tiempo.'"] --> OA

    B -- "2 Por empleado" --> R5[("listar_registros_por_empleado")] --> OA
    B -- "3 Por proyecto" --> R6[("listar_registros_por_proyecto")] --> OA
    B -- "4 Por fecha" --> R7[/"Pedir fecha"/] --> R8{"¿Formato YYYY-MM-DD?"}
    R8 -- No --> R9["'La fecha debe tener el formato YYYY-MM-DD'"] --> OA
    R8 -- Sí --> R10[("listar_registros_por_fecha")] --> OA

    B -- "5 Volver" --> MP(["gestion_admin()"])
    B -- otra --> MP
    OA(["otra_accion('registros de tiempo')"])
```

## 7. Generar Informe por empleado

```mermaid
flowchart TD
    A(["Informe"]) --> B[/"Pedir ID del empleado"/]
    B --> C{"¿Es número entero?"}
    C -- No --> D["'El ID del empleado debe ser un número entero.'"] --> OA
    C -- Sí --> E[("generar_informe(id)<br/>datos del empleado + departamento")]
    E --> F{"¿Hay informe?"}
    F -- No --> G["'No se pudo generar el informe.'"] --> OA
    F -- Sí --> H["generar_informe_pdf(informe)"]
    H --> I{"¿Se creó el PDF?"}
    I -- Sí --> J["'Informe generado en: ruta'<br/>(carpeta informes/)"] --> OA
    I -- No --> K["'Ocurrió un error al generar el PDF.'"] --> OA
    OA(["otra_accion('informes')"])
```
