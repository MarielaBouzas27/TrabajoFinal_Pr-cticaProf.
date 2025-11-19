# Sistema Web de Ventas – Pizza Project

Permite simular la venta de productos gestionando stock, clientes y comprobantes.  
Dockerizado y listo para ejecutar con **un solo comando**.

## Requisitos

- Docker & Docker Compose (instalados y en PATH)
- Git (para clonar)

## Instalación y puesta en marcha

1. Cloná el repositorio:

```bash
git clone https://github.com/TU_USUARIO/TU_REPO.git
cd TU_REPO
```

2. Levantá el proyecto (**un solo comando**):

```bash
docker-compose up --build
```

3. Abrir en el navegador:

- Sitio: [http://localhost:8000](http://localhost:8000)
- Admin: [http://localhost:8000/admin](http://localhost:8000/admin)

> Usuario inicial: `admin1`  
> Contraseña: `admin`

## Comandos útiles

| Acción | Comando |
|--------|---------|
| Levantar servicios | `docker-compose up -d` |
| Ver logs | `docker-compose logs -f` |
| Detener todo | `docker-compose down` |
| Entrar al contenedor | `docker-compose exec web bash` |

## Servicios levantados

| Servicio | Puerto | Descripción |
|----------|--------|-------------|
| web (Django) | 8000 | Aplicación principal |
| db (PostgreSQL) | 5432 | Base de datos |

## Tecnologías

- Django 5.2.8
- PostgreSQL 15
- Docker + docker-compose
- Bootstrap 4 + crispy-forms
- django-allauth
- WeasyPrint (para PDF)

## Fixtures incluidos

- 25 productos de ejemplo
- 10 clientes
- 3 usuarios admin (`admin1`, `admin2`, `admin3`) → pass: `admin`

## Notas

- Las migraciones se aplican automáticamente al levantar el contenedor.
- Los datos de prueba se cargan automáticamente (fixtures).

