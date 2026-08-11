import customtkinter as ctk

from pages.dashboard import DashboardPage
from pages.scan import ScanPage
from pages.speed_page import SpeedPage
from pages.network_page import NetworkPage
from pages.settings import SettingsPage


# ---------------- Appearance ----------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# ---------------- Main Window ----------------

app = ctk.CTk()
app.title("WiFi Analyzer")
app.geometry("1200x700")

app.grid_columnconfigure(1, weight=1)
app.grid_rowconfigure(0, weight=1)


# ---------------- Sidebar ----------------

sidebar = ctk.CTkFrame(
    app,
    width=220,
    corner_radius=0,
    fg_color=("#E8E8E8", "#1F1F1F")
)
sidebar.grid(row=0, column=0, sticky="ns")

ctk.CTkLabel(
    sidebar,
    text="📶 WiFi Analyzer",
    font=("Arial", 24, "bold")
).pack(pady=30)


# ---------------- Main Container ----------------

container = ctk.CTkFrame(app)
container.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)

container.grid_rowconfigure(0, weight=1)
container.grid_columnconfigure(0, weight=1)


# ---------------- Pages ----------------

pages = {}

for Page in (
    DashboardPage,
    ScanPage,
    SpeedPage,
    NetworkPage,
    SettingsPage,
):
    page = Page(container)
    pages[Page.__name__] = page
    page.grid(row=0, column=0, sticky="nsew")


def show_page(page_name):
    pages[page_name].tkraise()


# ---------------- Sidebar Buttons ----------------

BUTTON_STYLE = {
    "width": 180,
    "text_color": ("black", "white")
}

ctk.CTkButton(
    sidebar,
    text="🏠 Dashboard",
    command=lambda: show_page("DashboardPage"),
    **BUTTON_STYLE
).pack(pady=10)

ctk.CTkButton(
    sidebar,
    text="📡 Scan Networks",
    command=lambda: show_page("ScanPage"),
    **BUTTON_STYLE
).pack(pady=10)

ctk.CTkButton(
    sidebar,
    text="🚀 Speed Test",
    command=lambda: show_page("SpeedPage"),
    **BUTTON_STYLE
).pack(pady=10)

ctk.CTkButton(
    sidebar,
    text="🌐 Network Info",
    command=lambda: show_page("NetworkPage"),
    **BUTTON_STYLE
).pack(pady=10)

ctk.CTkButton(
    sidebar,
    text="⚙ Settings",
    command=lambda: show_page("SettingsPage"),
    **BUTTON_STYLE
).pack(pady=10)


# ---------------- Start ----------------

show_page("DashboardPage")

app.mainloop()