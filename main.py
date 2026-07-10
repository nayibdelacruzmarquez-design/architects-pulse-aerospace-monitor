# main.py
import sys
from PyQt6.QtWidgets import QApplication
from core.state import AppState
from viewmodels.monitor_viewmodel import MonitorViewModel
from views.main_window import MainWindow
from utils.simulator import TelemetrySimulator
from core.event_bus import EventBus


def main():
    # 1. Inicializar la app de PyQt
    app = QApplication(sys.argv)

    # 2. Inicializar la Arquitectura MVVM desacoplada
    state = AppState()
    viewmodel = MonitorViewModel(state)
    view = MainWindow(viewmodel)

    # Instanciar el EventBus para mapear el puente entre el Thread y el ViewModel
    bus = EventBus()

    # 3. Configurar el Simulador de Telemetría (Thread)
    simulator = TelemetrySimulator()

    # El truco maestro: conectamos la señal del hilo al EventBus para conservar el desacoplamiento.
    # El hilo no sabe qué hace el ViewModel, solo publica hacia el Bus.
    simulator.telemetry_signal.connect(lambda data: bus.publish("RAW_TELEMETRY_RECEIVED", data))

    # 4. Iniciar componentes
    view.show()
    simulator.start()

    # 5. Asegurar un apagado limpio del hilo al cerrar la ventana
    sys.exit_code = app.exec()
    simulator.stop()
    sys.exit(sys.exit_code)


if __name__ == "__main__":
    main()