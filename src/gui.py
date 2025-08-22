# gui.py
import tkinter as tk
from tkinter import ttk, messagebox
from src.downloader import DataDownloader
from src.terrain import TerrainGenerator
from src.exporter import MinecraftExporter
import threading

class EarthToMinecraftGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🌍 Earth to Minecraft Builder")
        self.root.geometry("500x400")

        self.setup_ui()

    def setup_ui(self):
        tk.Label(self.root, text="Latitude:").pack(pady=5)
        self.lat_entry = tk.Entry(self.root)
        self.lat_entry.insert(0, "34.0522")  # LA default
        self.lat_entry.pack()

        tk.Label(self.root, text="Longitude:").pack(pady=5)
        self.lon_entry = tk.Entry(self.root)
        self.lon_entry.insert(0, "-118.2437")
        self.lon_entry.pack()

        tk.Label(self.root, text="Resolution:").pack(pady=5)
        self.resolution = ttk.Combobox(self.root, values=["1:30", "1:50", "1:100", "1:500"])
        self.resolution.set("1:30")
        self.resolution.pack()

        tk.Label(self.root, text="Minecraft Version:").pack(pady=5)
        self.version = ttk.Combobox(self.root, values=["1.12", "1.16", "1.20"])
        self.version.set("1.20")
        self.version.pack()

        tk.Button(self.root, text="Generate", command=self.start_generation).pack(pady=20)

        self.progress = tk.Label(self.root, text="")
        self.progress.pack()

    def start_generation(self):
        threading.Thread(target=self.generate_world).start()

    def generate_world(self):
        try:
            lat = float(self.lat_entry.get())
            lon = float(self.lon_entry.get())
            res_key = self.resolution.get()
            scale = {'1:30': 30, '1:50': 50, '1:100': 100, '1:500': 500}[res_key]
            version = self.version.get()

            self.progress.config(text="Downloading data...")

            downloader = DataDownloader(GOOGLE_API_KEY)
            elev = downloader.get_elevation_tile(lat, lon)
            sat_img = downloader.get_satellite_image(lat, lon)

            self.progress.config(text="Generating terrain...")

            generator = TerrainGenerator(scale)
            world_array = generator.generate(elev, sat_img)

            exporter = MinecraftExporter(version)
            out_dir = f"output/worlds/mc_{lat:.2f}_{lon:.2f}"
            os.makedirs(out_dir, exist_ok=True)
            exporter.save_to_java(world_array, out_dir)
            exporter.save_to_bedrock(world_array, f"{out_dir}.mcworld")

            self.progress.config(text="Done!")
            messagebox.showinfo("Success", f"World exported to {out_dir} and {out_dir}.mcworld")

        except Exception as e:
            messagebox.showerror("Error", str(e))