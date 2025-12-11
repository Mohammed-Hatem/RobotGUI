import tkinter as tk
import random

power = False
speed = 0
IMU = 0
depth = 0

def power_toggle():
    global power
    power = not power

    if power:
        power_button.config(bg="green")
        up_button.config(state="normal")
        down_button.config(state="normal")
        left_button.config(state="normal")
        right_button.config(state="normal")
        accelerate_button.config(state="normal")
        decelerate_button.config(state="normal")
    else:
        global speed, IMU, depth
        speed = 0
        IMU = 0
        depth = 0
        update_screen()
        power_button.config(bg="red")
        up_button.config(state="disabled")
        down_button.config(state="disabled")
        left_button.config(state="disabled")
        right_button.config(state="disabled")
        accelerate_button.config(state="disabled")
        decelerate_button.config(state="disabled")

    print("Power:", power)

def accelerate():
    global speed, IMU, depth
    IMU = random.random() * 100
    depth = random.random() * 100
    speed += 10
    update_screen()
    print(" speed:", speed)

def decelerate():
    global speed, IMU, depth
    IMU = random.random() * 100
    depth = random.random() * 100
    speed -= 3
    if speed < 0:
        speed = 0
    update_screen()

def move(direction):
    log_text.insert(tk.END, f"Robot pointing {direction}\n")
    log_text.see(tk.END)
    print(f"Robot pointing {direction}")

def update_screen():
    speed_label.config(text=f"Speed: {speed}  IMU: {IMU:.2f}  Depth: {depth:.2f}")

window = tk.Tk()
window.geometry("400x600")
window.title("Robot Control Panel")

top_frame = tk.Frame(window)
top_frame.pack(pady=20)

power_button = tk.Button(top_frame, text="Power", command=power_toggle, width=10, height=2, bg="red", fg="white",
                         font=("Arial", 12, "bold"))
power_button.grid(row=0, column=1, padx=10)

accelerate_button = tk.Button(top_frame, text="Accelerate", command=accelerate, width=10, height=2, bg="orange", fg="white",
                              font=("Arial", 12, "bold"), state="disabled")
accelerate_button.grid(row=1, column=0, padx=10, pady=10)

decelerate_button = tk.Button(top_frame, text="Decelerate", command=decelerate, width=10, height=2, bg="blue", fg="white",
                              font=("Arial", 12, "bold"), state="disabled")
decelerate_button.grid(row=1, column=2, padx=10, pady=10)

speed_label = tk.Label(window, text=f"Speed: {speed}  IMU: {IMU}  Depth: {depth}", font=("Arial", 14, "bold"))
speed_label.pack(pady=10)

frame = tk.Frame(window)
frame.pack(pady=20)

up_button = tk.Button(frame, text="↑", width=5, height=2, font=("Arial", 14, "bold"), bg="lightblue",
                      state="disabled", command=lambda: move("Up"))
up_button.grid(row=0, column=1, padx=5, pady=5)

left_button = tk.Button(frame, text="←", width=5, height=2, font=("Arial", 14, "bold"), bg="lightblue",
                        state="disabled", command=lambda: move("Left"))
left_button.grid(row=1, column=0, padx=5, pady=5)

down_button = tk.Button(frame, text="↓", width=5, height=2, font=("Arial", 14, "bold"), bg="lightblue",
                        state="disabled", command=lambda: move("Down"))
down_button.grid(row=2, column=1, padx=5, pady=5)

right_button = tk.Button(frame, text="→", width=5, height=2, font=("Arial", 14, "bold"), bg="lightblue",
                         state="disabled", command=lambda: move("Right"))
right_button.grid(row=1, column=2, padx=5, pady=5)

log_label = tk.Label(window, text="Robot Log:", font=("Arial", 12, "bold"))
log_label.pack(pady=5)
log_text = tk.Text(window, height=8, width=40)
log_text.pack(pady=5)

window.mainloop()
