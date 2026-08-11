import customtkinter as ctk
from wifi import scan_wifi_networks


class ScanPage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)

        title = ctk.CTkLabel(
            self,
            text="📡 Nearby WiFi Networks",
            font=("Arial", 30, "bold")
        )
        title.pack(pady=20)

        self.scroll = ctk.CTkScrollableFrame(self)
        self.scroll.pack(fill="both", expand=True, padx=20, pady=10)

        refresh = ctk.CTkButton(
            self,
            text="🔄 Scan Again",
            command=self.load_networks
        )
        refresh.pack(pady=15)

        self.load_networks()

    def load_networks(self):

        for widget in self.scroll.winfo_children():
            widget.destroy()

        networks = scan_wifi_networks()

        if not networks:
            ctk.CTkLabel(
                self.scroll,
                text="No WiFi Networks Found",
                font=("Arial", 18)
            ).pack(pady=30)
            return

        for network in networks:

            card = ctk.CTkFrame(
                self.scroll,
                corner_radius=15
            )
            card.pack(fill="x", padx=10, pady=8)

            ctk.CTkLabel(
                card,
                text=f"📶 {network.get('SSID','Unknown')}",
                font=("Arial",20,"bold")
            ).pack(anchor="w", padx=20, pady=(10,5))

            ctk.CTkLabel(
                card,
                text=f"Signal : {network.get('Signal','N/A')}",
                font=("Arial",16)
            ).pack(anchor="w", padx=20)

            ctk.CTkLabel(
                card,
                text=f"Security : {network.get('Security','Unknown')}",
                font=("Arial",16)
            ).pack(anchor="w", padx=20)

            signal = str(network.get("Signal", "0")).replace("%", "")

            try:
                value = int(signal) / 100
            except:
                value = 0

            bar = ctk.CTkProgressBar(card)
            bar.pack(fill="x", padx=20, pady=10)
            bar.set(value)