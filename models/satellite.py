# models/satellite.py
class Satellite:
    def __init__(self, satellite_id: str, battery: int, signal_strength: int):
        self.satellite_id = satellite_id
        self.battery = max(0, min(100, battery))  # Validación atómica
        self.signal_strength = max(0, min(100, signal_strength))
        self.latitude = 0.0
        self.longitude = 0.0

    def update_position(self, lat: float, lon: float):
        # Validaciones de coordenadas si es necesario
        self.latitude = lat
        self.longitude = lon