import threading
import time
from pynput import mouse, keyboard
from pynput.mouse import Button, Controller as MouseController
from pynput.keyboard import Key, KeyCode, Listener as KeyboardListener


INTERVALO    = 0.1   
TECLA_TOGGLE = 'l'   

mouse_ctrl = MouseController()
ativo = False
lock = threading.Lock()


def click_loop():
    """Keeps clicking while `ativo` is True."""
    while True:
        with lock:
            running = ativo
        if running:
            mouse_ctrl.click(Button.left, 1)
            time.sleep(INTERVALO)
        else:
            time.sleep(0.05) 


def on_press(key):
    global ativo
    char = getattr(key, 'char', None)
    if char and char.lower() == TECLA_TOGGLE:
        with lock:
            ativo = not ativo
        state = "ACTIVE" if ativo else "INACTIVE"
        pos = mouse_ctrl.position
        print(f"[AutoClicker] {state}  |  position: {pos}  |  interval: {INTERVALO}s")


def main():
    print("=" * 50)
    print("  AutoClicker Python")
    print(f"  Toggle key : [{TECLA_TOGGLE.upper()}]")
    print(f"  Interval   : {INTERVALO}s")
    print("  Point your mouse and press L to start.")
    print("  Ctrl+C in the terminal to quit.")
    print("=" * 50)

    t = threading.Thread(target=click_loop, daemon=True)
    t.start()

    with KeyboardListener(on_press=on_press) as listener:
        try:
            listener.join()
        except KeyboardInterrupt:
            print("\nQuitting...")


if __name__ == "__main__":
    main()
