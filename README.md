# Examen Práctico 3 - Plataforma de Análisis Comercial

* **Institución:** Instituto Tecnológico Superior de Xalapa (ITSX)  
* **Carrera:** Ingeniería en Sistemas Computacionales  
* **Estudiante:** Aldo Domínguez Contreras  
* **Matrícula:** 237002069  
* **Grupo:** 08AS  
* **Fecha:** 28/11/2026  

---

## 1. Descripción del Proyecto
Este repositorio alberga la solución integral para el despliegue del portal web de análisis comercial contenerizado con Nginx, el diseño de la arquitectura para clústeres distribuidos en Kubernetes, la limpieza y exploración de datos de demanda comercial y el entrenamiento automatizado de modelos supervisados de Machine Learning.

---

## 2. Contenido del Repositorio
* `index.html`: Portal web comercial con tres tarjetas de indicadores clave (KPIs).
* `Dockerfile`: Especificación para construir la imagen del portal sobre `nginx:alpine`.
* `arquitectura.md`: Esquema arquitectónico del despliegue en clúster y recuperación automática ante fallos de nodo.
* `ventas_original.csv`: Conjunto de datos crudo de observaciones comerciales.
* `ventas_limpias.csv`: Datos depurados sin duplicados, sin nulos y con nombres normalizados.
* `procesar_reporte.py`: Script para depuración de datos, cálculo de métricas y renderizado de gráficas.
* `reporte.png`: Reporte visual exportado con métricas de ventas y comparativa de demanda.
* `modelo.ipynb`: Cuaderno Jupyter con flujo de Machine Learning, partición estratificada y selección de modelo mediante validación cruzada.

---

## 3. Instrucciones de Ejecución

### A. Despliegue del Portal Web con Docker
1. **Construir la imagen personalizada:**
   ```bash
   docker build -t portal-comercial:237002069 .
   ```

2. **Ejecutar dos contenedores en puertos independientes:**
   ```bash
   docker run -d --name portal-web-01 -p 8081:80 portal-comercial:237002069
   docker run -d --name portal-web-02 -p 8082:80 portal-comercial:237002069
   ```

3. **Verificar el acceso en el navegador:**
   * Contenedor 1: [http://localhost:8081](http://localhost:8081)
   * Contenedor 2: [http://localhost:8082](http://localhost:8082)

4. **Prueba de resiliencia básica:**
   ```bash
   docker stop portal-web-01
   docker ps  # portal-web-02 continúa brindando servicio
   docker start portal-web-01
   ```

### B. Análisis de Datos y Generación de Reporte
```bash
python procesar_reporte.py
```

### C. Ejecución del Modelo de Clasificación
Abrir y ejecutar todas las celdas de `modelo.ipynb` en Jupyter Notebook, JupyterLab o Google Colab.
