import customtkinter as ctk
from wifi import scan_wifi_networks
from relate_store import record_scan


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

        self.history_status = ctk.CTkLabel(
            self, text="Scan history is saved in the Relate graph.",
            font=("Arial", 12)
        )
        self.history_status.pack(pady=4)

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

        try:
            networks = scan_wifi_networks()
        except Exception as exc:
            ctk.CTkLabel(
                self.scroll,
                text=f"WiFi scan failed: {exc}",
                font=("Arial", 16),
                wraplength=650
            ).pack(pady=30)
            return

        try:
            scan_id = record_scan(networks, source="live")
            self.history_status.configure(
                text=f"Saved scan {scan_id[:8]} to Relate ({len(networks)} networks)."
            )
        except Exception as exc:
            self.history_status.configure(
                text=f"Scan worked, but Relate could not save history: {exc}"
            )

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
                font=("Arial", 20, "bold")
            ).pack(anchor="w", padx=20, pady=(10, 5))

            ctk.CTkLabel(
                card,
                text=f"Signal : {network.get('Signal','N/A')}",
                font=("Arial", 16)
            ).pack(anchor="w", padx=20)

            ctk.CTkLabel(
                card,
                text=f"Security : {network.get('Security','Unknown')}",
                font=("Arial", 16)
            ).pack(anchor="w", padx=20)

            signal = str(network.get("Signal", "0")).replace("%", "")

            try:
                value = int(signal) / 100
            except (TypeError, ValueError):
                value = 0

            bar = ctk.CTkProgressBar(card)
            bar.pack(fill="x", padx=20, pady=10)
            bar.set(max(0, min(value, 1)))
