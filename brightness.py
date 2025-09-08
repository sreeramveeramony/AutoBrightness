import cv2
import screen_brightness_control as sbc
import ctypes
import time

def get_average_brightness(frame):
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    return gray_frame.mean()

def adjust_brightness_based_on_ambient(average_brightness):
    adjusted_brightness = average_brightness * 2.5
    adjusted_brightness = min(adjusted_brightness, 255)

    new_brightness = int((adjusted_brightness / 255) * 80 + 20)
    new_brightness = max(20, min(new_brightness, 100))

    current_brightness = sbc.get_brightness()[0]
    if abs(new_brightness - current_brightness) >= 2:  # Prevent flicker
        sbc.set_brightness(new_brightness)
        print(f"Set screen brightness to: {new_brightness}%")

def show_error_message(message):
    ctypes.windll.user32.MessageBoxW(0, message, "Error", 0x10)

def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        show_error_message("Could not open video device.")
        return

    try:
        while True:  # Run until Ctrl+C
            ret, frame = cap.read()
            if not ret:
                show_error_message("Could not read frame.")
                break

            average_brightness = get_average_brightness(frame)
            adjust_brightness_based_on_ambient(average_brightness)
            time.sleep(1)  # Adjust frequency as needed

    except KeyboardInterrupt:
        print("Exiting...")

    finally:
        cap.release()

if __name__ == "__main__":
    main()
