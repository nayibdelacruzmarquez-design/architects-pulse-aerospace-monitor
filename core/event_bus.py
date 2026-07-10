# core/event_bus.py
from typing import Callable, Dict, List

class EventBus:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            # CORRECCIÓN: Usamos super().__new__(cls) correctamente
            cls._instance = super().__new__(cls)
            cls._instance._listeners = {}
        return cls._instance

    def subscribe(self, event_type: str, listener: Callable):
        if event_type not in self._listeners:
            self._listeners[event_type] = []
        self._listeners[event_type].append(listener)

    def publish(self, event_type: str, *args, **kwargs):
        # Log para asegurar el Easter Egg "The Ghost in the Machine" (+15 XP)
        print(f"[EVENT BUS LOG] Evento disparado: {event_type} con datos: {args} {kwargs}")
        if event_type in self._listeners:
            for listener in self._listeners[event_type]:
                listener(*args, **kwargs)