# Práctica de mantenimiento: OpenEduCat 19.0 (Grupo ALL)

Universidad Técnica Estatal de Quevedo, Facultad de Ciencias de la Computación, carrera de Ingeniería en Software.

Práctica: Análisis de un sistema heredado: identificación de necesidades de mantenimiento.

Grupo ALL: Washington Apunte, Stefany Loor (líder), Jordan Loor y Justin Cruz.

## Sistema analizado

OpenEduCat es un sistema de gestión educativa de código abierto desarrollado por OpenEduCat Inc. Funciona como un conjunto de módulos sobre Odoo y administra los procesos académicos y administrativos de una institución educativa.

- Edición: Community, rama estable 19.0, tomada del repositorio oficial: https://github.com/openeducat/openeducat_erp
- Versión analizada: commit `0c4fe108`, marcado con la etiqueta `version-analizada`. Los commits posteriores de este repositorio solo agregan archivos de la práctica; el código del sistema no se modifica.
- Licencia: LGPL-3.0. Los derechos de autor del sistema son de OpenEduCat Inc. (archivo `LICENSE`).

## Módulos del sistema

| Módulo | Función |
|---|---|
| `openeducat_core` | Estudiantes, docentes, cursos, grupos y materias |
| `openeducat_admission` | Admisiones |
| `openeducat_fees` | Pensiones |
| `openeducat_assignment` | Tareas |
| `openeducat_attendance` | Asistencia |
| `openeducat_timetable` | Horarios |
| `openeducat_classroom` | Aulas |
| `openeducat_facility` | Instalaciones |
| `openeducat_library` | Biblioteca |
| `openeducat_activity` | Actividades |
| `openeducat_parent` | Padres de familia |
| `openeducat_exam` | Exámenes y calificaciones |
| `openeducat_erp` | Instala los doce módulos anteriores |
| `theme_web_openeducat` | Tema del sitio web |

## Requisitos

- Docker Desktop en Windows o macOS, o Docker Engine con Docker Compose en Linux.
- Git.
- Unos 4 GB de RAM libres y 5 GB de disco para las imágenes y la base de datos.

## Cómo levantar el sistema completo

Este repositorio contiene los módulos de OpenEduCat. El archivo `docker-compose.yml` agrega el servidor Odoo 19 Community (imagen oficial) y PostgreSQL 16, de modo que el sistema queda completo y funcionando.

1. Abrir una terminal en la carpeta donde se guardará el proyecto. En Windows conviene usar PowerShell sin permisos de administrador y ubicarse en Documentos con `cd $HOME\Documents`. Después, clonar el repositorio y entrar en la carpeta:

   ```
   git clone https://github.com/Washinton-Apunte/mantenimiento-openeducat-ALL.git
   cd mantenimiento-openeducat-ALL
   ```

2. Con Docker en ejecución (en Windows, con Docker Desktop abierto), levantar los contenedores y comprobar que los dos estén en ejecución:

   ```
   docker compose up -d
   docker compose ps
   ```

   La primera vez se descargan más de 800 MB de imágenes y, con una conexión lenta, puede tardar más de 20 minutos. Odoo solo se puede abrir desde el mismo computador, por el puerto 8069, así que cada integrante trabaja con su propia base de datos.

3. Abrir http://localhost:8069 y crear la base de datos. Si no abre, usar http://127.0.0.1:8069. Esta pantalla de Odoo aparece en inglés; entre paréntesis va el nombre de cada campo:
   - Contraseña maestra (Master Password): guardar la que propone el formulario, fuera del repositorio.
   - Nombre de la base (Database Name): `openeducat`.
   - Correo y contraseña del administrador (Email y Password): los define cada persona y no se suben al repositorio.
   - Idioma (Language): Español (EC). País (Country): Ecuador.
   - Datos de demostración (Demo data): marcar la casilla, para tener datos de ejemplo.

   Estas contraseñas no deben aparecer en las capturas del informe.

4. Instalar OpenEduCat. Al crear la base, Odoo abre Aplicaciones, donde ya aparecen los módulos de OpenEduCat. Pulsar Activar en OpenEduCat ERP. Este módulo instala los doce módulos funcionales y las aplicaciones de Odoo que necesitan: Empleados, Sitio web, Contactos y Facturación. La instalación tarda unos minutos y no hay que recargar la página mientras dice Cargando. Los botones Actualizar de otras aplicaciones son de la edición Enterprise, que es de pago, y no se usan.

5. Al terminar se abre el asistente del sitio web. Pulsar Omitir y empezar desde cero, abajo a la derecha; el sitio web no hace falta para la práctica.

6. Abrir el menú de la cuadrícula, arriba a la izquierda, y comprobar que aparecen SIS, Estudiantes, Admisiones, Horario, Asistencia a clases, Asignaciones, Exámenes y Biblioteca. En Estudiantes deben salir 25 estudiantes de prueba.

## Detener o reiniciar

- Detener sin perder datos: `docker compose stop`
- Volver a iniciar: `docker compose start`
- Borrar contenedores y datos para empezar de cero: `docker compose down -v`

## Estructura del repositorio

- Carpetas `openeducat_*` y `theme_web_openeducat`: módulos del sistema analizado.
- `docker-compose.yml`: entorno de ejecución.
- `cfg_run_pylint.cfg` y `cfg_run_flake8.cfg`: configuración de análisis estático incluida por OpenEduCat.
- `practica/`: evidencias y reportes de la práctica, que se agregan durante el trabajo.

## Enlaces oficiales de OpenEduCat

- Sitio web: https://openeducat.org
- Documentación: https://doc.openeducat.org/
- Guía de instalación oficial: https://doc.openeducat.org/administration/install.html
- Reporte de errores: https://github.com/openeducat/openeducat_erp/issues
