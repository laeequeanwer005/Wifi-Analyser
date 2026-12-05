import customtkinter as ctk
import threading

from speed import run_speed_test
from wifi import get_wifi_info
from relate_store import record_speed_test


class SpeedPage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)

        ctk.CTkLabel(
            self,
            text="🚀 Internet Speed Test",
            font=("Arial", 30, "bold")
        ).pack(pady=20)

        self.progress = ctk.CTkProgressBar(self)
        self.progress.pack(fill="x", padx=40, pady=15)

        self.status = ctk.CTkLabel(
            self,
            text="Click the button to test your internet speed.",
            font=("Arial", 18)
        )
        self.status.pack(pady=20)

        self.history_status = ctk.CTkLabel(
            self, text="Completed tests are saved in Relate history.",
            font=("Arial", 12)
        )
        self.history_status.pack(pady=5)

        self.run_button = ctk.CTkButton(
            self,
            text="Run Speed Test",
            command=self.start_test
        )
        self.run_button.pack(pady=10)

    def start_test(self):
        self.run_button.configure(state="disabled")
        self.progress.start()
        self.status.configure(text="Running Speed Test...\nPlease wait.")

        threading.Thread(
            target=self.run_test,
            daemon=True
        ).start()

    def run_test(self):
        result = run_speed_test()

        # Only save a successful numeric measurement.
        try:
            if all(isinstance(result.get(key), (int, float))
                   for key in ("download", "upload", "ping")):
                wifi = get_wifi_info()
                record_speed_test(
                    result,
                    ssid=wifi.get("SSID", "Unknown"),
                    security=wifi.get("Authentication", "Unknown"),
                    source="live",
                )
                saved_message = "Speed test saved to Relate history."
            else:
                saved_message = "Speed test failed; no measurement was saved."
        except Exception as exc:
            saved_message = f"Speed test completed; Relate save failed: {exc}"

        self.after(0, lambda: self.update_result(result, saved_message))

    def update_result(self, result, saved_message):
        self.progress.stop()
        self.run_button.configure(state="normal")

        self.status.configure(
            text=(
                f"⬇ Download : {result.get('download', 'N/A')} Mbps\n\n"
                f"⬆ Upload : {result.get('upload', 'N/A')} Mbps\n\n"
                f"📶 Ping : {result.get('ping', 'N/A')} ms\n\n"
                f"🌐 Server : {result.get('server', 'N/A')}"
            )
        )
        self.history_status.configure(text=saved_message)
