"""
Advanced BMI Calculator & Health Analytics Suite
Track: Python Programming | Task 2
Oasis Infobyte — SIP
Author: Galla Chandana
"""

import sys
import os
import sqlite3
import datetime
import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bmi_analytics.db")

def init_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            weight REAL NOT NULL,
            height REAL NOT NULL,
            bmi REAL NOT NULL,
            category TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)
    conn.commit()
    conn.close()

def get_or_create_user(username):
    username = username.strip().title()
    if not username:
        return None
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM users WHERE username = ?", (username,))
    row = cursor.fetchone()
    if row:
        user_id = row[0]
    else:
        cursor.execute("INSERT INTO users (username) VALUES (?)", (username,))
        conn.commit()
        user_id = cursor.lastrowid
    conn.close()
    return user_id

def save_record(user_id, weight, height, bmi, category):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("""
        INSERT INTO records (user_id, weight, height, bmi, category, timestamp)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (user_id, weight, height, bmi, category, now))
    conn.commit()
    conn.close()

def get_all_users():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT username FROM users ORDER BY username ASC")
    rows = cursor.fetchall()
    conn.close()
    return [r[0] for r in rows]

def get_user_records(username):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT r.weight, r.height, r.bmi, r.category, r.timestamp
        FROM records r
        JOIN users u ON r.user_id = u.id
        WHERE u.username = ?
        ORDER BY r.timestamp ASC
    """, (username.strip().title(),))
    rows = cursor.fetchall()
    conn.close()
    return rows

def calculate_bmi_value(weight_kg, height_m):
    if height_m <= 0 or weight_kg <= 0:
        raise ValueError("Height and weight must be strictly positive numbers.")
    bmi = weight_kg / (height_m ** 2)
    return round(bmi, 2)

def classify_bmi(bmi):
    if bmi < 18.5:
        return "Underweight", "#38bdf8", "Recommendation: Consult a nutritionist to build lean muscle and balanced caloric intake."
    elif 18.5 <= bmi <= 24.9:
        return "Normal Weight", "#10b981", "Recommendation: Outstanding! Maintain your current balanced diet and regular exercise routine."
    elif 25.0 <= bmi <= 29.9:
        return "Overweight", "#f59e0b", "Recommendation: Incorporate moderate cardiovascular exercise and monitor daily portion sizes."
    else:
        return "Obese", "#ef4444", "Recommendation: Seek clinical guidance for personalized nutritional and metabolic lifestyle planning."

class BMICalculatorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("BMI Analytics Suite — Oasis Infobyte (Galla Chandana)")
        self.geometry("960x700")
        self.minsize(880, 640)
        self.configure(bg="#0b0f19")

        init_db()

        # Styles
        self.style = ttk.Style(self)
        self.style.theme_use("clam")
        self.style.configure(".", background="#0b0f19", foreground="#f8fafc", font=("Segoe UI", 10))
        self.style.configure("TLabel", background="#0b0f19", foreground="#f8fafc")
        self.style.configure("TFrame", background="#0b0f19")
        self.style.configure("TCombobox", fieldbackground="#111827", background="#1e293b", foreground="#f8fafc")

        self.setup_ui()
        self.load_user_list()

    def setup_ui(self):
        # Header Banner
        header = tk.Frame(self, bg="#111827", height=75, padx=20, pady=12)
        header.pack(fill="x")

        title = tk.Label(header, text="BMI Analytics Suite", font=("Segoe UI", 18, "bold"), fg="#38bdf8", bg="#111827")
        title.pack(anchor="w")

        subtitle = tk.Label(header, text="Oasis Infobyte SIP • Python Task 2 • Multi-User Persistence & Trend Analytics", 
                            font=("Segoe UI", 9), fg="#94a3b8", bg="#111827")
        subtitle.pack(anchor="w")

        # Main Container
        main_frame = tk.Frame(self, bg="#0b0f19", padx=16, pady=16)
        main_frame.pack(fill="both", expand=True)

        # Left Column: Inputs & Result
        left_col = tk.Frame(main_frame, bg="#111827", bd=1, relief="ridge", padx=18, pady=18, width=380)
        left_col.pack(side="left", fill="both", padx=(0, 10))

        tk.Label(left_col, text="USER & METRICS ENTRY", font=("Segoe UI", 11, "bold"), fg="#38bdf8", bg="#111827").pack(anchor="w", pady=(0, 12))

        # Username
        tk.Label(left_col, text="Select / Enter User Name:", bg="#111827", fg="#cbd5e1").pack(anchor="w")
        self.user_combo = ttk.Combobox(left_col, font=("Segoe UI", 10))
        self.user_combo.pack(fill="x", pady=(4, 12))
        self.user_combo.bind("<<ComboboxSelected>>", self.on_user_selected)

        # Unit Selection
        tk.Label(left_col, text="Measurement System:", bg="#111827", fg="#cbd5e1").pack(anchor="w")
        self.unit_mode = tk.StringVar(value="metric")
        unit_frame = tk.Frame(left_col, bg="#111827")
        unit_frame.pack(fill="x", pady=(4, 12))

        tk.Radiobutton(unit_frame, text="Metric (kg, cm)", variable=self.unit_mode, value="metric", 
                       bg="#111827", fg="#f8fafc", selectcolor="#1e293b", activebackground="#111827", 
                       command=self.update_unit_labels).pack(side="left", padx=(0, 12))
        tk.Radiobutton(unit_frame, text="Imperial (lbs, inches)", variable=self.unit_mode, value="imperial", 
                       bg="#111827", fg="#f8fafc", selectcolor="#1e293b", activebackground="#111827", 
                       command=self.update_unit_labels).pack(side="left")

        # Weight
        self.lbl_weight = tk.Label(left_col, text="Weight (kg):", bg="#111827", fg="#cbd5e1")
        self.lbl_weight.pack(anchor="w")
        self.ent_weight = tk.Entry(left_col, font=("Segoe UI", 11), bg="#1e293b", fg="#ffffff", insertbackground="#38bdf8", relief="flat")
        self.ent_weight.pack(fill="x", pady=(4, 12), ipady=4)

        # Height
        self.lbl_height = tk.Label(left_col, text="Height (cm):", bg="#111827", fg="#cbd5e1")
        self.lbl_height.pack(anchor="w")
        self.ent_height = tk.Entry(left_col, font=("Segoe UI", 11), bg="#1e293b", fg="#ffffff", insertbackground="#38bdf8", relief="flat")
        self.ent_height.pack(fill="x", pady=(4, 16), ipady=4)

        # Buttons
        btn_calc = tk.Button(left_col, text="Calculate & Save BMI", font=("Segoe UI", 11, "bold"), 
                             bg="#0284c7", fg="#ffffff", activebackground="#0369a1", activeforeground="#ffffff", 
                             relief="flat", cursor="hand2", command=self.calculate_and_save)
        btn_calc.pack(fill="x", pady=(0, 8), ipady=6)

        btn_clear = tk.Button(left_col, text="Clear Fields", font=("Segoe UI", 9), 
                              bg="#334155", fg="#cbd5e1", activebackground="#475569", 
                              relief="flat", cursor="hand2", command=self.clear_fields)
        btn_clear.pack(fill="x", pady=(0, 16), ipady=4)

        # Result Display Box
        self.result_box = tk.Frame(left_col, bg="#1e293b", bd=1, relief="solid", padx=12, pady=12)
        self.result_box.pack(fill="x")

        self.lbl_res_bmi = tk.Label(self.result_box, text="BMI: --", font=("Segoe UI", 20, "bold"), fg="#ffffff", bg="#1e293b")
        self.lbl_res_bmi.pack()

        self.lbl_res_cat = tk.Label(self.result_box, text="Category: Awaiting Input", font=("Segoe UI", 11, "bold"), fg="#94a3b8", bg="#1e293b")
        self.lbl_res_cat.pack(pady=(2, 6))

        self.lbl_res_adv = tk.Label(self.result_box, text="Enter details and click Calculate to view clinical classification.", 
                                    font=("Segoe UI", 8), fg="#cbd5e1", bg="#1e293b", wraplength=280, justify="center")
        self.lbl_res_adv.pack()

        # Right Column: Historical Graph & Records Table
        right_col = tk.Frame(main_frame, bg="#111827", bd=1, relief="ridge", padx=16, pady=16)
        right_col.pack(side="right", fill="both", expand=True)

        tk.Label(right_col, text="HISTORICAL HEALTH TREND ANALYSIS", font=("Segoe UI", 11, "bold"), fg="#38bdf8", bg="#111827").pack(anchor="w", pady=(0, 8))

        # Matplotlib Canvas Frame
        self.chart_frame = tk.Frame(right_col, bg="#0b0f19", height=280)
        self.chart_frame.pack(fill="both", expand=True, pady=(0, 10))

        self.fig = Figure(figsize=(5, 3), dpi=90, facecolor="#0f172a")
        self.ax = self.fig.add_subplot(111)
        self.ax.set_facecolor("#1e293b")
        self.fig.tight_layout()

        self.canvas = FigureCanvasTkAgg(self.fig, master=self.chart_frame)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)
        self.draw_placeholder_chart()

        # History Treeview Table
        tk.Label(right_col, text="Recent User Records Log:", bg="#111827", fg="#cbd5e1", font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(6, 4))
        
        table_frame = tk.Frame(right_col, bg="#111827")
        table_frame.pack(fill="both", expand=True)

        columns = ("timestamp", "weight", "height", "bmi", "category")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=5)
        self.tree.heading("timestamp", text="Timestamp")
        self.tree.heading("weight", text="Weight (kg)")
        self.tree.heading("height", text="Height (m)")
        self.tree.heading("bmi", text="BMI")
        self.tree.heading("category", text="Category")

        self.tree.column("timestamp", width=140)
        self.tree.column("weight", width=80, anchor="center")
        self.tree.column("height", width=80, anchor="center")
        self.tree.column("bmi", width=60, anchor="center")
        self.tree.column("category", width=110, anchor="center")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def update_unit_labels(self):
        mode = self.unit_mode.get()
        if mode == "metric":
            self.lbl_weight.config(text="Weight (kg):")
            self.lbl_height.config(text="Height (cm):")
        else:
            self.lbl_weight.config(text="Weight (lbs):")
            self.lbl_height.config(text="Height (inches):")

    def load_user_list(self):
        users = get_all_users()
        self.user_combo["values"] = users
        if users:
            self.user_combo.current(0)
            self.on_user_selected(None)

    def on_user_selected(self, event):
        username = self.user_combo.get().strip()
        if username:
            self.refresh_user_data(username)

    def clear_fields(self):
        self.ent_weight.delete(0, tk.END)
        self.ent_height.delete(0, tk.END)
        self.lbl_res_bmi.config(text="BMI: --", fg="#ffffff")
        self.lbl_res_cat.config(text="Category: Awaiting Input", fg="#94a3b8")
        self.lbl_res_adv.config(text="Enter details and click Calculate to view clinical classification.")

    def calculate_and_save(self):
        username = self.user_combo.get().strip()
        if not username:
            messagebox.showerror("Validation Error", "Please provide or select a username.")
            return

        raw_w = self.ent_weight.get().strip()
        raw_h = self.ent_height.get().strip()

        try:
            w = float(raw_w)
            h = float(raw_h)
        except ValueError:
            messagebox.showerror("Numeric Error", "Height and Weight must be valid numeric values.")
            return

        if w <= 0 or h <= 0:
            messagebox.showerror("Physical Bound Error", "Values must be strictly greater than zero.")
            return

        mode = self.unit_mode.get()
        if mode == "metric":
            weight_kg = w
            height_m = h / 100.0  # cm to m
        else:
            weight_kg = w * 0.45359237  # lbs to kg
            height_m = h * 0.0254       # inches to m

        try:
            bmi = calculate_bmi_value(weight_kg, height_m)
        except Exception as e:
            messagebox.showerror("Calculation Error", str(e))
            return

        category, color, advice = classify_bmi(bmi)

        # Update UI result display
        self.lbl_res_bmi.config(text=f"BMI: {bmi}", fg=color)
        self.lbl_res_cat.config(text=f"Status: {category}", fg=color)
        self.lbl_res_adv.config(text=advice)

        # Save to SQLite Database
        user_id = get_or_create_user(username)
        save_record(user_id, round(weight_kg, 2), round(height_m, 2), bmi, category)

        self.load_user_list()
        self.user_combo.set(username.title())
        self.refresh_user_data(username.title())

    def refresh_user_data(self, username):
        records = get_user_records(username)
        
        # Clear table
        for item in self.tree.get_children():
            self.tree.delete(item)

        if not records:
            self.draw_placeholder_chart()
            return

        # Populate table
        for r in reversed(records):
            self.tree.insert("", "end", values=(r[4], r[0], r[1], r[2], r[3]))

        # Update chart
        self.plot_records(records, username)

    def draw_placeholder_chart(self):
        self.ax.clear()
        self.ax.set_facecolor("#1e293b")
        self.ax.text(0.5, 0.5, "No historical data recorded for this user.\nCalculate BMI to generate trend graph.", 
                     horizontalalignment='center', verticalalignment='center', color="#94a3b8", fontsize=10, transform=self.ax.transAxes)
        self.ax.tick_params(colors="#64748b")
        for spine in self.ax.spines.values():
            spine.set_color("#334155")
        self.canvas.draw()

    def plot_records(self, records, username):
        self.ax.clear()
        self.ax.set_facecolor("#1e293b")

        timestamps = [f"#{i+1}" for i in range(len(records))]
        bmis = [r[2] for r in records]

        # Reference healthy thresholds
        self.ax.axhspan(18.5, 24.9, color="#10b981", alpha=0.15, label="Normal (18.5-24.9)")
        self.ax.axhline(25.0, color="#f59e0b", linestyle="--", linewidth=1, alpha=0.7, label="Overweight (25)")
        self.ax.axhline(30.0, color="#ef4444", linestyle="--", linewidth=1, alpha=0.7, label="Obese (30)")

        # Plot Trend Line
        self.ax.plot(timestamps, bmis, marker="o", color="#38bdf8", linewidth=2.5, markersize=6, label="User BMI")

        for i, val in enumerate(bmis):
            self.ax.annotate(str(val), (timestamps[i], val), textcoords="offset points", xytext=(0, 7),
                             ha="center", color="#ffffff", fontsize=8, fontweight="bold")

        self.ax.set_title(f"BMI Progression Trend — {username}", color="#ffffff", fontsize=11, fontweight="bold", pad=8)
        self.ax.set_ylabel("BMI Score", color="#cbd5e1", fontsize=9)
        self.ax.set_ylim(min(14, min(bmis) - 2), max(35, max(bmis) + 3))
        self.ax.tick_params(colors="#94a3b8")
        for spine in self.ax.spines.values():
            spine.set_color("#334155")
        self.ax.legend(loc="upper right", facecolor="#0f172a", edgecolor="#334155", labelcolor="#cbd5e1", fontsize=7.5)
        self.fig.tight_layout()
        self.canvas.draw()

if __name__ == "__main__":
    app = BMICalculatorApp()
    app.mainloop()

