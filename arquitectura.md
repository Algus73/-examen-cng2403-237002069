# Esquema de Arquitectura en Clúster Kubernetes

**Evaluación Práctica 3 - Caso de Trabajo: Plataforma de Análisis Comercial**  
* **Alumno:** Aldo Domínguez Contreras  
* **Matrícula:** 237002069  
* **Grupo:** 08AS  
* **Fecha:** 28/11/2026  

---

## 1. Topología del Clúster

El portal comercial se diseña para operar en una arquitectura de microservicios contenerizados dentro de un clúster de Kubernetes compuesto por:

1. **Plano de Control (Control Plane / Master Node):**
   * Gestiona el estado deseado, la monitorización y la programación del clúster (`kube-apiserver`, `etcd`, `kube-scheduler`, `kube-controller-manager`).
2. **Nodos de Trabajo (Worker Nodes):**
   * **Worker Node 01:** Nodo con capacidad de cómputo para alojar pods de aplicación.
   * **Worker Node 02:** Nodo redundante con capacidad de cómputo para garantizar alta disponibilidad.
3. **Cargas de Trabajo (Workload):**
   * **Deployment:** `portal-comercial-deployment` configurado con **3 réplicas** (`replicas: 3`) del contenedor ligero (`nginx:alpine`).
4. **Capa de Red (Service):**
   * **Service:** `portal-service` (tipo `LoadBalancer` o `NodePort`), que balancea el tráfico TCP entrante entre las 3 réplicas activas utilizando selectores de etiquetas (`app: portal-comercial`).

---

## 2. Diagrama Inicial: Distribución Normal (3 Réplicas)

Bajo condiciones normales, el planificador distribuye las réplicas en ambos nodos de trabajo para maximizar la tolerancia a fallos:

```
                            [ Tráfico de Clientes ]
                                       │
                                       ▼
                         ┌───────────────────────────┐
                         │   Service: portal-service │
                         │  (Distribución de Tráfico)│
                         └─────────────┬─────────────┘
                                       │
               ┌───────────────────────┴───────────────────────┐
               ▼                                               ▼
     ┌───────────────────┐                           ┌───────────────────┐
     │   Worker Node 01  │                           │   Worker Node 02  │
     │                   │                           │                   │
     │ ┌───────────────┐ │                           │ ┌───────────────┐ │
     │ │ Pod Réplica 1 │ │                           │ │ Pod Réplica 3 │ │
     │ └───────────────┘ │                           │ └───────────────┘ │
     │ ┌───────────────┐ │                           │                   │
     │ │ Pod Réplica 2 │ │                           │ [Capacidad Libre] │
     │ └───────────────┘ │                           │                   │
     └───────────────────┘                           └───────────────────┘
```

---

## 3. Resiliencia ante Fallos: Reubicación de Réplicas

### Escenario de Falla:
Si el **Worker Node 01** sufre una falla crítica de hardware o desconexión de red:
1. El plano de control detecta que el nodo pasa a estado `NotReady`.
2. Las réplicas 1 y 2 que residían en dicho nodo se marcan como inalcanzables / terminadas.
3. El `kube-controller-manager` detecta la discrepancia entre el estado deseado (3 réplicas) y el estado actual (1 réplica).
4. El `kube-scheduler` evalúa los nodos sanos disponibles y reubica automáticamente las 2 réplicas faltantes en el **Worker Node 02**, el cual cuenta con capacidad suficiente.

```
                            [ Tráfico de Clientes ]
                                       │
                                       ▼
                         ┌───────────────────────────┐
                         │   Service: portal-service │
                         └─────────────┬─────────────┘
                                       │
                         (Todo el tráfico se enruta
                          hacia los pods sanos)
                                       │
                                       ▼
     ┌───────────────────┐   ┌───────────────────────────────────────────┐
     │   Worker Node 01  │   │              Worker Node 02               │
     │  ═══════════════  │   │                                           │
     │    [ EN FALLA ]   │   │  ┌─────────────────────────────────────┐  │
     │    (Nodo Caído)   │   │  │ Pod Réplica 3 (Original activo)     │  │
     │                   │   │  └─────────────────────────────────────┘  │
     │                   │   │  ┌─────────────────────────────────────┐  │
     │                   │   │  │ Pod Réplica 1 (Reubicado por K8s)   │  │
     │                   │   │  └─────────────────────────────────────┘  │
     │                   │   │  ┌─────────────────────────────────────┐  │
     │                   │   │  │ Pod Réplica 2 (Reubicado por K8s)   │  │
     │                   │   │  └─────────────────────────────────────┘  │
     └───────────────────┘   └───────────────────────────────────────────┘
```

**Resultado:** Se restablece el 100% de la capacidad de servicio (3 réplicas operativas) sin intervención manual, preservando la continuidad del portal comercial.
