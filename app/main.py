import tkinter as tk
import serial
import json
import serial.tools.list_ports

ports = serial.tools.list_ports.comports()
for port in ports:
    print(f"Port: {port.device}")
    print(f"Description: {port.description}")
    print(f"Hardware ID: {port.hwid}")
    print("-" * 50)


class GUI:
    def __init__(self):
        self.root = tk.Tk()
        self.ser = serial.Serial(
            port='/dev/cu.usbmodem11101',  # Linux/Mac
            # port='COM3',        # Windows
            baudrate=9600,
        )
        self.key_data = {
            "w": {"speed_top_left": 25, "speed_top_right": 25, "speed_bottom_left": 25, "speed_bottom_right": 25, },
            "a": {"speed_top_left": 25, "speed_top_right": 25, "speed_bottom_left": 25, "speed_bottom_right": 25, },
            "s": {"speed_top_left": 25, "speed_top_right": 25, "speed_bottom_left": 25, "speed_bottom_right": 25, },
            "d": {"speed_top_left": 25, "speed_top_right": 25, "speed_bottom_left": 25, "speed_bottom_right": 25, },
        }
        self.root.bind('<KeyPress-w>', lambda e: self.key_handler('w'))
        self.root.bind('<KeyPress-a>', lambda e: self.key_handler('a'))
        self.root.bind('<KeyPress-s>', lambda e: self.key_handler('s'))
        self.root.bind('<KeyPress-d>', lambda e: self.key_handler('d'))
        self.root.focus_set()

    def run(self):
        self.root.mainloop()
        self.ser.close()

    def key_handler(self, key):
        print(f"{key} press")
        data = self.key_data[key]
        self.ser.write(json.dumps(data).encode())


if __name__ == "__main__":
    app = GUI()
    app.run()