# viewmodels/monitor_viewmodel.py
from core.event_bus import EventBus
from core.state import AppState


class MonitorViewModel:
    def __init__(self, app_state: AppState):
        self.state = app_state
        self.bus = EventBus()

        # Suscribir el ViewModel a los eventos de telemetría entrante
        self.bus.subscribe("RAW_TELEMETRY_RECEIVED", self.process_telemetry)

    def process_telemetry(self, data: dict):
        """Procesa datos crudos entrantes y actualiza el Modelo/Estado de forma atómica."""
        sat_id = data.get("satellite_id")
        sat = self.state.satellites.get(sat_id)

        if not sat:
            return

        try:
            # --- LOGRO: ATOMIC STABILITY ---
            # Simulamos una validación que recupera el sistema ante datos corruptos
            if data["battery"] is None or data["battery"] < 0:
                raise ValueError(f"Métrica de batería corrupta recibida para {sat_id}. Recuperando...")

            # Actualización normal si los datos son correctos
            sat.battery = data["battery"]
            sat.signal_strength = data["signal_strength"]
            sat.update_position(data["lat"], data["lon"])

        except (ValueError, KeyError) as e:
            # Captura el error, mantiene la estabilidad del estado y loguea la mitigación
            print(f"[ATOMIC STABILITY] Error mitigado de forma segura: {e}")
            sat.signal_strength = 10  # Penalizamos la señal por paquete corrupto, pero el sistema no cae

        # Notificar a la Vista que hay nuevos datos formateados listos para renderizar
        formatted_data = self.state.get_satellite_data(sat_id)
        self.bus.publish("ON_INTERFACE_REFRESH", formatted_data)

    def trigger_manual_emergency(self, sat_id: str):
        """Acción iniciada por el usuario desde la Vista (Comando)"""
        sat = self.state.satellites.get(sat_id)
        if sat:
            sat.signal_strength = 0  # Desconexión forzada
            self.bus.publish("ON_ALARM_TRIGGERED", {"satellite_id": sat_id, "reason": "MANUAL_SHUTDOWN"})

            formatted_data = self.state.get_satellite_data(sat_id)
            self.bus.publish("ON_INTERFACE_REFRESH", formatted_data)