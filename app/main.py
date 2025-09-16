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
        self.root.bind('w', lambda e : self.w_key_handler())
        self.root.bind('a', lambda e : self.a_key_handler())
        self.root.bind('s', lambda e : self.s_key_handler())
        self.root.bind('d', lambda e : self.d_key_handler())
        self.root.focus_set()

    def run(self):
        self.root.mainloop()
        self.ser.close()

    def w_key_handler(self):
        print(f"w pressed")
        data = {
            "speed_top_left": 25,
            "speed_top_right": 25,
            "speed_bottom_left": 25,
            "speed_bottom_right": 25,
            }
        self.ser.write(json.dumps(data).encode())

    def a_key_handler(self):
        print(f"a pressed")
        data = {
            "speed_top_left": 25,
            "speed_top_right": 25,
            "speed_bottom_left": 25,
            "speed_bottom_right": 25,
            }
        self.ser.write(json.dumps(data).encode())

    def s_key_handler(self):
        print(f"s pressed")
        data = {
            "speed_top_left": 25,
            "speed_top_right": 25,
            "speed_bottom_left": 25,
            "speed_bottom_right": 25,
            }
        self.ser.write(json.dumps(data).encode())

    def d_key_handler(self):
        print(f"d pressed")
        data = {
            "speed_top_left": 25,
            "speed_top_right": 25,
            "speed_bottom_left": 25,
            "speed_bottom_right": 25,
            }
        self.ser.write(json.dumps(data).encode())


if __name__ == "__main__":
    app = GUI()
    app.run()

