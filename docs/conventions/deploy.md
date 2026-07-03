# Convenciones de despliegue

> Operación del stack de Monitoreo-Lab. Fuente de verdad de cómo se levanta, se
> detiene y se opera el laboratorio.
> **Última actualización**: 2026-07-02

## Stack de infraestructura

- **Cómputo**: local, vía Docker.
- **Orquestación**: Docker Compose (`docker-compose.yml`).
- **CI/CD**: GitHub Actions (esqueleto de ejemplo en `.github/workflows/`).

## Ambientes

Monitoreo-Lab es un **laboratorio local**. No hay ambientes de staging ni
producción gestionados.

| Ambiente | Cómo se levanta                   | Rama   |
| -------- | --------------------------------- | ------ |
| Local    | `docker compose up --build -d`    | `main` |

## Reglas

- Todo el stack se levanta y se opera con Docker Compose.
- Las credenciales y valores configurables se gestionan según [`secrets.md`](secrets.md) (vía `.env`).
- Verifica que todos los contenedores queden **UP** y los targets en Prometheus también.
- Cada cambio debe dejar el stack levantable desde cero (`docker compose up --build`).

## Procedimiento

```bash
# 1. Levantar el stack
docker compose up --build -d

# 2. Verificar contenedores
docker ps

# 3. Verificar targets en Prometheus
curl -s http://localhost:9090/api/v1/targets | grep -o '"health":"[a-z]*"'
```

## Detener y limpiar

```bash
# Detener manteniendo datos
docker compose down

# Detener y eliminar volúmenes (borra datos persistidos)
docker compose down -v
```

## Logs y diagnóstico

```bash
docker compose logs -f            # todos los servicios
docker compose logs -f app-demo   # un servicio concreto
```

## Referencias

- [Documentación de Docker Compose](https://docs.docker.com/compose/)
- [`observability.md`](observability.md) — qué monitorear tras cada cambio.
