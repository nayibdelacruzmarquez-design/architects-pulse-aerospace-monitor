# core/state.py
from models.satellite import Satellite

class AppState:
    def __init__(self):
        # Estado inicial centralizado
        self.satellites = {
            "SAT-01": Satellite("SAT-01", battery=100, signal_strength=95),
            "SAT-02": Satellite("SAT-02", battery=85, signal_strength=80)
        }
        self.station_status = "ONLINE"

    def get_satellite_data(self, satellite_id: str) -> dict:
        sat = self.satellites.get(satellite_id)
        if sat:
            return {
                "id": sat.satellite_id,
                "battery": sat.battery,
                "signal": sat.signal_strength,
                "lat": sat.latitude,
                "lon": sat.longitude
            }
        return {}