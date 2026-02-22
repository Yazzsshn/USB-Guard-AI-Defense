import time
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode
from adafruit_hid.keyboard_layout_us import KeyboardLayoutUS
kbd = Keyboard(usb_hid.devices)
layout = KeyboardLayoutUS(kbd)
time.sleep(2)
kbd.press(Keycode.GUI, Keycode.R)
kbd.release_all()
time.sleep(0.5)
layout.write("notepad")
kbd.send(Keycode.ENTER)
time.sleep(1)
layout.write("Hi buddy! \n")
layout.write("This is a BADUSB similation made with raspberry pi pico. \n")
layout.write("Looks like you have an security vulnerability i suggest to fix it :)")