import customtkinter as ctk
from wifi import get_wifi_info
from internet import get_public_info
from datetime import datetime
from system_info import get_system_info
from live_speed import get_live_speed


class DashboardPage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)

        wifi = get_wifi_info()
        public = get_public_info()
        # ---------------- Title ----------------

        title = ctk.CTkLabel(
            self,
            text="WiFi Analyzer Dashboard",
            font=("Arial", 30, "bold")
        )
        title.pack(pady=20)

        self.time_label = ctk.CTkLabel(
            self,
            text="",
            font=("Arial", 18)
        )
        self.time_label.pack(pady=5)

        # ---------------- Cards ----------------

        cards = ctk.CTkFrame(self, fg_color="transparent")
        cards.pack(fill="x", padx=20, pady=20)

        cards.grid_columnconfigure((0, 1), weight=1)

        # ---------------- Connected WiFi ----------------

        wifi_card = ctk.CTkFrame(
            cards,
            corner_radius=15,
            fg_color=("white", "#2B2B2B")
        )
        wifi_card.grid(row=0, column=0, padx=15, pady=10, sticky="nsew")

        ctk.CTkLabel(
            wifi_card,
            text="📶 Connected WiFi",
            font=("Arial", 22, "bold")
        ).pack(pady=15)

        ctk.CTkLabel(
            wifi_card,
            text=f"SSID : {wifi['SSID']}",
            font=("Arial", 18)
        ).pack()

        ctk.CTkLabel(
            wifi_card,
            text=f"Signal : {wifi['Signal']}",
            font=("Arial", 18)
        ).pack(pady=(5, 5))

        signal_bar = ctk.CTkProgressBar(
            wifi_card,
            width=220
        )
        signal_bar.pack(pady=5)

        try:
            value = int(str(wifi["Signal"]).replace("%", "")) / 100
        except:
            value = 0

        signal_bar.set(value)

        ctk.CTkLabel(
            wifi_card,
            text=f"Channel : {wifi['Channel']}",
            font=("Arial", 18)
        ).pack(pady=(5, 15))

        # ---------------- Internet Status ----------------

        internet = ctk.CTkFrame(
            cards,
            corner_radius=15,
            fg_color=("white", "#2B2B2B")
        )
        internet.grid(row=0, column=1, padx=15, pady=10, sticky="nsew")

        ctk.CTkLabel(
            internet,
            text="🌐 Internet Status",
            font=("Arial", 22, "bold")
        ).pack(pady=15)

        ctk.CTkLabel(
            internet,
            text="🟢 Connected",
            font=("Arial", 18)
        ).pack()

        ctk.CTkLabel(
            internet,
            text="Network Active",
            font=("Arial", 18)
        ).pack(pady=(5, 15))

        # ---------------- Public Internet ----------------

        ip_card = ctk.CTkFrame(
            self,
            corner_radius=15,
            fg_color=("white", "#2B2B2B")
        )
        ip_card.pack(fill="x", padx=35, pady=10)

        ctk.CTkLabel(
            ip_card,
            text="🌍 Public Internet",
            font=("Arial", 22, "bold")
        ).pack(pady=10)

        ctk.CTkLabel(
            ip_card,
            text=f"Public IP : {public['ip']}",
            font=("Arial", 18)
        ).pack()

        ctk.CTkLabel(
            ip_card,
            text=f"ISP : {public['isp']}",
            font=("Arial", 18)
        ).pack(pady=(5, 15))

        # ---------------- System Monitor ----------------

        system_card = ctk.CTkFrame(
            self,
            corner_radius=15,
            fg_color=("white", "#2B2B2B")
        )
        system_card.pack(fill="x", padx=35, pady=10)

        ctk.CTkLabel(
            system_card,
            text="💻 System Monitor",
            font=("Arial", 22, "bold")
        ).pack(pady=10)

        self.cpu_label = ctk.CTkLabel(system_card, text="", font=("Arial", 18))
        self.cpu_label.pack()

        self.ram_label = ctk.CTkLabel(system_card, text="", font=("Arial", 18))
        self.ram_label.pack()

        self.download_label = ctk.CTkLabel(
            system_card,
            text="⬇ Download : 0 MB/s",
            font=("Arial", 18)
        )
        self.download_label.pack()

        self.upload_label = ctk.CTkLabel(
            system_card,
            text="⬆ Upload : 0 MB/s",
            font=("Arial", 18)
        )
        self.upload_label.pack(pady=(0, 15))

        self.update_time()
        self.update_system()

    def update_time(self):
        self.time_label.configure(text=datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        self.after(1000, self.update_time)

    def update_system(self):
        system_info = get_system_info()
        self.cpu_label.configure(text=f"CPU Usage : {system_info.get('cpu', 'N/A')}")
        self.ram_label.configure(text=f"RAM Usage : {system_info.get('ram', 'N/A')}")
        speed = get_live_speed()

        self.download_label.configure(
            text=f"⬇ Download : {speed['download']} MB/s"
        )

        self.upload_label.configure(
            text=f"⬆ Upload : {speed['upload']} MB/s"
        )
        self.after(1000, self.update_system)
