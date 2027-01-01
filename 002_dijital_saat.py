import time


def format_clock(value=None):
    """Format a local time.struct_time as HH:MM:SS."""
    current = value if value is not None else time.localtime()
    return time.strftime("%H:%M:%S", current)


def run_app():
    import tkinter as tk

    root = tk.Tk()
    root.title("002 - Dijital Saat")
    label = tk.Label(
        root,
        font=("Helvetica", 36, "bold"),
        bg="black",
        fg="cyan",
        padx=25,
        pady=25,
    )
    label.pack(pady=20)

    def update_clock():
        label.config(text=format_clock())
        root.after(1000, update_clock)

    update_clock()
    root.mainloop()


if __name__ == "__main__":
    run_app()
