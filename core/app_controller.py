from core.event_bus import event_bus
from core.config_manager import config
from utils.threading_utils import run_in_thread

class AppController:
    """
    Main controller coordinates events between GUI, UI, and Voice/Action modules.
    No direct references to other heavy modules here, reducing coupling.
    """
    def __init__(self):
        print("Initialize Core App Controller...")
        self.is_running = True
        
        event_bus.subscribe("SYSTEM_EXIT", self.on_exit)
        event_bus.subscribe("STATUS_CHANGE", self.on_status_change)
    
    def on_status_change(self, data):
        # Data format: dict with 'text' and 'mode'
        print(f"Status changed to: {data.get('text')} [{data.get('mode')}]")

    def on_exit(self, data=None):
        print("System shutdown requested via Event Bus.")
        self.is_running = False

    def check_online_status(self):
        import socket
        try:
            socket.create_connection(("1.1.1.1", 53), timeout=2)
            return True
        except OSError:
            pass
        return False
        
    def start(self):
        print("App Controller is running background tasks...")
        if self.check_online_status():
            event_bus.publish("STATUS_CHANGE", {"text": "Onlayn", "mode": "active"})
        else:
            event_bus.publish("STATUS_CHANGE", {"text": "Oflayn", "mode": "warning"})
