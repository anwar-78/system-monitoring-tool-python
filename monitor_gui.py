import psutil
import tkinter as tk

def update_stats():
    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    cpu_label.config(text=f"CPU Usage: {cpu}%")
    ram_label.config(text=f"RAM Usage: {ram}%")
    disk_label.config(text=f"Disk Usage: {disk}%")

    root.after(1000, update_stats)

root = tk.Tk()
root.title("System Monitoring Tool")
root.geometry("300x200")

title = tk.Label(root, text="System Monitor", font=("Arial",16))
title.pack(pady=10)

cpu_label = tk.Label(root, text="CPU Usage: ", font=("Arial",12))
cpu_label.pack()

ram_label = tk.Label(root, text="RAM Usage: ", font=("Arial",12))
ram_label.pack()

disk_label = tk.Label(root, text="Disk Usage: ", font=("Arial",12))
disk_label.pack()

update_stats()

root.mainloop()