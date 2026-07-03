# Convenciones de calidad y tooling

> Linters, formato, análisis estático y git hooks de Monitoreo-Lab.
> **Última actualización**: 2026-07-02

## Stack

- **Formato Markdown**: Prettier (vía `npx`, script `.github/scripts/format-markdown.sh`).
- **Estilo transversal**: [`.editorconfig`](../../.editorconfig).
- **Linter de Python** (sugerido): `ruff` o `flake8` para la app demo.
- **Linter de Dockerfile** (sugerido): `hadolint`.
- **Auditoría de dependencias**: `pip-audit` (Python), Dependabot (imágenes y actions).

## Git hooks

Estrategia sugerida: hooks baratos y rápidos en `pre-commit`, los más costosos en
`pre-push`. CI ejecuta todo de nuevo en el servidor.

### pre-commit (en cada commit)

- Formato automático de Markdown.
- Verificación de trailing whitespace, fin de archivo y conflictos sin resolver.
- Validación de sintaxis de `docker-compose.yml` (`docker compose config -q`).

### pre-push (al subir)

- Linter completo de Python (si aplica).
- Build de la imagen de la app demo.

## Reglas

- El Markdown debe pasar el formateo antes del merge.
- `docker-compose.yml` y `prometheus/prometheus.yml` deben ser válidos.
- Los checks de calidad son **bloqueantes** en CI.

## Comandos útiles

```bash
# Formatear Markdown
bash .github/scripts/format-markdown.sh

# Validar la sintaxis de Docker Compose
docker compose config -q

# Construir la imagen de la app demo
docker compose build app-demo
```

## Referencias

- [Prettier](https://prettier.io/)
- [hadolint](https://github.com/hadolint/hadolint)
- [ruff](https://docs.astral.sh/ruff/)
