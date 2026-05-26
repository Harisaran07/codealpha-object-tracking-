import cv2
import argparse
from ultralytics import YOLO

def main():
    parser = argparse.ArgumentParser(description="Object Detection and Tracking using YOLOv8")
    parser.add_argument("--source", type=str, default="0", help="Video source (0 for webcam, or path to video file)")
    parser.add_argument("--tracker", type=str, default="botsort.yaml", choices=["botsort.yaml", "bytetrack.yaml"], help="Tracker type")
    args = parser.parse_args()

    # Load the pre-trained YOLOv8 model
    print("Loading YOLOv8 model...")
    model = YOLO('yolov8n.pt')
    
    # Process the source argument
    source = int(args.source) if args.source.isdigit() else args.source
    
    # Open video capture
    print(f"Opening video source: {source}")
    cap = cv2.VideoCapture(source)
    
    if not cap.isOpened():
        print(f"Error: Could not open video source {source}.")
        return

    print("Starting video stream. Press 'q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("End of video stream or failed to grab frame.")
            break
            
        # Run YOLOv8 tracking on the frame, persisting tracks between frames
        # The tracker assigns an ID to each detected object and tracks it across frames
        results = model.track(frame, persist=True, tracker=args.tracker, verbose=False)
        
        # Visualize the results on the frame (draws bounding boxes, labels, and tracking IDs)
        annotated_frame = results[0].plot()
        
        # Display the annotated frame
        cv2.imshow("Object Detection and Tracking", annotated_frame)
        
        # Break the loop if 'q' is pressed
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Release the video capture object and close the display window
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
