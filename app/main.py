import tkinter as tk
from tkinter import ttk
import serial
import serial.tools.list_ports
import json


class GUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("GUI")

        self.ser = None  # Initialize as None
        self.selected_port = tk.StringVar()
        self.selected_baudrate = tk.StringVar()

        # Get available ports
        self.available_ports = self.get_available_ports()

        self.baudrates = ["300", "600", "1200", "2400", "4800", "9600", "14400",
                          "19200", "28800", "38400", "57600", "115200", "230400", "460800", "921600"]
        self.key_data = {
            "w": {"speed_top_left": 25, "speed_top_right": 25, "speed_bottom_left": 25, "speed_bottom_right": 25},
            "a": {"speed_top_left": 25, "speed_top_right": 25, "speed_bottom_left": 25, "speed_bottom_right": 25},
            "s": {"speed_top_left": 25, "speed_top_right": 25, "speed_bottom_left": 25, "speed_bottom_right": 25},
            "d": {"speed_top_left": 25, "speed_top_right": 25, "speed_bottom_left": 25, "speed_bottom_right": 25},
        }

        # Create port selection UI
        self.create_port_selection_ui()
        self.create_key_speed_ui()

        self.root.bind('<KeyPress-w>', lambda e: self.key_handler('w'))
        self.root.bind('<KeyPress-a>', lambda e: self.key_handler('a'))
        self.root.bind('<KeyPress-s>', lambda e: self.key_handler('s'))
        self.root.bind('<KeyPress-d>', lambda e: self.key_handler('d'))
        self.root.focus_set()

    def get_available_ports(self):
        port_list = []
        for port in serial.tools.list_ports.comports():
            port_list.append(port.device)
        return port_list

    def create_port_selection_ui(self):
        # Port selection frame
        port_frame = tk.Frame(self.root)
        port_frame.pack(pady=10)

        # Label
        port_label = tk.Label(port_frame, text="Select Serial Port:")
        port_label.pack(side=tk.LEFT, padx=5)

        # Combobox for port selection
        self.port_combobox = ttk.Combobox(
            port_frame,
            textvariable=self.selected_port,
            values=self.available_ports,
            state="readonly",
            width=20
        )
        self.port_combobox.pack(side=tk.LEFT, padx=5)

        # Set default selection if ports available
        if self.available_ports:
            self.port_combobox.set(self.available_ports[0])

        # Label
        baudrate_label = tk.Label(port_frame, text="Baudrate:")
        baudrate_label.pack(side=tk.LEFT, padx=5)
        # Combobox for baudrate selection
        self.baudrate_combobox = ttk.Combobox(
            port_frame,
            textvariable=self.selected_baudrate,
            values=self.baudrates,
            state="readonly",
            width=20
        )
        self.baudrate_combobox.pack(side=tk.LEFT, padx=5)

        # Set default selection if baudrate available
        if self.baudrates:
            self.baudrate_combobox.set(self.baudrates[5])

        # Connect/Disconnect buttons
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)

        self.connect_button = tk.Button(
            button_frame,
            text="Connect",
            command=self.connect_serial,
        )
        self.connect_button.pack(side=tk.LEFT, padx=5)

        self.disconnect_button = tk.Button(
            button_frame,
            text="Disconnect",
            command=self.disconnect_serial,
            state=tk.DISABLED
        )
        self.disconnect_button.pack(side=tk.LEFT, padx=5)

        # Refresh ports button
        self.refresh_button = tk.Button(
            button_frame,
            text="Refresh Ports",
            command=self.refresh_ports
        )
        self.refresh_button.pack(side=tk.LEFT, padx=5)

        # Status label
        self.status_label = tk.Label(
            self.root, text="Status: Disconnected", fg="red")
        self.status_label.pack(pady=5)

        # Instructions
        instructions = tk.Label(
            self.root,
            text="Use WASD keys to control after connecting to serial port",
            font=("Arial", 10)
        )
        instructions.pack(pady=10)

    def create_key_speed_ui(self):
        # Collapsible frame for clarity
        speed_frame = ttk.LabelFrame(self.root, text="Custom Speeds (WASD)")
        speed_frame.pack(pady=10, fill="x")

        notebook = ttk.Notebook(speed_frame)      # four tabs
        notebook.pack(fill="x", padx=5, pady=5)

        self.speed_vars = {}                      # hold IntVars for binding

        # Build one tab per key
        for key in ("w", "a", "s", "d"):
            tab = ttk.Frame(notebook)
            notebook.add(tab, text=key.upper())
            self.speed_vars[key] = {}

            # One Spinbox per wheel
            for row, speed in enumerate(
                ("speed_top_left", "speed_top_right",
                "speed_bottom_left", "speed_bottom_right")
            ):
                ttk.Label(tab, text=speed.replace("_", " ").title() + ":")\
                .grid(row=row, column=0, sticky="w", padx=4, pady=2)

                var = tk.IntVar(value=self.key_data[key][speed])
                sb  = ttk.Spinbox(
                        tab, from_=0, to=100, textvariable=var,
                        width=5, wrap=True)           # Spinbox widget
                sb.grid(row=row, column=1, padx=4, pady=2)

                # Write-back whenever the user tweaks the Spinbox
                var.trace_add(
                    "write",
                    lambda *_,
                        k=key, m=speed, v=var: self.key_data[k].__setitem__(m, int(v.get()))
                )
                self.speed_vars[key][speed] = var

    def refresh_ports(self):
        """Refresh the list of available ports"""
        self.available_ports = self.get_available_ports()
        self.port_combobox['values'] = self.available_ports

        # Clear selection if no ports available
        if not self.available_ports:
            self.port_combobox.set("")
        else:
            self.port_combobox.set(self.available_ports[0])

    def connect_serial(self):
        """Connect to the selected serial port"""
        selected_port = self.selected_port.get()
        selected_baudrate = self.selected_baudrate.get()

        if not selected_port:
            print("No port selected")
            return
        if not selected_baudrate:
            print("No baudrate selected")
            return

        try:
            self.ser = serial.Serial(
                port=selected_port,
                baudrate=int(selected_baudrate),
                timeout=1
            )
            print(f"Connected to {selected_port} ,baudrate: {selected_baudrate}")
            self.status_label.config(
                text=f"Status: Connected to {selected_port}", fg="green")
            self.connect_button.config(state=tk.DISABLED)
            self.disconnect_button.config(state=tk.NORMAL)
            self.port_combobox.config(state=tk.DISABLED)

        except serial.SerialException as e:
            print(f"Failed to connect to {selected_port}: {e}")
            self.status_label.config(
                text=f"Status: Connection failed - {e}", fg="red")

    def disconnect_serial(self):
        """Disconnect from the serial port"""
        if self.ser and self.ser.is_open:
            self.ser.close()
            print("Disconnected from serial port")
            self.status_label.config(text="Status: Disconnected", fg="red")
            self.connect_button.config(state=tk.NORMAL)
            self.disconnect_button.config(state=tk.DISABLED)
            self.port_combobox.config(state="readonly")

    def key_handler(self, key):
        if not self.ser or not self.ser.is_open:
            print(f"{key} pressed but not connected to serial port")
            return

        print(f"{key} press")
        data = self.key_data[key]
        try:
            self.ser.write(json.dumps(data).encode())
        except serial.SerialException as e:
            print(f"Error sending data: {e}")

    def run(self):
        try:
            self.root.mainloop()
        finally:
            # Clean up serial connection on exit
            if self.ser and self.ser.is_open:
                self.ser.close()
                print("Serial connection closed on exit")


if __name__ == "__main__":
    app = GUI()
    app.run()
