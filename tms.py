import tkinter as tk
from tkinter import messagebox
import serial
import time

BG_COLOR = "#121212"  # Dark background
FG_COLOR = "#ffffff"  # White text
BTN_COLOR = "#00adb5"  # Teal buttons
FONT_MAIN = ("Cooper Black", 14, "bold")
FONT_TITLE = ("Cooper Black", 20, "bold")


def login_window():
    login = tk.Tk()
    login.title("Login")
    login.geometry("420x300")
    login.configure(bg=BG_COLOR)

    frame = tk.Frame(login, bg=BG_COLOR, bd=2, relief="ridge")
    frame.pack(expand=True, padx=30, pady=30)

    tk.Label(frame, text="🔒 LOGIN SYSTEM", font=FONT_TITLE, bg=BG_COLOR, fg="#00ffcc").pack(pady=15)

    tk.Label(frame, text="Username:", bg=BG_COLOR, fg=FG_COLOR, font=("Cooper Black", 11)).pack(anchor="w", padx=20)
    username_entry = tk.Entry(frame, font=("Segoe UI", 12), bd=2, relief="groove")
    username_entry.pack(padx=20, pady=5, fill="x")

    tk.Label(frame, text="Password:", bg=BG_COLOR, fg=FG_COLOR, font=("Cooper Black", 11)).pack(anchor="w", padx=20)
    password_entry = tk.Entry(frame, show="*", font=("Segoe UI", 12), bd=2, relief="groove")
    password_entry.pack(padx=20, pady=5, fill="x")

    def verify_login():
        username = username_entry.get()
        password = password_entry.get()
        if username == "admin" and password == "123":  # simple login
            login.destroy()
            main_menu()
        else:
            messagebox.showerror("Login Failed", "Invalid Username or Password")

    tk.Button(frame, text="Login", font=FONT_MAIN, bg=BTN_COLOR, fg="white", relief="flat",
              width=20, command=verify_login).pack(pady=15)

    login.mainloop()


def main_menu():
    menu = tk.Tk()
    menu.title("Main Menu")
    menu.geometry("500x550")
    menu.configure(bg=BG_COLOR)

    tk.Label(menu, text="🚦 MAIN MENU", font=FONT_TITLE, bg=BG_COLOR, fg="#00ffcc").pack(pady=30)

    def open_tms():
        menu.destroy()
        traffic_light_control()

    btn_style = {"width": 25, "height": 2, "font": FONT_MAIN, "bg": BTN_COLOR, "fg": "white", "relief": "flat"}

    tk.Button(menu, text="TMS APPLICATION", command=open_tms, **btn_style).pack(pady=10)
    tk.Button(menu, text="HUMIDITY & TEMPERATURE", **btn_style).pack(pady=10)
    tk.Button(menu, text="LOCK / UNLOCK SYSTEM", **btn_style).pack(pady=10)
    tk.Button(menu, text="ITEM DETECTOR SYSTEM", **btn_style).pack(pady=10)
    tk.Button(menu, text="DISTANCE MEASURE SYSTEM", **btn_style).pack(pady=10)

    menu.mainloop()


def traffic_light_control():
    # Connect Arduino
    arduino = serial.Serial('COM3', 9600)  # Palitan kung iba ang COM port ng Arduino mo
    time.sleep(2)  # Bigyan ng oras para mag-initialize

    app = tk.Tk()
    app.title("Traffic Light Control")
    app.geometry("420x600")
    app.configure(bg="#101820")

    tk.Label(app, text="🚦 TRAFFIC MONITORING SYSTEM", font=FONT_TITLE, bg="#101820", fg="#00ffcc").pack(pady=20)

    # Canvas for traffic light
    canvas = tk.Canvas(app, width=120, height=300, bg="#101820", highlightthickness=0)
    canvas.pack()

    # Draw traffic light box
    canvas.create_rectangle(30, 20, 90, 280, fill="black", outline="white")

    # Draw lights (initially OFF = gray)
    red_light = canvas.create_oval(40, 30, 80, 70, fill="gray")
    yellow_light = canvas.create_oval(40, 110, 80, 150, fill="gray")
    green_light = canvas.create_oval(40, 190, 80, 230, fill="gray")

    status_label = tk.Label(app, text="LIGHT: OFF", font=("Cooper Black", 16, "bold"),
                            bg="#101820", fg="white")
    status_label.pack(pady=15)

    timer_label = tk.Label(app, text="TIMER: 0", font=("Cooper Black", 14, "bold"),
                           bg="#101820", fg="yellow")
    timer_label.pack(pady=10)

    current_light = {"color": "R"}
    time_left = {"sec": 5}

    def set_light(color):
        if color == "R":  # Red
            arduino.write(b'R')
            canvas.itemconfig(red_light, fill="red")
            canvas.itemconfig(yellow_light, fill="gray")
            canvas.itemconfig(green_light, fill="gray")
            status_label.config(text="LIGHT: RED")
        elif color == "Y":  # Yellow
            arduino.write(b'Y')
            canvas.itemconfig(red_light, fill="gray")
            canvas.itemconfig(yellow_light, fill="yellow")
            canvas.itemconfig(green_light, fill="gray")
            status_label.config(text="LIGHT: YELLOW")
        elif color == "G":  # Green
            arduino.write(b'G')
            canvas.itemconfig(red_light, fill="gray")
            canvas.itemconfig(yellow_light, fill="gray")
            canvas.itemconfig(green_light, fill="green")
            status_label.config(text="LIGHT: GREEN")

    def countdown():
        timer_label.config(text=f"TIMER: {time_left['sec']}")
        if time_left["sec"] > 0:
            time_left["sec"] -= 1
            app.after(1000, countdown)  # update kada 1 sec
        else:
            # palit ng ilaw pagkatapos ng 5 seconds
            if current_light["color"] == "R":
                current_light["color"] = "G"
                set_light("G")
            elif current_light["color"] == "G":
                current_light["color"] = "Y"
                set_light("Y")
            elif current_light["color"] == "Y":
                current_light["color"] = "R"
                set_light("R")
            time_left["sec"] = 5
            countdown()

    # Simula: Red light
    set_light("R")
    countdown()

    app.mainloop()



login_window()

#pip install pyserial

#int red = 13;
#int yellow = 12;
#int green = 11;
#char cmd;

#void setup() {
#  pinMode(red, OUTPUT);
#  pinMode(yellow, OUTPUT);
#  pinMode(green, OUTPUT);
# Serial.begin(9600); // communication with Python
#}

#void loop() {
#  if (Serial.available() > 0) {
#    cmd = Serial.read();
#
#    if (cmd == 'R') { // Red ON
#      digitalWrite(red, HIGH);
#      digitalWrite(yellow, LOW);
#      digitalWrite(green, LOW);
#    }
#    else if (cmd == 'Y') { // Yellow ON
#      digitalWrite(red, LOW);
#      digitalWrite(yellow, HIGH);
#      digitalWrite(green, LOW);
#    }
#    else if (cmd == 'G') { // Green ON
#      digitalWrite(red, LOW);
#      digitalWrite(yellow, LOW);
#      digitalWrite(green, HIGH);
#    }
#  }
#}

