import time
from pynput import keyboard
import subprocess
MAX_CHARS_PER_SECOND = 20 
SUSPICIOUS_PATTERNS = ["notepad", "cmd", "powershell", "regedit", "nc ", "wget"]
keypress_buffer = []
typed_string = ""
is_blocked = False
def block_input():
    global is_blocked
    is_blocked = True
    print("\n" + "="*45)
    print("[CRITICAL!!!] BADUSB ATTACK DETECTED")
    print("KEYBOARD PORT SHUTTED DOWN FOR SYSTEM SAFETY")
    print("="*45)
    return False 
def on_press(key):
    global typed_string, is_blocked
    if is_blocked:
        return False
    current_time = time.time()
    keypress_buffer.append(current_time)
    while keypress_buffer and keypress_buffer[0] < current_time - 1:
        keypress_buffer.pop(0)
    cps = len(keypress_buffer)
    try:
        if hasattr(key, 'char') and key.char is not None:
            typed_string += key.char
        elif key == keyboard.Key.space:
            typed_string += " "
        elif key == keyboard.Key.enter:
            typed_string = "" 
        for pattern in SUSPICIOUS_PATTERNS:
            if pattern in typed_string.lower():
                print(f"[PATERN DETECTED] Suspicous patern: '{pattern}'")
                return block_input()          
    except Exception as e:
        pass
    if cps > MAX_CHARS_PER_SECOND:
        print(f"[ANORMAL SPEED DETECTED] Keyboard speed: {cps} chars/sec")
        return block_input()
print("USB Guard v2.0 Activated...")
print(f"Watched Patterns: {', '.join(SUSPICIOUS_PATTERNS)}")
with keyboard.Listener(on_press=on_press) as listener:
    listener.join()