# terrain.py
import numpy as np
from PIL import Image

class TerrainGenerator:
    def __init__(self, resolution_scale=30):
        self.scale = resolution_scale  # meters per block

    def map_color_to_block(self, r, g, b):
        """Simple heuristic to assign blocks based on satellite color"""
        if r > 200 and g > 200 and b < 100:  # Sand
            return 12
        elif r < 50 and g < 50 and b > 150:  # Water
            return 8
        elif r > 100 and g > 150 and b < 100:  # Grass
            return 2
        else:
            return 1  # Stone

    def generate(self, elevation_data, satellite_img):
        """Generate Minecraft terrain: 3D array [y, x, z] of block IDs"""
        h, w = elevation_data.shape
        max_height = int(elevation_data.max())

        # Create 3D world (Y up, X/Z horizontal)
        world = np.zeros((max_height + 10, h, w), dtype=np.uint16)

        # Convert PIL image to array
        colors = np.array(satellite_img)

        for x in range(w):
            for z in range(h):
                y = int(elevation_data[z, x])
                if y >= len(world): continue

                block_id = self.map_color_to_block(*colors[z, x])
                # Fill ground
                world[y, z, x] = block_id
                for dy in range(1, 4):
                    if y - dy >= 0:
                        world[y - dy, z, x] = 3  # Dirt below
                # Air above
                for dy in range(1, 10):
                    if y + dy < len(world):
                        world[y + dy, z, x] = 0
                # Water level
                if block_id == 8:
                    for dy in range(0, 10):
                        if y - dy >= 0:
                            world[y - dy, z, x] = 8

        return world