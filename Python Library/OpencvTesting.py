import numpy as np
import cv2

# Create a large virtual canvas (scrollable area)
canvas_height = 1500  # Large height for vertical scrolling
canvas_width = 2000   # Large width for horizontal scrolling
canvas = np.zeros((canvas_height, canvas_width, 3), dtype=np.uint8)

# Get screen resolution
screen_width = 1920  # Set according to your screen resolution
screen_height = 1080

# Define viewport size (matches screen size)
viewport_width = screen_width
viewport_height = screen_height

scroll_x = 0  # Horizontal scroll position
scroll_y = 0  # Vertical scroll position
drawing = False
ix, iy = -1, -1  # Store last point

def mouse_event(event, x, y, flags, param):
    """Handles drawing and scrolling"""
    global drawing, ix, iy, canvas, scroll_y, scroll_x

    adjusted_x = x + scroll_x  # Adjust X based on horizontal scroll
    adjusted_y = y + scroll_y  # Adjust Y based on vertical scroll

    # Drawing logic
    if event == 1:  # Left mouse button down (cv2.EVENT_LBUTTONDOWN)
        drawing = True
        ix, iy = adjusted_x, adjusted_y  # Store the starting point

    elif event == 0 and drawing:  # Mouse move (cv2.EVENT_MOUSEMOVE)
        if ix != -1 and iy != -1:
            cv2.line(canvas, (ix, iy), (adjusted_x, adjusted_y), (255, 255, 255), 5)  # Draw smoothly
        ix, iy = adjusted_x, adjusted_y  # Update last point

    elif event == 4:  # Left mouse button up (cv2.EVENT_LBUTTONUP)
        drawing = False
        ix, iy = -1, -1  # Reset last point

    # Scrolling logic
    elif event == cv2.EVENT_MOUSEWHEEL:
        if flags > 0:  # Scroll up
            scroll_y = max(0, scroll_y - 50)
        else:  # Scroll down
            scroll_y = min(canvas_height - viewport_height, scroll_y + 50)

    # Horizontal scrolling (Shift + Mouse Wheel)
    elif event == cv2.EVENT_MOUSEHWHEEL:
        if flags > 0:  # Scroll left
            scroll_x = max(0, scroll_x - 50)
        else:  # Scroll right
            scroll_x = min(canvas_width - viewport_width, scroll_x + 50)

# Create a named window and set it to full screen
cv2.namedWindow("Scrollable Notes", cv2.WINDOW_NORMAL)
cv2.setWindowProperty("Scrollable Notes", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
cv2.setMouseCallback("Scrollable Notes", mouse_event)

while True:
    # Show only the scrolled part of the canvas
    visible_canvas = canvas[scroll_y:scroll_y + viewport_height, scroll_x:scroll_x + viewport_width]

    cv2.imshow("Scrollable Notes", visible_canvas)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('x'):  # Exit on 'x' key
        break
    elif key == ord('w'):  # Scroll up
        scroll_y = max(0, scroll_y - 50)
    elif key == ord('s'):  # Scroll down
        scroll_y = min(canvas_height - viewport_height, scroll_y + 50)
    elif key == ord('a'):  # Scroll left
        scroll_x = max(0, scroll_x - 50)
    elif key == ord('d'):  # Scroll right
        scroll_x = min(canvas_width - viewport_width, scroll_x + 50)

cv2.destroyAllWindows()
