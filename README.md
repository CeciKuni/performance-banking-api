# 🧪 Proyecto de Performance Testing – API Bancaria

## 📌 Descripción

Este proyecto simula una API bancaria simple y evalúa su comportamiento bajo diferentes niveles de carga utilizando **Locust**.

La API incluye:

* Autenticación (`/login`)
* Consulta de cuentas (`/accounts`)
* Transferencias (`/transfer`)

Se incorporó latencia artificial para simular tiempos reales de respuesta (por ejemplo, acceso a base de datos o servicios externos).

---

## 🧱 Tecnologías

* **FastAPI** – implementación de la API
* **Python** – scripting
* **Locust** – pruebas de performance
* **CSV** – datos de prueba

---

## 🚀 Cómo ejecutar

### 1. Levantar la API

```bash
uvicorn api.app:app
```

### 2. Ejecutar Locust

```bash
locust -f tests/locustfile.py
```

Abrir en el navegador:

```
http://localhost:8089
```

---

## 🧪 Escenarios de prueba

Se realizaron tres tipos de pruebas:

### 🟢 1. Smoke Test

* Usuarios: 5
* Ramp-up: 1 usuario/segundo
* Duración: 1 minuto

👉 Objetivo: validar que el sistema funcione correctamente con baja carga

---

### 🔵 2. Load Test

* Usuarios: 20
* Ramp-up: 3 usuarios/segundo
* Duración: 3 minutos

👉 Objetivo: evaluar el comportamiento bajo carga esperada

---

### 🔴 3. Stress Test

* Usuarios: 50
* Ramp-up: 10 usuarios/segundo
* Duración: 2 minutos

👉 Objetivo: identificar el comportamiento bajo alta carga

---

## 📊 Comparación de resultados

| Prueba | Usuarios | RPS   | Promedio (ms) | p95 (ms) | Errores |
| ------ | -------- | ----- | ------------- | -------- | ------- |
| Smoke  | 5        | ~1.7  | ~285          | ~430     | ~21%    |
| Load   | 20       | ~7.4  | ~282          | ~460     | ~31%    |
| Stress | 50       | ~19.5 | ~281          | ~460     | ~32%    |

---

## 🧠 Análisis

### ✔ Performance

* Los tiempos de respuesta se mantuvieron estables en todas las pruebas
* El p95 se mantuvo por debajo de ~500 ms
* El throughput (RPS) aumentó con la carga

---

### ✔ Estabilidad

* No se detectaron errores 500 ni caídas del sistema
* La API manejó correctamente múltiples usuarios concurrentes

---

### ⚠️ Errores

El porcentaje de errores aumentó con la carga, principalmente debido a:

* Fondos insuficientes
* Operaciones inválidas
* Errores de autenticación

👉 Estos errores son **esperados por lógica de negocio**, no fallas del sistema

---

## 📈 Observaciones clave

* El sistema escala correctamente con el aumento de usuarios
* No se observó degradación de performance con el tiempo
* Los tiempos de respuesta fueron consistentes

---

## 🗂️ Reportes

Los resultados detallados se encuentran en:

```
/reports
```

Incluyen:

* métricas de tiempos
* RPS
* porcentaje de errores
* gráficos de comportamiento

---

## 💬 Conclusión

El sistema demuestra:

* estabilidad bajo carga
* tiempos de respuesta consistentes
* correcto manejo de errores de negocio

Este proyecto representa un escenario realista de pruebas de performance sobre una API.

---

## 🧠 Aprendizajes

* El p95 es más representativo que el promedio
* No todos los errores indican fallas del sistema
* El patrón de carga influye en el comportamiento

---

## ✨ Mejoras futuras

* Integrar base de datos real
* Simular operaciones I/O reales
* Implementar autenticación con headers (Bearer Token)
* Integrar monitoreo (Grafana / Prometheus)

---
