from ultralytics import YOLO
import cv2

def helmet(img_path):
    model = YOLO('best.pt')  

    results = model(img_path)
    img = cv2.imread(img_path)

    helmet_count = 0
    no_helmet_count = 0

    for r in results:
        for box in r.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            conf = float(box.conf[0])
            cls_id = int(box.cls[0])
            cls_name = model.names[cls_id]

            # Count detections
            if cls_name.lower() == "with helmet":
                helmet_count += 1
            elif cls_name.lower() == "no helmet":
                no_helmet_count += 1

            # Draw bounding box and label
            cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
            label = f"{cls_name} {conf:.2f}"
            cv2.putText(img, label, (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    # Show image in a window
    #cv2.imshow("Helmet Detection", img)
    #print(f"With Helmet: {helmet_count}, No Helmet: {no_helmet_count}")
    #cv2.waitKey(0)
    #cv2.destroyAllWindows()

    return img, helmet_count, no_helmet_count