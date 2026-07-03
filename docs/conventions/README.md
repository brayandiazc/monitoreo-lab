# Convenciones

Esta carpeta documenta **cómo trabajamos** en Monitoreo-Lab: reglas y estándares
transversales que aplican al día a día, independientes de cualquier feature
concreta.

> Diferencia con `docs/architecture/`: aquí van las **reglas** ("cómo
> instrumentamos métricas"); en `architecture/` va **este** proyecto en concreto
> ("cuál es nuestra topología de contenedores").

## Convenciones incluidas

| Convención                                 | Tema                                     |
| ------------------------------------------ | ---------------------------------------- |
| [observability.md](observability.md)       | Métricas, dashboards y alertas           |
| [deploy.md](deploy.md)                      | Operación del stack (Docker Compose)     |
| [quality-tooling.md](quality-tooling.md)   | Linters, formato y git hooks             |
| [secrets.md](secrets.md)                    | Manejo de secretos y credenciales        |
| [testing.md](testing.md)                    | Estrategia de validación (smoke tests)   |

## Agregar una convención

Copia [`_template.md`](_template.md), renómbralo en `kebab-case` y documenta el
nuevo tema. Añádelo a la tabla de arriba.

## Convenciones adicionales opcionales

No se incluyen por defecto; créalas con `_template.md` si el proyecto las necesita.

- Logs centralizados (p. ej. Loki), trazas distribuidas, gestión de Alertmanager,
  aprovisionamiento de dashboards, volúmenes persistentes.

> Ver [`TEMPLATE-USAGE.md`](https://github.com/brayandiazc/project-starter-template-es/blob/main/TEMPLATE-USAGE.md)
> de la plantilla base para la guía completa de adaptación.
