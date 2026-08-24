import tkinter as tk
import random
import math

# -----------------------------
# NETWORK JAMMER SIMULATOR
# -----------------------------

WIDTH = 700
HEIGHT = 700
CENTER_X = WIDTH // 2
CENTER_Y = HEIGHT // 2
RADIUS = 250          # represents 50 meters
DEVICE_COUNT = 15

root = tk.Tk()
root.title("50m Network Interference Simulator")
root.geometry("700x760")
root.resizable(False, False)

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()

info = tk.Label(
    root,
    text="NETWORK INTERFERENCE SIMULATOR",
    font=("Arial", 16, "bold"),
    fg="white",
    bg="black"
)
info.place(x=150, y=710)


devices = []

# Create simulated devices
for i in range(DEVICE_COUNT):

    angle = random.uniform(0, 2 * math.pi)
    distance = random.uniform(30, RADIUS - 10)

    x = CENTER_X + math.cos(angle) * distance
    y = CENTER_Y + math.sin(angle) * distance

    devices.append({
        "name": "Device-" + str(i + 1),
        "x": x,
        "y": y,
        "angle": angle,
        "distance": distance
    })


def update_network():

    canvas.delete("all")

    # Background
    canvas.create_rectangle(
        0, 0, WIDTH, HEIGHT,
        fill="black"
    )

    # 50 meter range
    canvas.create_oval(
        CENTER_X - RADIUS,
        CENTER_Y - RADIUS,
        CENTER_X + RADIUS,
        CENTER_Y + RADIUS,
        outline="cyan",
        width=2
    )

    # 25 meter range
    canvas.create_oval(
        CENTER_X - RADIUS // 2,
        CENTER_Y - RADIUS // 2,
        CENTER_X + RADIUS // 2,
        CENTER_Y + RADIUS // 2,
        outline="blue"
    )

    # Center access point
    canvas.create_oval(
        CENTER_X - 15,
        CENTER_Y - 15,
        CENTER_X + 15,
        CENTER_Y + 15,
        fill="lime"
    )

    canvas.create_text(
        CENTER_X,
        CENTER_Y + 30,
        text="ACCESS POINT",
        fill="white",
        font=("Arial", 10, "bold")
    )

    # Simulated interference
    interference = random.randint(0, 100)

    for device in devices:

        x = device["x"]
        y = device["y"]

        d = device["distance"]

        # Simulated packet loss
        packet_loss = int(
            interference * (1 - d / RADIUS)
            + random.randint(0, 10)
        )

        packet_loss = max(0, min(100, packet_loss))

        # Status
        if packet_loss >= 70:
            status = "HIGH"
            node_color = "red"

        elif packet_loss >= 30:
            status = "MEDIUM"
            node_color = "orange"

        else:
            status = "NORMAL"
            node_color = "lime"

        # Connection line
        canvas.create_line(
            CENTER_X,
            CENTER_Y,
            x,
            y,
            fill="gray"
        )

        # Device
        canvas.create_oval(
            x - 8,
            y - 8,
            x + 8,
            y + 8,
            fill=node_color
        )

        # Device information
        canvas.create_text(
            x,
            y - 20,
            text=device["name"],
            fill="white",
            font=("Arial", 8)
        )

        canvas.create_text(
            x,
            y + 18,
            text=str(packet_loss) + "% loss",
            fill=node_color,
            font=("Arial", 8)
        )

    # Title
    canvas.create_text(
        CENTER_X,
        25,
        text="50 METRE NETWORK SECURITY SIMULATION",
        fill="cyan",
        font=("Arial", 15, "bold")
    )

    canvas.create_text(
        CENTER_X,
        50,
        text="Interference: " + str(interference) + "%",
        fill="yellow",
        font=("Arial", 12)
    )

    info.config(
        text="SIMULATION ONLY | NO REAL NETWORK IS JAMMED"
    )

    root.after(1500, update_network)


update_network()

root.mainloop()
