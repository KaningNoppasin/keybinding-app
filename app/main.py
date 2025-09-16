import tkinter as tk
import serial
import json
import serial.tools.list_ports
ser = serial.Serial(
    port='/dev/cu.usbmodem11101',  # Linux/Mac
    # port='COM3',        # Windows
    baudrate=9600,
    )
ports = serial.tools.list_ports.comports()
for port in ports:
    print(f"Port: {port.device}")
    print(f"Description: {port.description}")
    print(f"Hardware ID: {port.hwid}")
    print("-" * 50)

def w_key_handler(event):
    print(f"w pressed")
    data = {
        "speed_top_left": 25,
        "speed_top_right": 25,
        "speed_bottom_left": 25,
        "speed_bottom_right": 25,
        }
    # ser.write(json.dumps(data).encode())

def a_key_handler(event):
    print(f"a pressed")
    data = {
        "speed_top_left": 25,
        "speed_top_right": 25,
        "speed_bottom_left": 25,
        "speed_bottom_right": 25,
        }
    # ser.write(json.dumps(data).encode())

def s_key_handler(event):
    print(f"s pressed")
    data = {
        "speed_top_left": 25,
        "speed_top_right": 25,
        "speed_bottom_left": 25,
        "speed_bottom_right": 25,
        }
    # ser.write(json.dumps(data).encode())

def d_key_handler(event):
    print(f"d pressed")
    data = {
        "speed_top_left": 25,
        "speed_top_right": 25,
        "speed_bottom_left": 25,
        "speed_bottom_right": 25,
        }
    # ser.write(json.dumps(data).encode())


root = tk.Tk()


root.bind('w', w_key_handler)
root.bind('a', a_key_handler)
root.bind('s', s_key_handler)
root.bind('d', d_key_handler)


root.focus_set()  # Enable keyboard focus
root.mainloop()

ser.close()

