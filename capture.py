import os
import time
import picamera
import datetime

print("Starting to capture images from pi camera")

# Create the images folder if it doesn't exist
if not os.path.exists("images"):
    os.makedirs("images")

# Initialize the camera
camera = picamera.PiCamera()

try:
    while True:
        # Capture an image with milliseconds in timestamp
        timestamp = str(datetime.datetime.now())
        timestamp = timestamp.replace(' ', '_').replace('-', '_').replace(':', '_').replace('.', '_')
        image_path = f"images/image__{timestamp}.jpg"
        camera.capture(image_path)

        # Wait for interval
        time.sleep(0.16)

except KeyboardInterrupt:
    print("Image capture stopped by user.")

finally:
    # Clean up
    camera.close()

