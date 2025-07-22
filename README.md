# 📊 Monitoreo-Lab: Demo de Monitoreo Moderno con Docker, Prometheus y Grafana

Proyecto práctico para aprender **monitoreo continuo** de sistemas y aplicaciones usando contenedores Docker, Prometheus, Grafana y una app Python con métricas personalizadas. Ideal para clases de DevOps, laboratorios y autoformación.

## 🖼️ Vista Previa

| Grafana Dashboard                     | App Demo Python                   |
| ------------------------------------- | --------------------------------- |
| ![grafana](img/grafana-dashboard.png) | ![api](img/app-demo-endpoint.png) |

## ⚙️ Requisitos

- **Docker** y **Docker Compose** instalados
- RAM mínima: 2 GB libres
- Sistema operativo: Linux, MacOS o Windows (con WSL2)

## 🚀 Instalación y Ejecución

**Clona el repo y entra a la carpeta:**

```bash
git clone https://github.com/usuario/monitoreo-lab.git
cd monitoreo-lab
```

**Lanza todos los servicios:**

```bash
docker compose up --build -d
```

**Verifica los contenedores:**

```bash
docker ps
```

Debes ver: `prometheus`, `grafana`, `node_exporter`, `app-demo`

## 🌐 Acceso a los servicios

- **App Demo (API):** [http://localhost:5001/](http://localhost:5001/)
- **Métricas de la App:** [http://localhost:5001/metrics](http://localhost:5001/metrics)
- **Prometheus:** [http://localhost:9090/](http://localhost:9090/)
- **Grafana:** [http://localhost:3000/](http://localhost:3000/)
- **Usuario:** `admin` — Contraseña: `admin` (cambiar al primer login)

## 🧩 ¿Qué contiene este stack?

- **Prometheus:** Recolecta métricas del sistema y la app.
- **Grafana:** Visualización en dashboards.
- **Node Exporter:** Métricas del servidor/host.
- **App Demo:** API Python (Flask) que expone métricas Prometheus customizadas.

## ⚡ Guía rápida de uso

**Prueba la app:**

- Abre [http://localhost:5001/](http://localhost:5001/) y [http://localhost:5001/metrics](http://localhost:5001/metrics)

**Prometheus:**

- Ingresa a "Status > Targets" y verifica que `node_exporter` y `app-demo` estén **UP**.

**Grafana:**

- Accede y configura un "Data Source" de tipo Prometheus (`http://prometheus:9090`)
- Crea un dashboard con métricas como `app_requests_total` y/o importa un dashboard pre-hecho.

**Simula carga:**

- Haz varias peticiones a la API demo y observa los gráficos de requests y latencia en Grafana.

## 🛠️ Estructura del Proyecto

```bash
monitoreo-lab/
├── docker-compose.yml
├── prometheus/
│   └── prometheus.yml
├── app-demo/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
```

## 💡 ¿Cómo funciona?

- Cada servicio se levanta como contenedor.
- **Node Exporter** y **App Demo** exponen métricas que Prometheus recoge periódicamente.
- Grafana se conecta a Prometheus y te permite armar dashboards y alertas.

## 🧪 Ejercicios recomendados

- Cambia el código de la app para simular errores y observa el efecto en los gráficos.
- Crea una alerta en Grafana para detectar picos de requests o alta latencia.
- Agrega nuevos endpoints o métricas a la app demo.

## 📈 Uso de Prometheus

Prometheus es la herramienta encargada de recolectar métricas tanto del sistema (Node Exporter) como de la aplicación demo (Flask).
Puedes usar su interfaz web para consultar, explorar y depurar métricas.

### Acceso a Prometheus

- [http://localhost:9090/](http://localhost:9090/)

### ¿Qué puedes hacer desde la interfaz?

**Verificar los "targets" monitoreados:**

- Menú “Status” > “Targets”
- Debes ver ambos servicios (`node_exporter`, `app-demo`) con estado **UP**.

**Explorar métricas disponibles:**

- En la barra de búsqueda superior, puedes escribir nombres de métricas como:
  - `app_requests_total` (número total de requests a la app demo)
  - `app_request_latency_seconds_count` (conteo de mediciones de latencia)
  - `node_cpu_seconds_total` (uso de CPU del host)

**Hacer consultas PromQL:**

- Ejemplo:
  - `sum(rate(app_requests_total[1m]))` — muestra la tasa de requests por minuto.
  - `avg_over_time(app_request_latency_seconds_sum[5m])` — latencia promedio en los últimos 5 minutos.

**Visualizar gráficos rápidos:**

- Tras lanzar una consulta, haz click en “Graph” para ver la evolución de la métrica.

## 📊 Uso de Grafana

Grafana permite visualizar, analizar y crear dashboards con las métricas recolectadas por Prometheus.
Es la interfaz principal para la observabilidad moderna.

### Acceso

- [http://localhost:3000/](http://localhost:3000/)
- **Usuario:** `admin` — Contraseña: `admin` (te pedirá cambiarla)

### Primeros pasos

**Configura Prometheus como fuente de datos:**

- Menú izquierdo (⚙️) > Data Sources > Add data source > Selecciona “Prometheus”
- URL: `http://prometheus:9090`
- Guarda y prueba conexión (“Save & Test”)

**Crea un dashboard:**

- Menú izquierdo (+) > Dashboard > Add new panel
- En “Query”, selecciona la fuente de datos Prometheus
- Escribe el nombre de la métrica, por ejemplo: `app_requests_total`
- Ajusta el tipo de visualización (gráfico de líneas, barras, etc.)
- Guarda el panel y repite para otras métricas interesantes (`app_request_latency_seconds_count`, `node_cpu_seconds_total`, etc.)

**Importa dashboards pre-hechos (opcional):**

- Menú izquierdo (+) > Import
- Usa el ID [**1860**](https://grafana.com/grafana/dashboards/1860-node-exporter-full/) para importar el dashboard “Node Exporter Full” y visualizar métricas del sistema.

### Tips útiles

- Puedes crear alertas en los paneles de Grafana (requiere configuración extra si quieres enviar emails, Slack, etc.).
- Personaliza los dashboards según los KPIs que quieras observar.
- Comparte dashboards con tu equipo exportando o generando links públicos.

## 📄 Licencia

MIT — ver [LICENSE](LICENSE.md)

⌨️ con ❤️ por [Brayan Diaz C](https://github.com/brayandiazc)
