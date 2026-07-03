# 📊 Monitoreo-Lab

Laboratorio de **monitoreo y observabilidad** con Docker, Prometheus, Grafana y una app Python con métricas personalizadas. Ideal para clases de DevOps, laboratorios y autoformación.

![Build](https://img.shields.io/badge/build-passing-brightgreen)
![Docker](https://img.shields.io/badge/docker-compose-2496ED)
![License](https://img.shields.io/badge/license-MIT-blue)

## Tabla de Contenidos

- [Descripción](#descripción)
- [Características](#características)
- [Requisitos Previos](#requisitos-previos)
- [Instalación](#instalación)
- [Configuración](#configuración)
- [Uso](#uso)
- [Arquitectura](#arquitectura)
- [Stack Tecnológico](#stack-tecnológico)
- [Uso de Prometheus](#uso-de-prometheus)
- [Uso de Grafana](#uso-de-grafana)
- [Ejercicios Recomendados](#ejercicios-recomendados)
- [Troubleshooting](#troubleshooting)
- [Roadmap](#roadmap)
- [Documentación](#documentación)
- [Contribución](#contribución)
- [Soporte](#soporte)
- [Versionado](#versionado)
- [Autores](#autores)
- [Licencia](#licencia)
- [Apóyanos](#apóyanos)
- [Agradecimientos](#agradecimientos)

## Descripción

Monitoreo-Lab es un proyecto práctico para aprender **monitoreo continuo** de sistemas y aplicaciones usando contenedores Docker. Levanta con un solo comando un stack de observabilidad completo — recolección de métricas con Prometheus, visualización con Grafana, métricas del host con Node Exporter y una aplicación demo en Flask que expone métricas personalizadas — para que puedas experimentar con consultas PromQL, dashboards y alertas en un entorno controlado.

### Flujo de Funcionamiento

```mermaid
graph LR
    U[Usuario] -->|HTTP| APP[App Demo Flask]
    APP -->|/metrics| P[Prometheus]
    NE[Node Exporter] -->|/metrics| P
    P -->|consulta| G[Grafana]
    G -->|dashboards| U
```

## Características

- ✅ Stack de observabilidad completo con un solo `docker compose up`.
- ✅ App demo en Flask que expone métricas Prometheus personalizadas.
- ✅ Métricas del host con Node Exporter.
- ✅ Dashboards y consultas PromQL listos para explorar.
- ✅ Credenciales de Grafana configurables por variables de entorno.
- 📋 Alertas y dashboards preaprovisionados (planificado — ver [roadmap](docs/product/roadmap.md)).

## Requisitos Previos

Antes de comenzar, asegúrate de tener instalado:

- **Docker**: v20.10 o superior
- **Docker Compose**: v2 o superior (`docker compose`)
- **RAM**: mínimo 2 GB libres
- **Sistema operativo**: Linux, macOS o Windows (con WSL2)

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/brayandiazc/monitoreo-lab.git
cd monitoreo-lab
```

### 2. (Opcional) Configurar variables de entorno

```bash
cp .env.example .env
# Edita .env si quieres cambiar las credenciales de Grafana
```

### 3. Lanzar todos los servicios

```bash
docker compose up --build -d
```

### 4. Verificar los contenedores

```bash
docker ps
```

Debes ver: `prometheus`, `grafana`, `node_exporter`, `app-demo`.

## Configuración

Este proyecto funciona **sin configuración**: `docker compose up` usa valores por defecto. Las variables de entorno opcionales se documentan en [`.env.example`](.env.example); cópialo a `.env` y complétalo solo si quieres sobreescribir algún valor (por ejemplo, la contraseña de Grafana).

> Nunca subas tu archivo `.env` con valores reales al repositorio. Ver [SECURITY.md](SECURITY.md) y [`docs/conventions/secrets.md`](docs/conventions/secrets.md).

## Uso

### Acceso a los servicios

| Servicio            | URL                                              | Notas                                    |
| ------------------- | ------------------------------------------------ | ---------------------------------------- |
| App Demo (API)      | <http://localhost:5001/>                         | Endpoint principal                       |
| Métricas de la App  | <http://localhost:5001/metrics>                  | Formato Prometheus                       |
| Prometheus          | <http://localhost:9090/>                         | Consultas y targets                      |
| Grafana             | <http://localhost:3000/>                         | Usuario `admin` / contraseña `admin`     |
| Node Exporter       | <http://localhost:9100/metrics>                  | Métricas del host                        |

> En Grafana, cambia la contraseña por defecto en el primer login (o configúrala vía `.env`).

### Simular carga

Haz varias peticiones a la API demo y observa cómo evolucionan los gráficos de requests y latencia en Grafana:

```bash
for i in $(seq 1 50); do curl -s http://localhost:5001/ > /dev/null; done
```

### Detener el stack

```bash
docker compose down
```

## Arquitectura

Cada servicio corre como un contenedor. **Node Exporter** y **App Demo** exponen métricas que **Prometheus** recolecta periódicamente (scrape). **Grafana** se conecta a Prometheus para armar dashboards y alertas.

Detalle completo en [`docs/architecture/architecture.md`](docs/architecture/architecture.md).

### Estructura del Proyecto

```bash
monitoreo-lab/
├── docker-compose.yml        # Orquestación del stack
├── prometheus/
│   └── prometheus.yml        # Configuración de scrape
├── app-demo/
│   ├── app.py                # App Flask con métricas personalizadas
│   ├── requirements.txt      # Dependencias Python
│   └── Dockerfile            # Imagen de la app demo
└── docs/                     # Documentación del proyecto
```

## Stack Tecnológico

| Categoría         | Tecnología                        |
| ----------------- | --------------------------------- |
| Contenedores      | Docker + Docker Compose           |
| Recolección       | Prometheus                        |
| Visualización     | Grafana                           |
| Métricas del host | Node Exporter                     |
| App demo          | Python 3.11 + Flask               |
| Métricas de app   | `prometheus_client`               |

Inventario completo (con versiones y justificación) en [`docs/architecture/stack.md`](docs/architecture/stack.md).

## Uso de Prometheus

Prometheus recolecta métricas del sistema (Node Exporter) y de la app demo (Flask). Su interfaz web permite consultar, explorar y depurar métricas en <http://localhost:9090/>.

**Verificar los targets monitoreados:** menú _Status → Targets_. Debes ver `node_exporter` y `app-demo` con estado **UP**.

**Explorar métricas disponibles:**

- `app_requests_total` — número total de requests a la app demo.
- `app_request_latency_seconds_count` — conteo de mediciones de latencia.
- `node_cpu_seconds_total` — uso de CPU del host.

**Consultas PromQL de ejemplo:**

```promql
sum(rate(app_requests_total[1m]))                    # tasa de requests por minuto
avg_over_time(app_request_latency_seconds_sum[5m])   # latencia promedio (5 min)
```

Tras lanzar una consulta, usa la pestaña _Graph_ para ver la evolución de la métrica.

## Uso de Grafana

Grafana visualiza y analiza las métricas recolectadas por Prometheus. Accede en <http://localhost:3000/> (usuario `admin`, contraseña `admin` — te pedirá cambiarla).

**Configura Prometheus como fuente de datos:**

- Menú _Connections → Data sources → Add data source → Prometheus_.
- URL: `http://prometheus:9090`.
- _Save & Test_.

**Crea un dashboard:**

- _Dashboards → New → Add visualization_ y selecciona la fuente Prometheus.
- Escribe una métrica, por ejemplo `app_requests_total`, y ajusta el tipo de visualización.

**Importa dashboards pre-hechos (opcional):**

- _Dashboards → New → Import_ y usa el ID [**1860**](https://grafana.com/grafana/dashboards/1860-node-exporter-full/) para el dashboard "Node Exporter Full".

Más detalle en [`docs/conventions/observability.md`](docs/conventions/observability.md).

## Ejercicios Recomendados

- Cambia el código de la app para simular errores y observa el efecto en los gráficos.
- Crea una alerta en Grafana para detectar picos de requests o alta latencia.
- Agrega nuevos endpoints o métricas a la app demo.

## Troubleshooting

#### Un target aparece como `DOWN` en Prometheus

```bash
# Revisa que el contenedor esté arriba y saludable
docker ps
docker compose logs app-demo
```

#### El puerto ya está en uso al levantar el stack

```bash
# Identifica qué proceso ocupa el puerto (ej. 3000) y libéralo o cámbialo
lsof -i :3000
```

### Obtener ayuda

1. Revisa la [documentación](docs/README.md).
2. Busca en los [issues existentes](https://github.com/brayandiazc/monitoreo-lab/issues).
3. Abre un nuevo issue o escribe a <brayandiazc@gmail.com>.

## Roadmap

Visión y próximos pasos en [`docs/product/roadmap.md`](docs/product/roadmap.md).

## Documentación

Toda la documentación vive en [`docs/`](docs/README.md):

| Documento                                                                | Responde a                             |
| ------------------------------------------------------------------------ | -------------------------------------- |
| [`docs/architecture/architecture.md`](docs/architecture/architecture.md) | ¿Cómo está construido?                 |
| [`docs/architecture/stack.md`](docs/architecture/stack.md)               | ¿Con qué tecnologías?                  |
| [`docs/product/roadmap.md`](docs/product/roadmap.md)                     | ¿Hacia dónde va?                       |
| [`docs/decisions/`](docs/decisions/README.md)                            | ¿Por qué tomamos cada decisión?        |
| [`docs/conventions/`](docs/conventions/README.md)                        | ¿Cómo trabajamos en este repo?         |
| [`docs/glossary.md`](docs/glossary.md)                                   | ¿Qué significa cada término?           |

## Contribución

Lee la [Guía de Contribución](CONTRIBUTING.md) para conocer el flujo de trabajo (Git Flow), los estándares de código y el formato de commits (Conventional Commits).

## Soporte

¿Problemas o sugerencias? Abre un issue en [el repositorio](https://github.com/brayandiazc/monitoreo-lab/issues) o escribe a <brayandiazc@gmail.com>.

## Versionado

Usamos [Git](https://git-scm.com) para el control de versiones y seguimos [Semantic Versioning](https://semver.org/). Consulta las [etiquetas](https://github.com/brayandiazc/monitoreo-lab/tags) para ver las versiones disponibles y el [CHANGELOG](CHANGELOG.md).

## Autores

- **Brayan Diaz C** — _Trabajo inicial_ — [@brayandiazc](https://github.com/brayandiazc)

Consulta también la lista de [contribuidores](https://github.com/brayandiazc/monitoreo-lab/contributors).

## Licencia

Este proyecto está bajo la licencia [MIT](LICENSE).

## Apóyanos

Si este proyecto te resulta útil y quieres apoyar su desarrollo:

- [GitHub Sponsors](https://github.com/sponsors/brayandiazc)

## Agradecimientos

Gracias a quienes contribuyen a este proyecto. Si encuentras valor en él, puedes:

- Compartir el proyecto 📤
- Invitar un café ☕
- Abrir un issue o PR 🙌
- Dejar tu agradecimiento con un comentario 💬

---

⌨️ con ❤️ por [@brayandiazc](https://github.com/brayandiazc)
