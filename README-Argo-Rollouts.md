# Taller Argo Rollouts con MiniCoreVendedores

Despliegue progresivo de la aplicación **MiniCoreVendedores** (Flask + SQLAlchemy) en Kubernetes con **Argo Rollouts**. Se usa un recurso `Rollout` en lugar de `Deployment` y se demuestran las estrategias Canary y Blue/Green, la promoción manual y el rollback.

## Las tres versiones de la aplicación

Cada versión es un commit con su etiqueta de Git y su propia imagen de contenedor.

| Versión | Etiqueta Git | Imagen | Qué cambia |
|---|---|---|---|
| v1 | `v1` | `minicore:v1` | App original, con `Dockerfile`, la versión visible en pantalla y la ruta `/salud` |
| v2 | `v2` (rama `main`) | `minicore:v2` | Banner de novedades y encabezado de tabla resaltado |
| v3 | `v3` (rama `v3-defectuosa`) | `minicore:v3` | Fallo simulado: la página devuelve error 500 de forma intermitente (50 %) |

La versión aparece al pie de la página (`Versión vN`), lo que permite medir qué versión responde cada petición.

## Entorno

Minikube (driver Docker), controlador Argo Rollouts en el namespace `argo-rollouts` y el plugin `kubectl argo rollouts`.

```powershell
kubectl create namespace argo-rollouts
kubectl apply -n argo-rollouts --server-side --force-conflicts -f https://github.com/argoproj/argo-rollouts/releases/latest/download/install.yaml
```

Las imágenes se construyen dentro de Minikube, sin registro externo. Se construye cada etiqueta:

```powershell
git checkout v1
minikube image build -t minicore:v1 .
git checkout v2
minikube image build -t minicore:v2 .
git checkout v3
minikube image build -t minicore:v3 .
git checkout main
```

## Condiciones del taller

| # | Condición | Cómo se cumple |
|---|---|---|
| 1 | Usar `Rollout` y no `Deployment` | `kind: Rollout` en [`k8s/canary/rollout.yml`](k8s/canary/rollout.yml) y [`k8s/bluegreen/rollout.yml`](k8s/bluegreen/rollout.yml) |
| 2 | Canary con incrementos de 20 % | `setWeight: 20, 40, 60, 80` (5 réplicas: cada 20 % es 1 Pod) |
| 3 | Pausas entre etapas | Un `pause` después de cada `setWeight` |
| 4 | Pausa que permita validar | Pausas de `60s` en 40 %, 60 % y 80 %, y pausa indefinida en 20 % |
| 5 | Imágenes diferenciadas v1 y v2 | `minicore:v1` y `minicore:v2` |
| 6 | Promoción manual | `pause: {}` al 20 % exige `kubectl argo rollouts promote`; en Blue/Green, `autoPromotionEnabled: false` |
| 7 | Rollback | `abort` y `undo` (canary) y `undo` (blue/green) |

## Parte 1: Canary

```yaml
steps:
  - setWeight: 20
  - pause: {}              # manual: espera a promote
  - setWeight: 40
  - pause: { duration: 60s }
  - setWeight: 60
  - pause: { duration: 60s }
  - setWeight: 80
  - pause: { duration: 60s }
```

```powershell
kubectl apply -f k8s/canary/
kubectl argo rollouts set image minicore-canary minicore=minicore:v2
kubectl argo rollouts get rollout minicore-canary
kubectl argo rollouts promote minicore-canary
```

1. **Pausa al 20 %:** 1 Pod con v2 y 4 con v1. De 60 peticiones, 46 respondieron v1 y 14 v2 (el Service reparte al azar, por eso es aproximado). Evidencia: [`01`](evidencias/01-canary-pausa-20.txt).
2. **Promoción manual:** tras `promote` avanza por 40 %, 60 % y 80 % con pausas de 60 s hasta el 100 % (unos 3 minutos). Las 40 peticiones finales respondieron v2. Evidencia: [`02`](evidencias/02-canary-promocion.txt).

### Rollback del canary

Se lanza la v3 (con el fallo simulado). Se pausa al 20 % y, de 100 peticiones, 19 llegaron a v3 y **11 fallaron**. Evidencia: [`03`](evidencias/03-canary-version-mala.txt).

```powershell
kubectl argo rollouts set image minicore-canary minicore=minicore:v3
kubectl argo rollouts abort minicore-canary   # el tráfico vuelve 100 % a la versión estable
kubectl argo rollouts undo minicore-canary    # la configuración vuelve a la revisión anterior
```

Tras `abort`, las 60 peticiones fueron v2 sin errores y el Rollout quedó `Degraded` (`RolloutAborted`). Tras `undo` vuelve a `Healthy`. Evidencia: [`04`](evidencias/04-canary-rollback.txt).

## Parte 2: Blue/Green

Dos conjuntos completos de Pods. El Service `minicore-active` atiende a los usuarios y `minicore-preview` apunta a la versión nueva para validarla. Con `autoPromotionEnabled: false` el cambio no ocurre hasta ejecutar `promote`.

```powershell
kubectl apply -f k8s/bluegreen/
kubectl argo rollouts set image minicore-bluegreen minicore=minicore:v2
kubectl argo rollouts promote minicore-bluegreen
kubectl argo rollouts undo minicore-bluegreen     # rollback
```

| Paso | Service `active` | Service `preview` |
|---|---|---|
| v2 lanzada, sin promover | 30 × v1 | 30 × v2 |
| Después de `promote` | 30 × v2 | |
| Después de `undo` (rollback) | 30 × v1 | |

Evidencias: [`05`](evidencias/05-bluegreen-preview.txt) y [`06`](evidencias/06-bluegreen-promocion-rollback.txt).

## Limpieza

```powershell
kubectl delete -f k8s/canary/ -f k8s/bluegreen/
kubectl delete namespace argo-rollouts
minikube stop
```
