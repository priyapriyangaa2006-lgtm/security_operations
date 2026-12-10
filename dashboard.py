
import tkinter as tk
from tkinter import ttk
from datetime import datetime

root = tk.Tk()
root.title("SMART SOC - Security Operations Center")
root.geometry("1050x680")
root.configure(bg="#0b1220")

# COLORS
BG = "#0b1220"
CARD = "#172338"
BLUE = "#38bdf8"
RED = "#f87171"
GREEN = "#4ade80"
YELLOW = "#fbbf24"
WHITE = "#ffffff"

events = [
    ("192.168.1.10", "Brute Force Attack", "CRITICAL"),
    ("10.0.0.5", "Login Failure", "MEDIUM"),
    ("192.168.1.20", "Suspicious Login", "HIGH"),
    ("172.16.0.5", "Normal Login", "LOW")
]

# HEADER
header = tk.Frame(root, bg="#111e32", height=75)
header.pack(fill="x")

tk.Label(
    header, text="🛡 SMART SOC",
    font=("Arial", 24, "bold"),
    bg="#111e32", fg=BLUE
).pack(side="left", padx=25, pady=18)

tk.Label(
    header, text="SECURITY OPERATIONS CENTER",
    font=("Arial", 11),
    bg="#111e32", fg=WHITE
).pack(side="right", padx=25)

# SYSTEM STATUS
tk.Label(
    root, text="● SYSTEM ONLINE",
    font=("Arial", 11, "bold"),
    bg=BG, fg=GREEN
).pack(anchor="w", padx=25, pady=15)

# DASHBOARD CARDS
card_frame = tk.Frame(root, bg=BG)
card_frame.pack(fill="x", padx=20)

def create_card(parent, title, value, color):
    card = tk.Frame(
        parent, bg=CARD,
        width=220, height=115
    )
    card.pack(side="left", padx=7, expand=True, fill="x")
    card.pack_propagate(False)

    tk.Label(
        card, text=title,
        bg=CARD, fg="#aabbd0",
        font=("Arial", 11)
    ).pack(pady=(15, 5))

    tk.Label(
        card, text=value,
        bg=CARD, fg=color,
        font=("Arial", 25, "bold")
    ).pack()

create_card(card_frame, "TOTAL EVENTS", "128", BLUE)
create_card(card_frame, "THREAT ALERTS", "08", RED)
create_card(card_frame, "HIGH RISK", "03", YELLOW)
create_card(card_frame, "NORMAL EVENTS", "120", GREEN)

# INCIDENT TABLE
tk.Label(
    root, text="RECENT SECURITY INCIDENTS",
    font=("Arial", 16, "bold"),
    bg=BG, fg=WHITE
).pack(anchor="w", padx=28, pady=(30, 12))

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    background=CARD,
    foreground=WHITE,
    fieldbackground=CARD,
    rowheight=38,
    font=("Arial", 11)
)

style.configure(
    "Treeview.Heading",
    background="#223650",
    foreground=BLUE,
    font=("Arial", 11, "bold")
)

table = ttk.Treeview(
    root,
    columns=("ip", "threat", "severity"),
    show="headings",
    height=6
)

table.heading("ip", text="IP ADDRESS")
table.heading("threat", text="THREAT TYPE")
table.heading("severity", text="SEVERITY")

table.column("ip", width=250)
table.column("threat", width=400)
table.column("severity", width=200)

table.pack(fill="x", padx=28)

for item in events:
    table.insert("", "end", values=item)

# FOOTER
footer = tk.Frame(root, bg=BG)
footer.pack(fill="x", padx=28, pady=25)

status_label = tk.Label(
    footer,
    text="Last Updated: " + datetime.now().strftime(
        "%d-%m-%Y %H:%M:%S"
    ),
    bg=BG, fg="#94a3b8",
    font=("Arial", 10)
)
status_label.pack(side="left")

def refresh():
    status_label.config(
        text="Last Updated: " + datetime.now().strftime(
            "%d-%m-%Y %H:%M:%S"
        )
    )
    root.after(5000, refresh)

refresh()

root.mainloop()
