import os
import sys
import tkinter as tk
from tkinter import filedialog
import cv2

sys.path.insert(0, r"A:\Users\-\code")
from utils import *


def show(value):
    for name, val in globals().items():
        if val is value:
            print(f"{name} = {value}")
            return
    print(value)


drive = os.path.splitdrive(os.getcwd())[0]
cwd = os.getcwd()
files = os.listdir(cwd)

root = tk.Tk()
root.withdraw()
mp4 = filedialog.askopenfilename(
    title="Select MP4 video",
    filetypes=[("MP4 files", "*.mp4"), ("All files", "*.*")],
)
root.destroy()

if not mp4:
    print("No video selected.")
    sys.exit()

output_dir = os.path.splitext(mp4)[0]
os.makedirs(output_dir, exist_ok=True)

cap = cv2.VideoCapture(mp4)
fps = cap.get(cv2.CAP_PROP_FPS)
if not fps or fps <= 0:
    fps = 30

frame_number = 0
while True:
    success, frame = cap.read()
    if not success:
        break
    filename = os.path.join(output_dir, f"frame_{frame_number:06d}.jpg")
    cv2.imwrite(filename, frame)
    frame_number += 1
    print("frame_number", frame_number)
cap.release()
print(f"Saved {frame_number} frames to {output_dir}/")

valid_exts = (".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".webp")
frames = sorted(
    [f for f in os.listdir(output_dir) if f.lower().endswith(valid_exts)],
    reverse=True,
)

if not frames:
    print("No frames found to reverse.")
    sys.exit()

first_frame = cv2.imread(os.path.join(output_dir, frames[0]))
if first_frame is None:
    print("Could not read first frame.")
    sys.exit()

height, width = first_frame.shape[:2]
output_video = f"{output_dir}_reversed.mp4"
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
video = cv2.VideoWriter(output_video, fourcc, fps, (width, height))

for frame_name in frames:
    image = cv2.imread(os.path.join(output_dir, frame_name))
    if image is None:
        continue
    image = cv2.resize(image, (width, height))
    video.write(image)
    print("writing reversed:", frame_name)

video.release()
print(f"Created {output_video} from {len(frames)} frames.")
os.startfile(output_video)