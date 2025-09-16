from ultralytics import YOLO

class ObjectIdentifier:
    def __init__(self, model_path="yolov8n.pt"):

        self.model = YOLO(model_path)

    def identify(self, image_path):
        results = self.model(image_path)  
        objects = []
        for result in results:
            for box in result.boxes:
                cls_id = int(box.cls[0])
                label = result.names[cls_id]
                objects.append(label)
        return list(set(objects)) if objects else ["No objects detected"]
