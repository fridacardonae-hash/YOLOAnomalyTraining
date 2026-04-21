from ultralytics import YOLO

model = YOLO("resources/exp.onnx")
results = model("test1.jpeg", conf=0.25)
results[0].show()