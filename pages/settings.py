import customtkinter as ctk


class SettingsPage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)

        ctk.CTkLabel(
            self,
            text="⚙ Settings",
            font=("Arial", 30, "bold")
        ).pack(pady=20)

        ctk.CTkLabel(
            self,
            text="Appearance Mode",
            font=("Arial", 18)
        ).pack(pady=10)

        appearance = ctk.CTkOptionMenu(
            self,
            values=["Dark", "Light", "System"],
            command=self.change_mode
        )

        appearance.set("Dark")
        appearance.pack(pady=10)

    def change_mode(self, mode):
        ctk.set_appearance_mode(mode.lower())