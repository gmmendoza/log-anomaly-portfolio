# 🛡️ Log Sentinel: Detector de Anomalías en Tiempo Real

Un sistema robusto de análisis de logs y detección de anomalías en tiempo real, construido para demostrar habilidades avanzadas en administración de sistemas, programación concurrente y análisis de datos.

## 📌 Resumen del Proyecto
**Log Sentinel** está diseñado para monitorear logs de servidor (`server.log`) en tiempo real, analizando flujos de datos entrantes para detectar fallas críticas. Utiliza un algoritmo de "ventana de tiempo" (*sliding-window*) para identificar ráfagas de errores HTTP 500, alertando inmediatamente a los administradores antes de que los sistemas colapsen.

El proyecto se divide en un eficiente **Motor Backend en Python** que procesa archivos mediante múltiples hilos y expresiones regulares (Regex), y un **Dashboard Web (Glassmorphism)** que visualiza el estado del servidor en vivo.

## 🚀 Características Principales
- **Procesamiento Concurrente**: Emplea `threading` en Python para generar logs simulados y analizarlos simultáneamente en tiempo real sin bloqueos.
- **I/O Eficiente (Tail-F)**: Lee continuamente las nuevas adiciones al archivo sin cargar todo el documento en memoria.
- **Análisis con Regex**: Transforma logs de texto desestructurado en datos estructurados (Marca de tiempo, Severidad, Mensaje) usando el módulo `re`.
- **Algoritmo Sliding Window**: Detecta anomalías basadas en eventos limitados por tiempo (ej. > 3 errores en una ventana de 60 segundos) usando `collections.deque`.
- **Dashboard Web en Tiempo Real**: Una interfaz moderna construida con HTML/CSS/JS y servida vía Flask, mostrando feeds de terminal en vivo y alertas críticas.

## 🛠️ Stack Tecnológico
- **Core Backend**: Python 3.x
- **Servidor Web**: Flask
- **Frontend**: HTML5, Vanilla JavaScript, CSS3 (Glassmorphism & Flexbox/Grid)

## ⚙️ Cómo Ejecutar Localmente

### 1. Requisitos
Asegúrate de tener Python instalado. Necesitas `flask` para ejecutar el dashboard.
```bash
pip install flask
```

### 2. Iniciar el Sistema
Navega a la carpeta del proyecto e inicia la aplicación:
```bash
python app.py
```

### 3. Ver el Dashboard
Abre tu navegador web y entra a:
[http://localhost:5000](http://localhost:5000)

*El dashboard se actualizará automáticamente cada segundo, mostrando nuevos logs y disparando alertas visuales cuando el backend simule una anomalía en el servidor.*

## 🧠 Arquitectura Técnica
1. **log_engine.py**: 
   - `_generator_thread`: Simula un entorno de servidor volátil.
   - `_reader_thread`: Analiza el archivo de log en tiempo real.
   - `_check_anomalies`: Implementa la lógica de la ventana de tiempo.
2. **app.py**: Una envoltura ligera en Flask que expone el estado en tiempo real del motor a través de una API JSON (`/api/stats`).
3. **static/js/main.js**: Realiza consultas (polling) asíncronas a la API y actualiza dinámicamente el DOM.

## 🤝 Contacto
Creado para demostrar el análisis de logs de alto rendimiento y la visualización web moderna.
