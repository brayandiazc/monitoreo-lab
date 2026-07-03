# Convenciones de testing

> Cómo validamos que el stack de Monitoreo-Lab funciona.
> **Última actualización**: 2026-07-02

## Enfoque

Monitoreo-Lab es un laboratorio de infraestructura: no hay una suite de tests
unitarios formal. La validación se hace por **smoke tests** manuales sobre el
stack levantado. Si en el futuro la app demo crece, se añadirán tests unitarios
(sugerido `pytest`).

## Checklist de smoke test

Tras `docker compose up --build -d`, verifica:

- [ ] Los cuatro contenedores están **UP** (`docker ps`).
- [ ] La app demo responde: `curl http://localhost:5001/`.
- [ ] La app expone métricas: `curl http://localhost:5001/metrics`.
- [ ] Node Exporter expone métricas: `curl http://localhost:9100/metrics`.
- [ ] Prometheus responde en <http://localhost:9090/>.
- [ ] En _Status → Targets_, `node_exporter` y `app-demo` están **UP**.
- [ ] Grafana carga en <http://localhost:3000/> y permite iniciar sesión.

## Reglas

- Cada cambio en el stack debe dejar el smoke test en verde antes del merge.
- Prefiere verificaciones deterministas (endpoint responde / target UP) sobre inspección visual.
- Si añades un target o una métrica, actualiza este checklist.

## Comandos útiles

```bash
# Smoke test rápido de endpoints
curl -sf http://localhost:5001/          && echo "app OK"
curl -sf http://localhost:5001/metrics   && echo "metrics OK"
curl -sf http://localhost:9090/-/healthy && echo "prometheus OK"

# Estado de los targets
curl -s http://localhost:9090/api/v1/targets | grep -o '"health":"[a-z]*"'
```

## Referencias

- [`observability.md`](observability.md) — qué métricas y targets validar.
- [`deploy.md`](deploy.md) — cómo levantar el stack.
