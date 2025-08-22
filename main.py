# main.py
import os
import tkinter as tk
from tkinter import messagebox

# Check if config.py and wizard.py are present
try:
    from config import GOOGLE_API_KEY
    from wizard import SetupWizard
    from src.gui import EarthToMinecraftGUI
except ImportError as e:
    messagebox.showerror("Error", f"Missing module: {e}")
    exit(1)

def main():
    # Check if .env exists and API key is valid
    if not os.path.exists(".env") or GOOGLE_API_KEY is None:
        print("🔧 Running first-time setup...")
        wizard = SetupWizard()
        wizard.run()  # Blocks until key is saved
        # Reload env after .env is created
        from dotenv import load_dotenv
        load_dotenv()
        global GOOGLE_API_KEY
        GOOGLE_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")

    if not GOOGLE_API_KEY:
        messagebox.showerror("Fatal", "API key not found even after setup.")
        return

    print("✅ API key loaded. Launching main app...")
    root = tk.Tk()
    app = EarthToMinecraftGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()