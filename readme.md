# Brillo Astur — Business Management Platform

**Python | Flask | MySQL | Jinja2 | Gunicorn**

## Project overview (EN)

A web application for a cleaning services business in Asturias, Spain. It combines a customer quotation calculator, SQL-backed service and location lookups, an authenticated administration dashboard and email notifications.

## Architecture

```mermaid
flowchart LR
    U[Customer browser] --> F[Flask]
    A[Admin browser] --> F
    F --> Q[Quotation logic]
    Q --> D[(MySQL database)]
    F --> D
    F --> M[SMTP notifications]
    F --> T[Jinja2 templates]
```

## Local development

1. Clone the repository and check out the portfolio branch if reviewing the open pull request.
2. Create and activate a Python virtual environment (`python -m venv .venv`).
3. Install dependencies: `python -m pip install -r requirements.txt`.
4. Create an isolated MySQL-compatible demonstration database and import [database/demo_schema.sql](database/demo_schema.sql). Never import demo data into production.
5. Set the environment variables listed in [.env.example](.env.example) in your shell or hosting platform. The application does not automatically load dotenv files. Use a strong random SECRET_KEY and unique admin credentials. Configure database TLS and CA certificate for your database provider. For local HTTP only, set SESSION_COOKIE_SECURE=0.
6. Start the application with `python app.py` and open http://localhost:5000.

The demo schema is based on the application's SQL queries; a full database-backed installation has not yet been validated. SMTP requires separate configuration.

## Testing and CI

Run `python -m unittest discover -s tests -v`. Six security regression tests cover authentication, administrative HTTP methods, CSRF and invalid status handling. [Verified CI run](https://github.com/Rogerio-batista-de-oliveira/brilloastur/actions/runs/48882911229). These tests do not establish full application security or database integration.

## Engineering roadmap

- [x] Remove default authentication credentials in the proposed branch.
- [x] Require POST and CSRF validation for administrative operations.
- [x] Add demo schema, environment template and security regression tests.
- [ ] Rotate previously exposed credentials and confirm deployment configuration.
- [ ] Validate database integration, quote inputs and public form abuse protection.
- [ ] Remove tracked virtual environment files after checking deployment dependencies.

Deployment details below reflect existing project documentation; live deployment and performance have not been independently verified.

## Documentación original (ES)


![Estado](https://img.shields.io/badge/Estado-Producción-green?style=for-the-badge)
![Tecnología](https://img.shields.io/badge/Tecnología-Flask_%7C_MySQL_%7C_Bootstrap_5-blue?style=for-the-badge)
![Deploy](https://img.shields.io/badge/Deploy-Render-informational?style=for-the-badge)

**Brillo Astur** es una solución web integral diseñada para servicios de limpieza avanzada con sede en **Mieres, Asturias**. El sistema combina una estética corporativa elegante con herramientas interactivas de alta precisión para la captación y gestión de clientes.

---

## 🚀 Funcionalidades Principales

### 🧮 1. Motor de Cálculo Lógico (Business Logic)
El núcleo del sistema procesa múltiples variables para ofrecer un presupuesto transparente y exacto:
* **Desglose Detallado:** Calcula mano de obra, suplemento de materiales profesionales (**20,00€**) e IVA (21%).
* **Logística Automatizada:** Calcula el desplazamiento dinámico desde Mieres. Si la ruta atraviesa el peaje del Huerna (AP-66), el sistema añade automáticamente los **27,00€** correspondientes.
* **Interfaz Dinámica:** Los resultados se presentan mediante un Modal interactivo con opción de impresión profesional.

### 📍 2. Validación de Ubicación y Servicios
* **Validación en Tiempo Real:** Mediante JavaScript y la API de *Nominatim*, el sistema valida el Código Postal y autocompleta la localidad.
* **Rutas Dinámicas:** Páginas específicas para `Hogar` y `Fin de Obra` que adaptan el contenido según la necesidad técnica del cliente.

### 🔐 3. Panel de Gestión Administrativa (Backoffice)
* **Control de Leads:** Entorno protegido mediante `@login_required` donde el administrador gestiona los presupuestos recibidos.
* **Integración WhatsApp:** Enlace directo para contactar al cliente con un solo clic desde la tabla de gestión.
* **Notificaciones:** Envío automático de alertas por correo electrónico mediante **Flask-Mail** (SMTP).

---

## 🚀 Infraestructura y Despliegue (DevOps)
Esta sección detalla el flujo de trabajo técnico y la arquitectura de nube utilizada para garantizar que **Brillo Astur** sea una plataforma escalable y segura.

### ☁️ 1. Arquitectura de Datos (TiDB Cloud)
En lugar de una base de datos local, el proyecto utiliza **TiDB Cloud**, una base de datos SQL distribuida de última generación con compatibilidad MySQL.
* **Conexión Segura:** Implementación de túneles **SSL/TLS** mediante certificados de CA (`isrgrootx1.pem`) para proteger la integridad de los datos de los clientes en tránsito.
* **Escalabilidad:** Arquitectura preparada para soportar picos de tráfico sin pérdida de rendimiento.

### 🛠️ 2. Pipeline de Despliegue (Git & Render)
Se ha implementado un flujo de **Integración Continua (CI/CD)**:
* **Control de Versiones (Git/GitHub):** Gestión de código mediante ramas, asegurando que cada cambio sea registrado y reversible.
* **Deploy Automatizado en Render:** Conexión directa entre el repositorio de GitHub y los servidores de Render. Cada `git push origin main` dispara automáticamente:
    1. La reconstrucción del entorno virtual de Python.
    2. La instalación de dependencias mediante `requirements.txt`.
    3. El reinicio del servidor **Gunicorn** para aplicar cambios sin tiempo de inactividad.

---

## 📂 Estructura del Repositorio

```text
/brillo-astur
│
├── app.py                # Servidor Flask y motor de cálculo
├── requirements.txt      # Dependencias del sistema
├── static/               # CSS, JS y Multimedia (Video/Imágenes)
├── templates/            # Vistas Jinja2
│   ├── layout.html       # Estructura global y Navbar
│   ├── home.html         # Landing page
│   ├── calculadora.html  # Interfaz del presupuesto detallado
│   ├── servicio.html     # Página dinámica de servicios
│   ├── admin.html        # Panel de gestión
│   └── login.html        # Acceso administrativo
└── readme.md             # Documentación técnica
```
