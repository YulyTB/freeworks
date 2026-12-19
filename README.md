# FreeWorks – Sistema de Gestión de Proyectos Freelance

## 1. Descripción del proyecto

FreeWorks es una aplicación web orientada a profesionales freelance que necesitan organizar, administrar y realizar el seguimiento de sus proyectos, clientes y entregables desde una plataforma centralizada.

La aplicación permite visualizar el estado de los proyectos, controlar las fechas de entrega, calcular automáticamente el porcentaje de avance, registrar comentarios de clientes e identificar entregables atrasados.

## 2. Integrantes

- Yuly Carolina Trujillo Bañol.
- Juan Exequiel Palominos Urzúa.

**Asignatura:** Aplicaciones y Tecnologías de la Web.

## 3. Funcionalidades principales

- Panel general con indicadores de gestión.
- Registro y visualización de proyectos.
- Administración de clientes mediante el backend.
- Registro de entregables con nombre, descripción y fecha de entrega.
- Registro de archivos simulados asociados a los entregables.
- Cálculo automático del porcentaje de avance.
- Actualización manual del estado de los proyectos.
- Identificación automática de proyectos atrasados.
- Registro y visualización de comentarios de clientes.
- Filtros por cliente, estado y prioridad.
- Búsqueda por nombre de proyecto o entregable.
- Notificaciones de entregables atrasados.
- Diseño responsivo y navegación intuitiva.
- Persistencia de datos.

## 4. Tecnologías utilizadas

### Frontend

- Angular.
- TypeScript.
- HTML5.
- CSS3.
- Node.js.
- npm.

### Backend

- Python.
- Django.
- Django REST Framework.
- SQLite.
- Django CORS Headers.

### Infraestructura y herramientas

- Docker.
- Docker Compose.
- Nginx.
- Git.
- GitHub.
- Visual Studio Code.
- Vitest.

## 5. Arquitectura de la solución

FreeWorks utiliza una arquitectura cliente-servidor, separando la interfaz de usuario de la lógica de negocio y el almacenamiento de datos.

- **Frontend:** interfaz web desarrollada en Angular.
- **Backend:** API REST desarrollada con Django REST Framework.
- **Base de datos:** SQLite para almacenar la información.
- **Nginx:** servidor web para la distribución del frontend y la comunicación con la API en Docker.
- **Docker Compose:** coordinación de los contenedores del frontend y backend.

La comunicación entre el frontend y el backend se realiza mediante solicitudes HTTP y respuestas en formato JSON.

## 6. Estructura del proyecto

```text
freeworks/
├── backend/
│   ├── config/
│   ├── proyectos/
│   │   ├── fixtures/
│   │   ├── migrations/
│   │   ├── admin.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── .dockerignore
│   ├── Dockerfile
│   ├── manage.py
│   └── requirements.txt
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── app/
│   │   │   ├── services/
│   │   │   ├── app.ts
│   │   │   ├── app.html
│   │   │   ├── app.css
│   │   │   └── app.config.ts
│   │   └── styles.css
│   ├── .dockerignore
│   ├── Dockerfile
│   ├── angular.json
│   ├── nginx.conf
│   ├── proxy.conf.json
│   └── package.json
├── .gitignore
├── docker-compose.yml
└── README.md
```

## 7. Modelo de datos

El sistema está compuesto por cuatro entidades principales:

| Entidad    | Descripción                                                                     |
| ---------- | ------------------------------------------------------------------------------- |
| Cliente    | Almacena el nombre y correo electrónico del cliente.                            |
| Proyecto   | Contiene la información, fechas, estado y prioridad de cada proyecto.           |
| Entregable | Registra las actividades, fechas de entrega, archivos simulados y cumplimiento. |
| Comentario | Almacena los comentarios asociados a cada proyecto.                             |

### Relaciones

- Un cliente puede tener múltiples proyectos.
- Un proyecto puede tener múltiples entregables.
- Un proyecto puede tener múltiples comentarios.

## 8. Reglas de negocio

### Cálculo del progreso

El porcentaje de avance se calcula automáticamente mediante la siguiente fórmula:

