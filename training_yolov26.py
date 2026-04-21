from ultralytics import YOLO
from ultralytics import settings
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("ULTRALYTICS_API_KEY")
print(api_key)

settings.update({"api_key": api_key})
model = YOLO("yolo26n.pt")
model.train(
    data="ul://frida-cardona/datasets/mesh",
    epochs=100,
    imgsz=640,
    project="frida-cardona/meshdetection",
    name="experiment-1"
)