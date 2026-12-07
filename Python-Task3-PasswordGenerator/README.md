# Python-Task3-PasswordGenerator — Cryptographically Secure Password Suite

> **Oasis Infobyte — SIP (Internship Program)**  
> **Track:** Python Programming  
> **Task 3:** Random Password Generator (Beginner & Advanced Tier)  
> **Intern Name:** Galla Chandana  
> **College:** Sri Venkateswara College of Engineering and Technology (SVCET), Chittoor  

---

## 📌 Project Overview
A cryptographically secure password generator built with Python's hardware-backed `secrets` CSPRNG (Cryptographically Secure Pseudo-Random Number Generator). Enforces strict cybersecurity requirements including character diversity guarantees, Shannon entropy evaluation, one-click clipboard copying, and memory-safe session tracking.

---

## 🚀 How to Run

### 1. Graphical User Interface (Advanced Tier)
```bash
python password_generator_gui.py
```

### 2. Command-Line Version (Beginner Tier)
```bash
python password_generator_cli.py
```

---

## 🛠️ Tech Stack & Security
* **Cryptographic Engine:** Python `secrets` module (System-level entropy `/dev/urandom` on POSIX / `CryptGenRandom` on Windows) — avoids weak PRNGs like `random`.
* **GUI Framework:** `tkinter` & `ttk` with responsive dark aesthetic.
* **Clipboard Integration:** Automatic cross-platform clipboard buffer via `pyperclip` / Tkinter backend.
* **Information Theory:** Shannon Entropy calculation:
  $$\text{Entropy (bits)} = L \times \log_2(N)$$
  Where $L$ is the length and $N$ is the character set pool size.

---

## ✅ Completed Feature Checklist
| Feature | Tier | Status | Implementation Details |
| :--- | :---: | :---: | :--- |
| **Length Control (Min 8)** | Beginner | Completed | Enforces minimum 8-character threshold to guard against dictionary attacks. |
| **Character Selection** | Beginner | Completed | Supports Uppercase, Lowercase, Numbers, and Symbols (minimum 2 sets enforced). |
| **CSPRNG Generation** | Advanced | Completed | Powered by Python `secrets` module for high-entropy non-predictable generation. |
| **Character Guarantees** | Advanced | Completed | Algorithm guarantees at least one character from every active selected set. |
| **Entropy & Strength Bar** | Advanced | Completed | Live classification: Weak (<40b), Moderate (40-60b), Strong (60-90b), Military-Grade (>90b). |
| **Exclude Ambiguous Chars** | Advanced | Completed | Checkbox filters confusing visual glyphs: `0`, `O`, `o`, `1`, `l`, `I`, `|`. |
| **Clipboard Copying** | Advanced | Completed | One-click button copies directly to OS clipboard. |
| **In-Memory History** | Advanced | Completed | Holds the last 5 session passwords in RAM only; strictly never written to disk for zero credential leakage. |

---

## 🎥 LinkedIn Video Demo Guidelines
1. **Title Card (First 2 Seconds):**
   * **Full Name:** Galla Chandana
   * **Assigned Track:** Python Programming
   * **Task Title:** Task 3 - Cryptographic Password Generator (PassShield Pro)
2. **Walkthrough Content:**
   * Run `password_generator_gui.py`.
   * Drag the length slider from 8 to 24 characters and show how Shannon entropy updates in real time.
   * Toggle checkboxes (disable/enable numbers and symbols) to showcase dynamic pool adjustment.
   * Click "📋 Copy" and paste into a notepad or terminal to verify clipboard functionality.
   * Double-click a previous password from the session history list to recall it.
3. **LinkedIn Tags:** Tag **@Oasis Infobyte** with `#oasisinfobyte #python #cybersecurity #tkinter #cryptography #internship`.

