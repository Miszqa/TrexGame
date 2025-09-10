import pyautogui
from PIL import ImageGrab
import time

# Coordinates for the detection box (adjust based on your screen)
# These should be just ahead of the dino's position
box = (500, 400, 550, 450)  # (left, top, right, bottom)

def detect_obstacle():
    image = ImageGrab.grab(box)
    gray = image.convert('L')  # Convert to grayscale
    pixels = gray.getdata()
    # If there's a dark pixel, assume it's an obstacle
    return any(pixel < 100 for pixel in pixels)

def jump():
    pyautogui.press('space')

print("Bot starting in 3 seconds...")          
time.sleep(3)

while True:
    if detect_obstacle():
        jump()
        time.sleep(0.1)  # Prevent double jumps
