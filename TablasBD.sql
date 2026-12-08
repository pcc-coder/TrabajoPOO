-- departamentos
CREATE TABLE departamentos (
    id_departamento INT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    gerente_asociado INT
);

-- empleados (atributos y herencia de Administrador/Usuario)
CREATE TABLE empleados (
    id_empleado INT PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL,
    direccion VARCHAR(200) NOT NULL,
    numero_telefono VARCHAR(30) NOT NULL,
    correo_electronico VARCHAR(120) NOT NULL UNIQUE,
    fecha_inicio VARCHAR(20) NOT NULL,
    salario INT NOT NULL CHECK (salario >=0),
    id_departamento INT NOT NULL
);

ALTER TABLE departamentos
ADD CONSTRAINT fk_departamento_gerente
FOREIGN KEY (gerente_asociado) REFERENCES empleados(id_empleado);

ALTER TABLE empleados
ADD CONSTRAINT fk_empleado_departamento
FOREIGN KEY (id_departamento) REFERENCES departamentos(id_departamento);

-- usuarios
CREATE TABLE usuarios (
    id_empleado INT NOT NULL PRIMARY KEY,
    nombre_user VARCHAR(80) NOT NULL UNIQUE,
    contrasena_user VARCHAR(255) NOT NULL,
    tipo_usuario VARCHAR(40) NOT NULL
);

ALTER TABLE usuarios
ADD CONSTRAINT fk_usuario_empleado
FOREIGN KEY (id_empleado) REFERENCES empleados(id_empleado);

-- proyectos
CREATE TABLE proyectos (
    id_proyecto INT PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL,
    descripcion TEXT NOT NULL,
    fecha_inicio VARCHAR(20) NOT NULL
);

-- asignación de empleados a proyectos
CREATE TABLE proyectos_asignados (
    id_proyecto INT NOT NULL,
    id_empleado INT NOT NULL
);

ALTER TABLE proyectos_asignados
ADD CONSTRAINT fk_pa_proyecto
FOREIGN KEY (id_proyecto) REFERENCES proyectos(id_proyecto);
ALTER TABLE proyectos_asignados
ADD CONSTRAINT fk_pa_empleado
FOREIGN KEY (id_empleado) REFERENCES empleados(id_empleado);

-- registro de tiempo
CREATE TABLE registros_tiempo (
    id_registro INT PRIMARY KEY,
    fecha VARCHAR(20) NOT NULL,
    horas_trabajadas DECIMAL(5,2) NOT NULL CHECK (horas_trabajadas > 0),
    descripcion TEXT NOT NULL,
    id_empleado INT NOT NULL,
    id_proyecto INT NOT NULL
);

ALTER TABLE registros_tiempo
ADD CONSTRAINT fk_rt_empleado
FOREIGN KEY (id_empleado) REFERENCES empleados(id_empleado);
ALTER TABLE registros_tiempo
ADD CONSTRAINT fk_rt_proyecto
FOREIGN KEY (id_proyecto) REFERENCES proyectos(id_proyecto);

SET FOREIGN_KEY_CHECKS = 0;
ALTER TABLE empleados MODIFY id_empleado INT(11) NOT NULL AUTO_INCREMENT;
ALTER TABLE proyectos MODIFY id_proyecto INT(11) NOT NULL AUTO_INCREMENT;
SET FOREIGN_KEY_CHECKS = 1;
ALTER TABLE registros_tiempo MODIFY id_registro INT(11) NOT NULL AUTO_INCREMENT;