```text
Progreso = (Entregables completados / Total de entregables) × 100
```

Cuando un proyecto no tiene entregables registrados, su progreso corresponde al 0 %.

### Estados de los proyectos

- Pendiente.
- En progreso.
- Finalizado.
- Atrasado.

Un proyecto no finalizado se identifica automáticamente como atrasado cuando su fecha de entrega es anterior a la fecha actual.

### Prioridades

- Baja.
- Media.
- Alta.

### Validación de fechas

- La fecha de entrega de un proyecto no puede ser anterior a su fecha de inicio.
- La fecha de un entregable debe encontrarse dentro del período establecido para el proyecto.
- Los entregables pendientes cuya fecha de entrega haya vencido generan notificaciones de atraso.

## 9. Requisitos para la ejecución local

- Python 3.12.
- Node.js compatible con la versión de Angular del proyecto.
- npm.
- Git.

Para la ejecución mediante contenedores se requiere:

- Docker Desktop o Docker Engine.
- Docker Compose.

## 10. Instalación y ejecución local

Una vez descargado o clonado el repositorio, ingresar a la carpeta principal del proyecto.

### 10.1. Configuración del backend

Abrir una terminal y ejecutar:

```bash
cd backend
python3 -m venv venv
```

Activar el entorno virtual en macOS o Linux:

```bash
source venv/bin/activate
```

En Windows:

```bash
venv\Scripts\activate
```

Instalar las dependencias:

```bash
python -m pip install -r requirements.txt
```

Ejecutar las migraciones:

```bash
python manage.py migrate
```

Cargar los datos de demostración:

```bash
python manage.py loaddata datos_demo
```

Iniciar el servidor:

```bash
python manage.py runserver
```

El backend estará disponible en:

- API REST: http://localhost:8000/api/
- Administración: http://localhost:8000/admin/

Para acceder al panel de administración, se debe crear un superusuario mediante el siguiente comando:

```bash
python manage.py createsuperuser
```

### 10.2. Configuración del frontend

Abrir una segunda terminal desde la carpeta principal del proyecto.

```bash
cd frontend
npm ci
npm start
```

La aplicación estará disponible en:

http://localhost:4200

Para el funcionamiento local, ambos servidores deben permanecer activos.

## 11. Ejecución mediante Docker

Docker permite ejecutar la aplicación sin instalar individualmente las dependencias del frontend y backend en el equipo.

### 11.1. Construcción e inicio de los contenedores

Abrir Docker Desktop y ejecutar desde la carpeta principal del proyecto:

```bash
docker compose up --build -d
```

### 11.2. Verificación de los contenedores

```bash
docker compose ps
```

Se deben visualizar los servicios frontend y backend en ejecución.

### 11.3. Carga de datos de demostración

Ejecutar una sola vez sobre una base de datos nueva:

```bash
docker compose exec backend python manage.py loaddata datos_demo
```

### 11.4. Acceso a la aplicación

- Frontend: http://localhost:8080
- Backend: http://localhost:8000/api/

### 11.5. Detención de los contenedores

```bash
docker compose down
```

### 11.6. Reinicio de los contenedores

```bash
docker compose up -d
```

Los datos se conservan mediante un volumen persistente de Docker.

No se debe utilizar la opción `-v` al detener los contenedores si se desea conservar la información almacenada.

## 12. API REST

La aplicación dispone de los siguientes endpoints:

| Método | Endpoint                         | Descripción                      |
| ------ | -------------------------------- | -------------------------------- |
| GET    | /api/clientes/                   | Listar clientes.                 |
| POST   | /api/clientes/                   | Registrar un cliente.            |
| GET    | /api/proyectos/                  | Listar proyectos.                |
| POST   | /api/proyectos/                  | Registrar un proyecto.           |
| GET    | /api/proyectos/{id}/             | Consultar un proyecto.           |
| PATCH  | /api/proyectos/{id}/             | Actualizar un proyecto.          |
| GET    | /api/entregables/                | Listar entregables.              |
| POST   | /api/entregables/                | Registrar un entregable.         |
| PATCH  | /api/entregables/{id}/           | Actualizar un entregable.        |
| GET    | /api/comentarios/                | Listar comentarios.              |
| POST   | /api/comentarios/                | Registrar un comentario.         |
| GET    | /api/proyectos/resumen/          | Obtener indicadores generales.   |
| GET    | /api/entregables/notificaciones/ | Consultar entregables atrasados. |

