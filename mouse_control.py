import pyautogui
import math
import uiautomation as auto

class MouseController:

    def __init__(self):

        self.center = None

        # Thresholds (pixels)
        self.deadzone = 25
        self.precision = 50

        # Speed parameters
        self.max_speed = 30
        self.gain = 0.01
        self.exponent = 3


    def set_center(self, nose):
        self.center = nose
        print("Mouse center set to:", self.center)


    def compute_speed(self, delta):
        """
        Convert nose displacement into cursor speed.
        """
        distance = abs(delta)

        # Zone 1 - Dead zone
        if distance < self.deadzone:
            return 0

        # Zone 2 - Precision
        elif distance < self.precision:

            # Remove the deadzone so motion starts smoothly
            effective = distance - self.deadzone
            speed = 8 * math.tanh(effective / 15)

        # Zone 3 - Fast movement
        else:

            effective = distance - self.precision
            speed = (8 + self.gain * (effective ** self.exponent))

        # Restore sign
        if delta < 0:
            speed = -speed

        # Clamp speed
        speed = max(-self.max_speed, min(self.max_speed, speed))

        return speed

    def get_zone(self, distance):

        if distance < self.deadzone:
            return "deadzone"

        elif distance < self.precision:
            return "precision"

        else:
            return "fast"


    def over_clickable_element(self):

        x, y = pyautogui.position()

        element = auto.ControlFromPoint(x, y)

        clickable = {
            "ButtonControl",
            "HyperlinkControl",
            "MenuItemControl",
            "TabItemControl"
        }

        return element.ControlTypeName in clickable

    def move(self, nose):

        if self.center is None:
            return

        cx, cy = self.center
        x, y = nose

        dx = x - cx
        dy = y - cy

        speed_x = self.compute_speed(dx)
        speed_y = self.compute_speed(dy)

        distance = math.sqrt(dx**2 + dy**2)
        in_precision = self.deadzone < distance < self.precision
        if in_precision and self.over_clickable_element():
            speed_x *= 0.4
            speed_y *= 0.4

        pyautogui.moveRel(
            int(speed_x),
            int(speed_y),
            duration=0
        )

    def click(self):
        pyautogui.click()