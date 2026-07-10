# utils/simulator.py
import time
import random
from PyQt6.QtCore import QThread, pyqtSignal


class TelemetrySimulator(QThread):
    # Definimos una señal nativa de PyQt para comunicación de alta velocidad ("Speed of Light")
    telemetry_signal = pyqtSignal(dict)

    def __init__(self):
        super().__init__()
        self.running = True

    def run(self):
        sat_ids = ["SAT-01", "SAT-02"]
        lat_base, lon_base = 19.4326, -99.1332  # Coordenadas de referencia

        while self.running:
            time.sleep(1.5)  # Pulso cada 1.5 segundos

            sat_id = random.choice(sat_ids)

            # Inyección aleatoria de datos corruptos para forzar el disparador de estabilidad atómica
            is_corrupt = random.random() < 0.1  # 10% de probabilidad de error

            telemetry_packet = {
                "satellite_id": sat_id,
                "battery": -10 if is_corrupt else random.randint(40, 100),
                "signal_strength": random.randint(20, 100),
                "lat": lat_base + random.uniform(-1.0, 1.0),
                "lon": lon_base + random.uniform(-1.0, 1.0)
            }

            # Emitimos la señal nativa de PyQt
            self.telemetry_signal.emit(telemetry_packet)

    def stop(self):
        self.running = False
        self.wait()