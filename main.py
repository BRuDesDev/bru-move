# # main.py – BRuFit v1: basic window + tabs
#
# import tkinter as tk
# from ttkbootstrap import Style
# import ttkbootstrap as tb
# from ttkbootstrap.constants import *
#
#
# APP_NAME = "BRuFit — Movement XP System"
#
#
# class BRuFitApp(tb.Window):
#     def __init__(self):
#         super().__init__(themename="darkly")  # ttkbootstrap Window
#
#         self.title(APP_NAME)
#         self.geometry("900x600")
#         self.minsize(800, 500)
#
#         self._build_navbar()
#         self._build_tabs()
#
#     def _build_navbar(self):
#         nav = tb.Frame(self, padding=10)
#         nav.pack(side="top", fill="x")
#
#         tb.Label(
#             nav,
#             text="BRuFit",
#             font=("Helvetica", 20, "bold"),
#         ).pack(side="left", padx=(6, 0))
#
#         tb.Label(
#             nav,
#             text="— Movement XP System",
#             bootstyle="secondary",
#         ).pack(side="left", padx=(6, 0))
#
#     def _build_tabs(self):
#         nb = tb.Notebook(self)
#         nb.pack(fill="both", expand=True, padx=10, pady=10)
#
#         # dashboard tab
#         dash = tb.Frame(nb, padding=20)
#         quick = tb.Frame(nb, padding=20)
#
#         nb.add(dash, text="Dashboard")
#         nb.add(quick, text="Quick Log")
#
#         tb.Label(dash, text="Dashboard (coming soon)", font=("Helvetica", 16, "bold")).pack(anchor="w")
#         tb.Label(quick, text="Quick Log (coming soon)", font=("Helvetica", 16, "bold")).pack(anchor="w")
#
#
#
# def main():
#     app = BRuFitApp()
#     app.mainloop()
#
#
# if __name__ == "__main__":
#     main()

# BRuFit v2 — Add SQLite + show Total XP
# Clean import style that works on all platforms

import os
import sqlite3
import ttkbootstrap as tb
import tkinter as tk
from ttkbootstrap.constants import *
from datetime import datetime

APP_NAME = "BRuFit — Movement XP System"
DB_PATH = os.path.join(os.path.dirname(__file__), "brufit.db")


# -------------------------------------------------------------------
# DATABASE LAYER (simple + tiny for now)
# -------------------------------------------------------------------

def get_conn():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_conn()
    c = conn.cursor()

    # Create table
    c.execute("""
        CREATE TABLE IF NOT EXISTS user_state (
            id INTEGER PRIMARY KEY CHECK (id = 1),
            total_xp INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL
        );
    """)

    # Insert row if missing
    c.execute("SELECT COUNT(*) FROM user_state")
    count = c.fetchone()[0]

    if count == 0:
        c.execute(
            "INSERT INTO user_state (id, total_xp, created_at) VALUES (1, 0, ?)",
            (datetime.utcnow().isoformat(),),
        )

    conn.commit()
    conn.close()

def get_total_xp():
    conn = get_conn()
    c = conn.cursor()
    c.execute("SELECT total_xp FROM user_state WHERE id = 1")
    row = c.fetchone()
    conn.close()
    return row[0] if row else 0


# -------------------------------------------------------------------
# MAIN GUI APPLICATION
# -------------------------------------------------------------------

class BRuFitApp(tb.Window):
    def __init__(self):
        super().__init__(themename="darkly")

        init_db()  # initialize DB FIRST

        self.title(APP_NAME)
        self.geometry("900x600")
        self.minsize(800, 500)

        self._build_navbar()
        self._build_tabs()

        self.refresh_dashboard()

    # ------------------------- NAVBAR -------------------------
    def _build_navbar(self):
        nav = tb.Frame(self, padding=10)
        nav.pack(side="top", fill="x")

        tb.Label(nav, text="BRuFit", font=("Helvetica", 20, "bold")).pack(side="left")
        tb.Label(nav, text="— Movement XP System", bootstyle="secondary").pack(
            side="left", padx=(6, 0)
        )

    # --------------------------- TABS --------------------------
    def _build_tabs(self):
        nb = tb.Notebook(self)
        nb.pack(fill="both", expand=True, padx=10, pady=10)

        self.page_dash = tb.Frame(nb, padding=20)
        self.page_quick = tb.Frame(nb, padding=20)

        nb.add(self.page_dash, text="Dashboard")
        nb.add(self.page_quick, text="Quick Log")

        self._build_dashboard(self.page_dash)
        self._build_quicklog(self.page_quick)

    # ------------------------ DASHBOARD ------------------------
    def _build_dashboard(self, parent):
        tb.Label(parent, text="Dashboard", font=("Helvetica", 18, "bold")).pack(anchor="w")
        tb.Separator(parent, orient="horizontal").pack(fill="x", pady=10)

        # This label updates when XP changes
        self.lbl_total_xp = tb.Label(
            parent,
            text="Total XP: 0",
            font=("Helvetica", 16, "bold")
        )
        self.lbl_total_xp.pack(anchor="w", pady=(0, 8))

        tb.Label(
            parent,
            text="This will update as soon as we add XP buttons."
        ).pack(anchor="w")

    # ------------------------ QUICK LOG TAB ------------------------
    def _build_quicklog(self, parent):
        tb.Label(parent, text="Quick Log", font=("Helvetica", 18, "bold")).pack(anchor="w")
        tb.Separator(parent, orient="horizontal").pack(fill="x", pady=10)

        tb.Label(parent, text="XP buttons will appear here next step.").pack(anchor="w")

    # ------------------------ REFRESH ------------------------
    def refresh_dashboard(self):
        total = get_total_xp()
        self.lbl_total_xp.config(text=f"Total XP: {total}")


# -------------------------------------------------------------------
# RUN APP
# -------------------------------------------------------------------

if __name__ == "__main__":
    app = BRuFitApp()
    app.mainloop()
