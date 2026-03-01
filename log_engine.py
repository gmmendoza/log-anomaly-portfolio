import time
import random
import datetime
import os
import re
import threading
from collections import deque

LOG_FILE = "server.log"
ANOMALY_THRESHOLD = 3
TIME_WINDOW_SECONDS = 60

MESSAGES = [
    "INFO Usuario inició sesión correctamente",
    "INFO Página '/home' cargada en 200ms",
    "INFO Usuario actualizó su perfil",
    "WARN Alto uso de memoria detectado (85%)",
    "WARN Tiempo de espera agotado en hilo de trabajo",
    "ERROR 404 No encontrado: '/assets/image.png'",
    "ERROR 401 Intento de acceso no autorizado"
]
ERROR_500 = "ERROR 500 Error Interno: Conexión a la base de datos rechazada"

class LogEngine:
    def __init__(self):
        self.running = False
        self.processed_lines = 0
        self.errors = 0
        self.warnings = 0
        self.anomalies_detected = 0
        
        self.error_500_timestamps = deque()
        self.recent_logs = deque(maxlen=50) # Maintain last 50 logs for UI
        self.alerts = deque(maxlen=10) # Maintain last 10 anomaly alerts
        
        self.log_pattern = re.compile(r"^\[(.*?)\] (INFO|WARN|ERROR) (.*)$")

    def start(self):
        self.running = True
        
        # Initialize an empty log file upon start
        with open(LOG_FILE, "w") as f:
            f.write(f"[{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] INFO System Started\n")
            
        # Start the background threads
        threading.Thread(target=self._generator_thread, daemon=True).start()
        threading.Thread(target=self._reader_thread, daemon=True).start()

    def stop(self):
        self.running = False

    def _generator_thread(self):
        """Simulates a live server writing to a log file."""
        while self.running:
            with open(LOG_FILE, "a") as f:
                # 8% chance to trigger an anomaly burst
                if random.random() < 0.08:
                    burst = random.randint(4, 7)
                    for _ in range(burst):
                        ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        f.write(f"[{ts}] {ERROR_500}\n")
                        f.flush()
                        time.sleep(0.1)
                else:
                    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    msg = random.choice(MESSAGES)
                    f.write(f"[{ts}] {msg}\n")
                    f.flush()
            time.sleep(random.uniform(0.5, 2.0))

    def _reader_thread(self):
        """Tails the log file and processes new lines."""
        with open(LOG_FILE, 'r') as f:
            # Move to the end of the file
            f.seek(0, os.SEEK_END)
            while self.running:
                line = f.readline()
                if not line:
                    time.sleep(0.2)
                    continue
                self._process_line(line.strip())

    def _process_line(self, line):
        self.processed_lines += 1
        self.recent_logs.appendleft(line) # Prepend so newest is first
        
        match = self.log_pattern.search(line)
        if match:
            ts_str, level, msg = match.groups()
            if level == "ERROR":
                self.errors += 1
                if "500" in msg:
                    self._track_500(ts_str)
            elif level == "WARN":
                self.warnings += 1

    def _track_500(self, ts_str):
        try:
            dt = datetime.datetime.strptime(ts_str, "%Y-%m-%d %H:%M:%S")
        except:
            dt = datetime.datetime.now()
        
        self.error_500_timestamps.append(dt)
        self._check_anomalies(dt)

    def _check_anomalies(self, current_time):
        """Sliding window anomaly detection."""
        cutoff = current_time - datetime.timedelta(seconds=TIME_WINDOW_SECONDS)
        
        while self.error_500_timestamps and self.error_500_timestamps[0] < cutoff:
            self.error_500_timestamps.popleft()
            
        count = len(self.error_500_timestamps)
        
        if count > ANOMALY_THRESHOLD:
            self.anomalies_detected += 1
            alert_msg = f"Límite Excedido: Ráfaga de {count} errores HTTP 500 detectada."
            self.alerts.appendleft({
                "time": current_time.strftime("%Y-%m-%d %H:%M:%S"),
                "message": alert_msg
            })
            # Clear window to avoid rapid successive alerts for the same burst
            self.error_500_timestamps.clear()

    def get_stats(self):
        """Returns the current state for the frontend dashboard."""
        return {
            "processed": self.processed_lines,
            "errors": self.errors,
            "warnings": self.warnings,
            "anomalies": self.anomalies_detected,
            "logs": list(self.recent_logs),
            "alerts": list(self.alerts)
        }
