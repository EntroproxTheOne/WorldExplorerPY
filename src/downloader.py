# downloader.py
import requests
import numpy as np
from io import BytesIO
from PIL import Image
import urllib

class DataDownloader:
    def __init__(self, api_key):
        self.api_key = api_key

    def get_elevation_tile(self, lat, lon):
        """Download SRTM elevation data (simplified; in practice use .hgt or OTF)"""
        # This is a placeholder. Real impl uses OpenTopography or local .hgt files
        # For demo, simulate elevation with noise
        np.random.seed(abs(hash(f"{lat},{lon}") % 10**8))
        return np.random.randint(0, 100, size=(100, 100)) + int(50 * np.sin(lat * 0.1))

    def get_satellite_image(self, lat, lon, zoom=15, size="640x640"):
        url = (f"{GOOGLE_MAPS_STATIC}?center={lat},{lon}&zoom={zoom}&size={size}"
               f"&maptype=satellite&key={self.api_key}")
        response = requests.get(url)
        img = Image.open(BytesIO(response.content))
        return img.resize((64, 64))  # Downscale to match terrain grid