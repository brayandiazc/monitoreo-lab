# Workflows de CI/CD

Esta carpeta contiene los workflows de [GitHub Actions](https://docs.github.com/actions)
del proyecto.

## Workflows incluidos

| Workflow                 | Propósito                                                        |
| ------------------------ | --------------------------------------------------------------- |
| [`ci.yml`](ci.yml)       | Valida `docker-compose.yml` y construye la imagen de la app demo en cada push/PR. |

## Workflows recomendados (opcionales)

| Workflow                    | Propósito                                      |
| --------------------------- | ---------------------------------------------- |
| `labeler.yml`               | Auto-etiquetado de PRs (usa `../labeler.yml`). |
| `dependabot-auto-merge.yml` | Auto-merge de PRs de Dependabot (parches).     |

## Secrets

Define en **Settings → Secrets and variables → Actions** los secretos que
necesiten tus workflows. Ver
[`../../docs/conventions/secrets.md`](../../docs/conventions/secrets.md).
