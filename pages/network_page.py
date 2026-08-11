import customtkinter as ctk
from network import get_network_info


class NetworkPage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)

        ctk.CTkLabel(
            self,
            text="🌐 Network Information",
            font=("Arial", 30, "bold")
        ).pack(pady=20)

        info = get_network_info()

        card = ctk.CTkFrame(
            self,
            corner_radius=15,
            fg_color=("white", "#2B2B2B")
        )
        card.pack(padx=30, pady=20, fill="x")

        details = [
            ("IPv4 Address", info.get("IPv4", "N/A")),
            ("Gateway", info.get("Gateway", "N/A")),
            ("DNS Server", info.get("DNS", "N/A")),
            ("MAC Address", info.get("MAC", "N/A")),
        ]

        for title, value in details:
            ctk.CTkLabel(
                card,
                text=f"{title}: {value}",
                font=("Arial", 18),
                anchor="w"
            ).pack(anchor="w", padx=20, pady=10)