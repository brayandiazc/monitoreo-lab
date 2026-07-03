# Convenciones de secretos y credenciales

> Cómo gestionamos secretos en Monitoreo-Lab.
> **Última actualización**: 2026-07-02

## Filosofía

- Los secretos **nunca** se commitean en texto plano.
- Separación clara entre **configuración** (no sensible) y **secretos** (sensible).

## Dónde vive cada cosa

| Tipo                          | Dónde                                         |
| ----------------------------- | --------------------------------------------- |
| Credenciales de Grafana       | Archivo `.env` local (nunca versionado)       |
| Variables del stack           | Variables de entorno leídas por Compose       |
| Secretos de CI/CD             | Secrets del proveedor (GitHub Actions)        |

## Reglas

- El archivo `.env` está en `.gitignore`; solo se versiona `.env.example` (sin valores reales).
- Las credenciales de Grafana se inyectan vía `GRAFANA_ADMIN_USER` / `GRAFANA_ADMIN_PASSWORD`; no se hardcodean en `docker-compose.yml`.
- Cambia la contraseña por defecto (`admin`) antes de cualquier uso no local.
- Comparte secretos con nuevos colaboradores **fuera de banda** (nunca por git, email plano ni chat público).
- Rota credenciales periódicamente (sugerido cada 90 días) y de inmediato ante sospecha de fuga.
- Si un secreto se commitea por error: **rota el secreto primero**, luego limpia la historia.

## Ejemplos

```bash
# Copiar la plantilla de variables
cp .env.example .env
# Completar valores reales (que nunca se suben)
# GRAFANA_ADMIN_PASSWORD=una-contraseña-fuerte
```

## Referencias

- [SECURITY.md](../../SECURITY.md) — política de seguridad.
- [Grafana — configuración por variables de entorno](https://grafana.com/docs/grafana/latest/setup-grafana/configure-grafana/#override-configuration-with-environment-variables)
