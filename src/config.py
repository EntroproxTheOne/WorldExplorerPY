# config.py
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")

# Data sources
ELEVATION_SOURCE = "https://portal.opentopography.org/API/globaldem?demtype=SRTMGL1&outputFormat=GTiff"
GOOGLE_MAPS_STATIC = "https://maps.googleapis.com/maps/api/staticmap"

# Block mappings
BLOCKS = {
    'air': 0,
    'grass': 2,
    'dirt': 3,
    'stone': 1,
    'water': 8,
    'sand': 12,
    'snow': 78
}

RESOLUTIONS = {
    '1:30': 30,
    '1:50': 50,
    '1:100': 100,
    '1:500': 500
}