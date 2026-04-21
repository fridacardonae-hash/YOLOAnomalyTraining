from ultralytics import YOLO

# Load a model
model = YOLO("weights/exp.pt")  # load a custom-trained model

# Export the model
model.export(format="onnx")