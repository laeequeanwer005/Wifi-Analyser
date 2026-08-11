import customtkinter as ctk
import threading
from speed import run_speed_test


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

        ctk.CTkButton(
            self,
            text="Run Speed Test",
            command=self.start_test
        ).pack(pady=10)

    def start_test(self):

        self.progress.start()

        self.status.configure(
            text="Running Speed Test...\nPlease wait."
        )

        threading.Thread(
            target=self.run_test,
            daemon=True
        ).start()

    def run_test(self):

        result = run_speed_test()

        self.after(0, lambda: self.update_result(result))

    def update_result(self, result):

        self.progress.stop()

        self.status.configure(
    text=
        f"⬇ Download : {result.get('download', 'N/A')} Mbps\n\n"
        f"⬆ Upload : {result.get('upload', 'N/A')} Mbps\n\n"
        f"📶 Ping : {result.get('ping', 'N/A')} ms\n\n"
        f"🌐 Server : {result.get('server', 'N/A')}"
)