### Ejemplos de filtros y búsquedas

```text
/api/proyectos/?cliente=TecnoSur
/api/proyectos/?estado=ATRASADO
/api/proyectos/?prioridad=ALTA
/api/proyectos/?buscar=Carrito
```

## 13. Datos de demostración

El proyecto incluye datos ficticios para facilitar la evaluación de sus funcionalidades.

| Proyecto              | Cliente         | Estado inicial | Progreso |
| --------------------- | --------------- | -------------- | -------- |
| Sitio web corporativo | TecnoSur        | En progreso    | 50 %     |
| Tienda online         | Comercial Nova  | Atrasado       | 50 %     |
| Identidad visual      | Studio Creativo | Finalizado     | 100 %    |
| Aplicación móvil      | TecnoSur        | Pendiente      | 0 %      |

Los datos iniciales incluyen:

- 3 clientes.
- 4 proyectos.
- 8 entregables.
- 4 comentarios.

Los estados calculados y las notificaciones pueden variar según la fecha en que se ejecute la aplicación.

## 14. Pruebas automatizadas

Se implementaron 21 pruebas automatizadas para verificar el funcionamiento de la solución.

| Componente       | Pruebas ejecutadas | Pruebas aprobadas |
| ---------------- | -----------------: | ----------------: |
| Backend Django   |                 12 |                12 |
| Frontend Angular |                  9 |                 9 |
| Total            |                 21 |                21 |

### Pruebas del backend

Desde la carpeta backend, con el entorno virtual activado:

```bash
python manage.py test proyectos
```

También pueden ejecutarse mediante Docker:

```bash
docker compose exec backend python manage.py test proyectos
```

### Pruebas del frontend

Desde la carpeta frontend:

```bash
npm test -- --watch=false
```

### Compilación del frontend

```bash
npm run build -- --configuration production
```

Se verificó satisfactoriamente la compilación del frontend, la ejecución de las pruebas automatizadas y el funcionamiento de la aplicación mediante Docker Compose.

## 15. Control de versiones

El proyecto utiliza Git como sistema de control de versiones y una estrategia de ramas basada en funcionalidades.

Las principales ramas utilizadas durante el desarrollo fueron:

- main
- feature/backend-setup
- feature/data-models
- feature/business-logic
- feature/rest-api
- feature/filters-notifications
- feature/frontend-setup
- feature/frontend-integration
- feature/testing
- feature/docker

Los cambios se registraron mediante commits descriptivos y se integraron progresivamente en la rama principal.

El repositorio supera el mínimo de 10 commits de desarrollo solicitado para la evaluación.

El archivo `.gitignore` permite excluir dependencias, entornos virtuales, bases de datos locales y archivos temporales que no deben formar parte del repositorio.

## 16. Alcance y consideraciones

FreeWorks corresponde a un Producto Mínimo Viable (MVP) desarrollado con fines académicos.

Los archivos asociados a los entregables son simulados mediante el registro de sus nombres. No se realiza almacenamiento físico de documentos.

La aplicación utiliza información ficticia y está configurada para su ejecución en un entorno local de demostración. No contempla autenticación de usuarios finales ni las medidas adicionales necesarias para un despliegue público en producción.

## 17. Conclusión

FreeWorks proporciona una solución web integrada para la gestión de proyectos freelance, facilitando la organización de entregables, el seguimiento del progreso y el control de fechas de entrega.

La integración entre Angular y Django REST Framework, junto con el uso de Docker, las pruebas automatizadas y el control de versiones mediante Git, permite disponer de una aplicación funcional, reproducible y organizada.

---

**FreeWorks – Versión 1.0**

Proyecto académico – 2026.
