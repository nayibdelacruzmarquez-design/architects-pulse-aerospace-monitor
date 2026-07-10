# Operación: "The Architect’s Pulse" - Sistema de Monitoreo Aeroespacial Reactivo

Este sistema representa la implementación de una estación terrestre para el monitoreo de satélites en tiempo real. Diseñado bajo un enfoque estrictamente desacoplado, el proyecto utiliza el patrón arquitectural **MVVM (Model-View-ViewModel)** y una comunicación basada en eventos mediante un **Event Bus (Mediator)** para garantizar la integridad atómica de los datos y la fluidez de la interfaz de usuario.

---

## Stack Tecnológico y Decisiones de Diseño

* **Lenguaje Base:** Python 3.10+
* **Interfaz Gráfica (GUI):** PyQt6 (Elegido por su robustez, bucle de eventos nativo y gestión eficiente de hilos).
* **Concurrencia:** Hilos independientes (`QThread`) para el procesamiento y simulación de telemetría sin bloquear el bucle principal de la interfaz (*Main Loop*).
* **Arquitectura:** MVVM agnóstico. El modelo y el estado son clases puras de Python independientes de cualquier biblioteca de presentación.

---

## Logros Avanzados Implementados (Easter Eggs)

### 1. The Ghost in the Machine (+15 XP)
El sistema integra una bitácora centralizada en el `EventBus`. Cada evento disparado, mutación de estado o interacción de usuario genera un rastro legible e inmediato en la consola de depuración en tiempo real.

### 2. Speed of Light (+20 XP)
La comunicación entre el simulador asíncrono en segundo plano y el ViewModel se gestiona a través del mecanismo nativo de *Slots y Signals* de PyQt. Esto permite tasas de refresco con latencia imperceptible y un renderizado limpio a 60 FPS.

### 3. Atomic Stability (+25 XP)
El motor de estado cuenta con un sistema de resiliencia ante datos corruptos. Si el flujo de telemetría inyecta valores anómalos o negativos, el `MonitorViewModel` mitiga el error de forma segura, registra el incidente y estabiliza el entorno sin interrumpir la ejecución ni provocar una caída del sistema (*crash*).

---

## Instrucciones de Instalación y Ejecución

Sigue estos pasos para configurar y desplegar la Estación Terrestre en tu entorno de desarrollo local:

### 1. Clonar el Repositorio
```bash
git clone [https://github.com/TU_USUARIO/TheArchitectsPulse.git](https://github.com/TU_USUARIO/TheArchitectsPulse.git)
cd TheArchitectsPulse
```
### 2. crear y activar entorno virtual
```bash
# Creación del entorno
python -m venv venv

# Activación en Windows (Símbolo del sistema)
venv\Scripts\activate

# Activación en Linux/macOS
source venv/bin/activate
```
### 3. Instalar dependencias 
```bash
pip install -r requirements.txt
```
### Ejecutar python
```bash
python main.py
```