import onnxruntime as ort
import cv2
import numpy as np 

session = ort.InferenceSession("exp.onnx")

img = cv2.imread("test4.jpeg")
h, w, _ =img.shape
img_resized = cv2.resize(img, (640,640))

img_input = img_resized /255.0
img_input = np.transpose(img_input,(2,0,1))
img_input = np.expand_dims(img_input, axis=0).astype(np.float32)

input_name = session.get_inputs()[0].name
outputs = session.run(None, {input_name: img_input})

pred = outputs[0][0]
pred = np.transpose(pred)

conf_threshold = 0.25

boxes = []
scores = []
class_ids = []

for det in pred:
    x,y,w_box, h_box = det[:4]
    class_scores = det[4:]
    
    class_id = np.argmax(class_scores)
    score = class_scores[class_id]
    
    if score > conf_threshold:
        x1 = int((x - w_box / 2) * w / 640) 
        y1 = int((y - h_box / 2) * h / 640)
        x2 = int((x + w_box / 2) * w / 640)
        y2 = int((y + h_box / 2) * h / 640)
        
        boxes.append([x1, y1, x2, y2])
        scores.append(float(score))
        class_ids.append(class_id)

indices = cv2.dnn.NMSBoxes(
    bboxes=[ [b[0], b[1], b[2]-b[0], b[3]-b[1]] for b in boxes],
    scores = scores,
    score_threshold=conf_threshold,
    nms_threshold=0.45
)

for i in indices:
    i = i[0] if isinstance(i, (list, tuple, np.ndarray)) else i
    x1, y1, x2, y2 = boxes[i]
    
    cv2.rectangle(img, (x1,y1), (x2,y2), (0,255,0), 2)
    cv2.putText(img, f"{scores[i]:2f}", (x1,y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,255,0), 2)
    
cv2.imshow("Result", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
        
