import os
import glob
import json
import cv2
from ultralytics import YOLO

# Create output folders
os.makedirs("outputs/annotated_images", exist_ok=True)

# Load YOLO model
model = YOLO("yolov8n.pt")

# Base class
class DetectedObject:
    def __init__(self, label, color, size, position):
        self.label = label
        self.color = color
        self.size = size
        self.position = position

    def to_dict(self):
        return {
            "label": self.label,
            "color": self.color,
            "size": self.size,
            "position": self.position
        }

    def __repr__(self):
        return f"{self.label}: {self.color}, {self.size}, {self.position}"


# Create a subclass for each detected label
object_classes = {}

def get_object_class(label):
    if label not in object_classes:
        object_classes[label] = type(
            label.capitalize() + "Object",
            (DetectedObject,),
            {}
        )
    return object_classes[label]


all_objects = []

# Read all images
image_files = []
for extension in ["jpg", "jpeg", "png", "webp"]:
    image_files.extend(glob.glob("images/*." + extension))

print("Images found:", len(image_files))

for image_path in image_files:

    image = cv2.imread(image_path)

    if image is None:
        print("Could not read:", image_path)
        continue

    results = model(image, conf=0.10, imgsz=1600)

    for result in results:
        for box in result.boxes:

            label = model.names[int(box.cls[0])]
            confidence = float(box.conf[0])

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            width = x2 - x1
            height = y2 - y1

            size = width * height

            center_x = (x1 + x2) // 2
            center_y = (y1 + y2) // 2

            position = f"x={center_x}, y={center_y}"

            object_image = image[y1:y2, x1:x2]

            if object_image.size > 0:
                average_color = object_image.mean(axis=(0, 1))
                color = [
                    int(average_color[2]),
                    int(average_color[1]),
                    int(average_color[0])
                ]
            else:
                color = [0, 0, 0]

            ObjectClass = get_object_class(label)

            detected = ObjectClass(
                label, color, size, position
            )

            all_objects.append({
                "image": os.path.basename(image_path),
                "confidence": confidence,
                **detected.to_dict()
            })

            print(detected)

    # Save annotated image
    annotated = results[0].plot()
    output_name = os.path.splitext(os.path.basename(image_path))[0]
    cv2.imwrite(
        "outputs/annotated_images/" + output_name + ".jpg",
        annotated
    )

# Save detected objects
with open("outputs/image_objects.json", "w", encoding="utf-8") as file:
    json.dump(all_objects, file, ensure_ascii=False, indent=4)

print("Image processing completed!")
print("Total objects detected:", len(all_objects))