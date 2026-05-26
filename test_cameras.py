import cv2

def test_cameras():
    print("Testing cameras...")
    for i in range(5):
        print(f"\n--- Testing index {i} ---")
        # Try default
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            ret, frame = cap.read()
            print(f"Default backend at index {i}: isOpened={cap.isOpened()}, read={ret}")
            cap.release()
        else:
            print(f"Default backend at index {i}: Failed to open")
            
        # Try DSHOW
        cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)
        if cap.isOpened():
            ret, frame = cap.read()
            print(f"DSHOW backend at index {i}: isOpened={cap.isOpened()}, read={ret}")
            cap.release()
        else:
            print(f"DSHOW backend at index {i}: Failed to open")

if __name__ == "__main__":
    test_cameras()
