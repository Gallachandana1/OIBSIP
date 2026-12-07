"""
Cryptographically Secure Password Generator Suite (Advanced GUI)
Track: Python Programming | Task 3
Oasis Infobyte — SIP
Author: Galla Chandana
"""

import sys
import os
import math
import string
import secrets
import tkinter as tk
from tkinter import ttk, messagebox

# Try pyperclip, fallback to Tkinter clipboard
try:
    import pyperclip
    HAS_PYPERCLIP = True
except ImportError:
    HAS_PYPERCLIP = False

AMBIGUOUS_CHARS = "0Ool1I|"

class SecurePasswordGeneratorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("PassShield Pro — Cryptographically Secure Password Generator")
        self.geometry("780x680")
        self.minsize(720, 620)
        self.configure(bg="#07090e")

        # In-memory session history (max 5, never saved to disk for security)
        self.session_history = []

        self.setup_ui()
        self.generate_password()

    def setup_ui(self):
        # Header Banner
        header = tk.Frame(self, bg="#0d121f", height=80, padx=24, pady=14)
        header.pack(fill="x")

        title = tk.Label(header, text="PassShield Pro", font=("Segoe UI", 18, "bold"), fg="#38bdf8", bg="#0d121f")
        title.pack(anchor="w")

        subtitle = tk.Label(header, text="Oasis Infobyte SIP • Python Task 3 • Cryptographic CSPRNG with Entropy Meter", 
                            font=("Segoe UI", 9), fg="#94a3b8", bg="#0d121f")
        subtitle.pack(anchor="w")

        # Main Body Frame
        body = tk.Frame(self, bg="#07090e", padx=24, pady=20)
        body.pack(fill="both", expand=True)

        # Output Card
        output_card = tk.Frame(body, bg="#0e1526", bd=1, relief="ridge", padx=16, pady=16)
        output_card.pack(fill="x", pady=(0, 16))

        tk.Label(output_card, text="GENERATED PASSWORD", font=("Segoe UI", 8, "bold"), fg="#64748b", bg="#0e1526").pack(anchor="w")

        display_row = tk.Frame(output_card, bg="#0e1526")
        display_row.pack(fill="x", pady=(6, 8))

        self.pwd_entry = tk.Entry(display_row, font=("Consolas", 15, "bold"), bg="#070a12", fg="#38bdf8", 
                                  insertbackground="#38bdf8", relief="flat", bd=4)
        self.pwd_entry.pack(side="left", fill="x", expand=True, ipady=6, padx=(0, 10))

        btn_copy = tk.Button(display_row, text="📋 Copy", font=("Segoe UI", 10, "bold"), 
                             bg="#0284c7", fg="#ffffff", activebackground="#0369a1", activeforeground="#ffffff", 
                             relief="flat", cursor="hand2", padx=14, command=self.copy_to_clipboard)
        btn_copy.pack(side="right", ipady=4)

        # Strength Bar & Info
        strength_row = tk.Frame(output_card, bg="#0e1526")
        strength_row.pack(fill="x", pady=(4, 0))

        self.lbl_strength = tk.Label(strength_row, text="Strength: Evaluating...", font=("Segoe UI", 9, "bold"), fg="#10b981", bg="#0e1526")
        self.lbl_strength.pack(side="left")

        self.lbl_entropy = tk.Label(strength_row, text="Entropy: 0 bits", font=("Segoe UI", 8), fg="#94a3b8", bg="#0e1526")
        self.lbl_entropy.pack(side="right")

        # Config Panel
        config_card = tk.Frame(body, bg="#0d121f", bd=1, relief="ridge", padx=18, pady=16)
        config_card.pack(fill="x", pady=(0, 16))

        # Length Slider
        length_header = tk.Frame(config_card, bg="#0d121f")
        length_header.pack(fill="x")
        tk.Label(length_header, text="Password Length (Minimum 8 Enforced):", font=("Segoe UI", 9, "bold"), fg="#cbd5e1", bg="#0d121f").pack(side="left")
        self.lbl_length_val = tk.Label(length_header, text="16 characters", font=("Segoe UI", 10, "bold"), fg="#38bdf8", bg="#0d121f")
        self.lbl_length_val.pack(side="right")

        self.length_scale = tk.Scale(config_card, from_=8, to=64, orient="horizontal", bg="#0d121f", fg="#cbd5e1", 
                                     highlightthickness=0, troughcolor="#1e293b", activebackground="#38bdf8", 
                                     command=self.on_length_change)
        self.length_scale.set(16)
        self.length_scale.pack(fill="x", pady=(4, 14))

        # Checkboxes Grid
        opts_frame = tk.Frame(config_card, bg="#0d121f")
        opts_frame.pack(fill="x")

        self.var_upper = tk.BooleanVar(value=True)
        self.var_lower = tk.BooleanVar(value=True)
        self.var_digits = tk.BooleanVar(value=True)
        self.var_symbols = tk.BooleanVar(value=True)
        self.var_no_ambig = tk.BooleanVar(value=False)

        cb_style = {"bg": "#0d121f", "fg": "#f8fafc", "selectcolor": "#1e293b", "activebackground": "#0d121f", "font": ("Segoe UI", 9)}

        tk.Checkbutton(opts_frame, text="Uppercase Letters (A–Z)", variable=self.var_upper, command=self.generate_password, **cb_style).grid(row=0, column=0, sticky="w", pady=4, padx=(0, 20))
        tk.Checkbutton(opts_frame, text="Lowercase Letters (a–z)", variable=self.var_lower, command=self.generate_password, **cb_style).grid(row=0, column=1, sticky="w", pady=4)
        tk.Checkbutton(opts_frame, text="Digits & Numbers (0–9)", variable=self.var_digits, command=self.generate_password, **cb_style).grid(row=1, column=0, sticky="w", pady=4, padx=(0, 20))
        tk.Checkbutton(opts_frame, text="Special Symbols (!@#$%^&*)", variable=self.var_symbols, command=self.generate_password, **cb_style).grid(row=1, column=1, sticky="w", pady=4)
        tk.Checkbutton(opts_frame, text="Exclude Ambiguous Chars (0, O, l, 1, I, |)", variable=self.var_no_ambig, command=self.generate_password, **cb_style).grid(row=2, column=0, columnspan=2, sticky="w", pady=(6, 0))

        # Generate Button
        btn_gen = tk.Button(body, text="⚡ Generate New Cryptographic Password", font=("Segoe UI", 11, "bold"), 
                            bg="#6366f1", fg="#ffffff", activebackground="#4f46e5", activeforeground="#ffffff", 
                            relief="flat", cursor="hand2", command=self.generate_password)
        btn_gen.pack(fill="x", pady=(0, 16), ipady=8)

        # In-Memory Session History
        history_frame = tk.Frame(body, bg="#0d121f", bd=1, relief="ridge", padx=16, pady=12)
        history_frame.pack(fill="both", expand=True)

        tk.Label(history_frame, text="RECENT SESSION PASSWORDS (IN-MEMORY ONLY)", font=("Segoe UI", 8, "bold"), fg="#64748b", bg="#0d121f").pack(anchor="w", pady=(0, 6))

        self.history_listbox = tk.Listbox(history_frame, font=("Consolas", 10), bg="#070a12", fg="#cbd5e1", 
                                          selectbackground="#1e293b", selectforeground="#38bdf8", relief="flat", bd=2)
        self.history_listbox.pack(fill="both", expand=True)
        self.history_listbox.bind("<Double-Button-1>", self.on_history_click)

    def on_length_change(self, val):
        self.lbl_length_val.config(text=f"{val} characters")
        self.generate_password()

    def generate_password(self):
        length = self.length_scale.get()
        use_upper = self.var_upper.get()
        use_lower = self.var_lower.get()
        use_digits = self.var_digits.get()
        use_symbols = self.var_symbols.get()
        exclude_ambig = self.var_no_ambig.get()

        selected_types = sum([use_upper, use_lower, use_digits, use_symbols])
        if selected_types < 2:
            self.pwd_entry.delete(0, tk.END)
            self.pwd_entry.insert(0, "[Select at least 2 character types]")
            self.lbl_strength.config(text="Strength: Invalid Configuration", fg="#ef4444")
            self.lbl_entropy.config(text="Entropy: 0 bits")
            return

        pools = []
        guaranteed_chars = []

        if use_upper:
            charset = [c for c in string.ascii_uppercase if not (exclude_ambig and c in AMBIGUOUS_CHARS)]
            if charset:
                pools.append(charset)
                guaranteed_chars.append(secrets.choice(charset))

        if use_lower:
            charset = [c for c in string.ascii_lowercase if not (exclude_ambig and c in AMBIGUOUS_CHARS)]
            if charset:
                pools.append(charset)
                guaranteed_chars.append(secrets.choice(charset))

        if use_digits:
            charset = [c for c in string.digits if not (exclude_ambig and c in AMBIGUOUS_CHARS)]
            if charset:
                pools.append(charset)
                guaranteed_chars.append(secrets.choice(charset))

        if use_symbols:
            symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?"
            charset = [c for c in symbols if not (exclude_ambig and c in AMBIGUOUS_CHARS)]
            if charset:
                pools.append(charset)
                guaranteed_chars.append(secrets.choice(charset))

        all_chars = [c for pool in pools for c in pool]
        if not all_chars:
            return

        # Fill remainder using secrets.choice for CSPRNG
        remaining_len = length - len(guaranteed_chars)
        random_chars = [secrets.choice(all_chars) for _ in range(remaining_len)]

        full_list = guaranteed_chars + random_chars
        # Cryptographic shuffle
        for i in range(len(full_list) - 1, 0, -1):
            j = secrets.randbelow(i + 1)
            full_list[i], full_list[j] = full_list[j], full_list[i]

        password = "".join(full_list)

        self.pwd_entry.delete(0, tk.END)
        self.pwd_entry.insert(0, password)

        # Calculate Shannon Entropy
        pool_size = len(all_chars)
        entropy = length * math.log2(pool_size) if pool_size > 0 else 0
        self.update_strength(entropy, length, selected_types)

        # Add to session history
        if password not in self.session_history:
            self.session_history.insert(0, password)
            if len(self.session_history) > 5:
                self.session_history.pop()
            self.refresh_history_ui()

    def update_strength(self, entropy, length, type_count):
        self.lbl_entropy.config(text=f"Entropy: {entropy:.1f} bits (Pool: {type_count} sets)")
        if entropy < 40 or length < 8:
            self.lbl_strength.config(text="Strength: 🔴 WEAK (Vulnerable to brute-force)", fg="#ef4444")
        elif 40 <= entropy < 60:
            self.lbl_strength.config(text="Strength: 🟡 MODERATE (Adequate for standard web logins)", fg="#f59e0b")
        elif 60 <= entropy < 90:
            self.lbl_strength.config(text="Strength: 🟢 STRONG (Recommended for sensitive accounts)", fg="#10b981")
        else:
            self.lbl_strength.config(text="Strength: 💎 MILITARY-GRADE / CRYPTO SECURE", fg="#38bdf8")

    def copy_to_clipboard(self):
        pwd = self.pwd_entry.get().strip()
        if not pwd or pwd.startswith("["):
            return

        if HAS_PYPERCLIP:
            pyperclip.copy(pwd)
        else:
            self.clipboard_clear()
            self.clipboard_append(pwd)
            self.update()

        messagebox.showinfo("Copied!", "Password successfully copied to system clipboard.")

    def on_history_click(self, event):
        selection = self.history_listbox.curselection()
        if selection:
            item = self.history_listbox.get(selection[0])
            self.pwd_entry.delete(0, tk.END)
            self.pwd_entry.insert(0, item)
            self.copy_to_clipboard()

    def refresh_history_ui(self):
        self.history_listbox.delete(0, tk.END)
        for p in self.session_history:
            self.history_listbox.insert(tk.END, p)

if __name__ == "__main__":
    app = SecurePasswordGeneratorApp()
    app.mainloop()

