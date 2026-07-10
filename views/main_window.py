# views/main_window.py
from PyQt6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QTextEdit
from PyQt6.QtCore import pyqtSlot
from core.event_bus import EventBus
from viewmodels.monitor_viewmodel import MonitorViewModel


class MainWindow(QMainWindow):
    def __init__(self, viewmodel: MonitorViewModel):
        super().__init__()
        self.viewmodel = viewmodel
        self.bus = EventBus()

        self.setWindowTitle("Operación: The Architect's Pulse - Estación Terrestre")
        self.resize(700, 450)

        # Configuración del Layout de la UI
        self.init_ui()

        # Suscribir la vista a los eventos del sistema
        self.bus.subscribe("ON_INTERFACE_REFRESH", self.update_display)
        self.bus.subscribe("ON_ALARM_TRIGGERED", self.show_alarm)

    def init_ui(self):
        main_widget = QWidget()
        layout = QVBoxLayout()

        # Título de la Estación
        self.title_label = QLabel("📡 CENTRO DE CONTROL DE TELEMETRÍA REACTIVA", self)
        self.title_label.setStyleSheet("font-size: 16px; font-weight: bold; color: #2E4053;")
        layout.addWidget(self.title_label)

        # Consola de Visualización de Métricas (Área de Texto de solo lectura)
        self.display_area = QTextEdit(self)
        self.display_area.setReadOnly(True)
        self.display_area.setText("Esperando conexión con el satélite...\n")
        self.display_area.setStyleSheet("background-color: #1C2833; color: #2ECC71; font-family: Consolas;")
        layout.addWidget(self.display_area)

        # Botonera de comandos manuales
        btn_layout = QHBoxLayout()
        self.btn_kill_sat1 = QPushButton("Desconectar SAT-01 (Emergencia)", self)
        self.btn_kill_sat2 = QPushButton("Desconectar SAT-02 (Emergencia)", self)

        # Conexiones nativas directas al comando del ViewModel
        self.btn_kill_sat1.clicked.connect(lambda: self.viewmodel.trigger_manual_emergency("SAT-01"))
        self.btn_kill_sat2.clicked.connect(lambda: self.viewmodel.trigger_manual_emergency("SAT-02"))

        btn_layout.addWidget(self.btn_kill_sat1)
        btn_layout.addWidget(self.btn_kill_sat2)
        layout.addLayout(btn_layout)

        main_widget.setLayout(layout)
        self.setCentralWidget(main_widget)

    def update_display(self, data: dict):
        """La vista es tonta: solo recibe el diccionario procesado y lo imprime formateado."""
        log_entry = (
            f"=== ACTUALIZACIÓN: {data['id']} ===\n"
            f"🔋 Batería: {data['battery']}%\n"
            f"📶 Intensidad de Señal: {data['signal']}%\n"
            f"📍 Ubicación Geo: [Lat: {data['lat']:.4f} | Lon: {data['lon']:.4f}]\n"
            f"----------------------------------------\n"
        )
        self.display_area.append(log_entry)

    def show_alarm(self, details: dict):
        """Muestra alertas críticas disparadas por el EventBus."""
        alarm_text = f"⚠️ [ALERTA DE SISTEMA] Cierre de emergencia ejecutado en {details['satellite_id']}. Motivo: {details['reason']}\n"
        self.display_area.append(alarm_text)