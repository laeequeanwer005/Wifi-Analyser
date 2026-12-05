import customtkinter as ctk

from relate_store import (
    get_graph_summary,
    get_recent_scans,
    get_recent_speed_tests,
)


class HistoryPage(ctk.CTkFrame):
    """Displays scan and speed-test history stored as a Relate graph."""

    def __init__(self, parent):
        super().__init__(parent)

        ctk.CTkLabel(
            self,
            text="🧠 Network Intelligence History",
            font=("Arial", 28, "bold"),
        ).pack(pady=(20, 8))

        ctk.CTkLabel(
            self,
            text="Historical WiFi observations connected with Neo4j Relate",
            font=("Arial", 14),
        ).pack(pady=(0, 8))

        ctk.CTkButton(
            self, text="↻ Refresh History", command=self.refresh_history
        ).pack(pady=8)

        self.content = ctk.CTkScrollableFrame(self)
        self.content.pack(fill="both", expand=True, padx=20, pady=12)

        self.refresh_history()

    def refresh_history(self):
        for widget in self.content.winfo_children():
            widget.destroy()

        try:
            summary = get_graph_summary()
            scans = get_recent_scans()
            tests = get_recent_speed_tests()
        except Exception as exc:
            ctk.CTkLabel(
                self.content,
                text=f"Relate history is unavailable.\n{exc}",
                font=("Arial", 15),
                wraplength=700,
            ).pack(pady=30)
            return

        ctk.CTkLabel(
            self.content,
            text=(
                f"Graph: {summary['nodes']} nodes  •  "
                f"{summary['relationships']} relationships"
            ),
            font=("Arial", 18, "bold"),
        ).pack(anchor="w", padx=10, pady=12)

        ctk.CTkLabel(
            self.content, text="Recent WiFi scans", font=("Arial", 21, "bold")
        ).pack(anchor="w", padx=10, pady=(12, 6))

        if not scans:
            ctk.CTkLabel(self.content, text="No scans saved yet. Open Scan Networks to record one.").pack(anchor="w", padx=16, pady=6)
        else:
            for scan in scans:
                text = (
                    f"{scan.get('scanned_at', 'Unknown time')}  •  "
                    f"{scan.get('network_count', 0)} networks  •  "
                    f"{scan.get('source', 'live')} data"
                )
                ctk.CTkLabel(
                    self.content, text=text, font=("Arial", 14), anchor="w"
                ).pack(fill="x", padx=16, pady=5)

        ctk.CTkLabel(
            self.content, text="Recent speed tests", font=("Arial", 21, "bold")
        ).pack(anchor="w", padx=10, pady=(18, 6))

        if not tests:
            ctk.CTkLabel(self.content, text="No speed tests saved yet. Open Speed Test to record one.").pack(anchor="w", padx=16, pady=6)
        else:
            for test in tests:
                text = (
                    f"{test.get('tested_at', 'Unknown time')}  •  "
                    f"{test.get('ssid', 'Unknown network')}\n"
                    f"↓ {test.get('download', 'N/A')} Mbps   "
                    f"↑ {test.get('upload', 'N/A')} Mbps   "
                    f"Ping {test.get('ping', 'N/A')} ms"
                )
                ctk.CTkLabel(
                    self.content,
                    text=text,
                    font=("Arial", 14),
                    anchor="w",
                    justify="left",
                ).pack(fill="x", padx=16, pady=7)
