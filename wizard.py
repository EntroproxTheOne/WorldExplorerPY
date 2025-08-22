# wizard.py
import os
import tkinter as tk
from tkinter import messagebox, ttk
import requests
from config import GOOGLE_MAPS_STATIC

API_TEST_URL = (
    f"{GOOGLE_MAPS_STATIC}?center=34.0522,-118.2437&zoom=13&size=100x100"
    "&maptype=roadmap&key={key}&sensor=false"
)

class SetupWizard:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🌍 Minecraft Earth Builder - Setup")
        self.root.geometry("500x300")
        self.root.resizable(False, False)
        self.create_widgets()

    def create_widgets(self):
        tk.Label(self.root, text="Welcome to Minecraft Earth Builder!", font=("Helvetica", 14, "bold")).pack(pady=20)
        tk.Label(self.root, text="Please enter your Google Maps Static API Key:").pack(pady=5)

        self.key_var = tk.StringVar()
        entry = tk.Entry(self.root, textvariable=self.key_var, width=50, show="*")
        entry.pack(pady=10)

        tk.Button(self.root, text="Show/Hide", command=self.toggle_visibility).pack()
        tk.Button(self.root, text="Verify & Save", command=self.verify_key).pack(pady=20)

        self.instructions = tk.Label(self.root, text="", justify="left", font=("Courier", 9), fg="gray")
        self.instructions.pack(pady=10)
        self.show_instructions()

    def toggle_visibility(self):
        current = self.key_var.get()
        if self.key_var.get() == current:
            entry = self.root.focus_get()
            if entry['show'] == '*':
                entry['show'] = ''
            else:
                entry['show'] = '*'

    def show_instructions(self):
        text = (
            "How to get a Google Maps API Key:\n"
            "1. Go to https://console.cloud.google.com/\n"
            "2. Create a project or select one\n"
            "3. Enable 'Maps Static API'\n"
            "4. Go to Credentials → Create API Key\n"
            "5. Copy it here and click 'Verify & Save'"
        )
        self.instructions.config(text=text)

    def verify_key(self):
        api_key = self.key_var.get().strip()
        if not api_key:
            messagebox.showerror("Error", "API key cannot be empty.")
            return

        try:
            test_url = API_TEST_URL.format(key=api_key)
            response = requests.get(test_url, timeout=10)

            if response.status_code == 200:
                # Save to .env
                with open(".env", "w") as f:
                    f.write(f"GOOGLE_MAPS_API_KEY={api_key}\n")
                messagebox.showinfo("Success", "✅ API key is valid and saved!")
                self.root.destroy()
            elif response.status_code == 403:
                messagebox.showerror("Error 69", "Invalid API key.\n\nDetails: The key was rejected by Google.\n"
                                                "Make sure:\n- The API is enabled\n- No billing issues\n- Key not restricted.")
            elif response.status_code == 400:
                messagebox.showerror("Error", "Bad request. Check if the key format is correct.")
            else:
                messagebox.showerror("Error", f"HTTP {response.status_code}: {response.reason}")
        except requests.exceptions.RequestException as e:
            messagebox.showerror("Network Error", f"Could not connect to Google:\n{str(e)}")

    def run(self):
        self.root.mainloop()