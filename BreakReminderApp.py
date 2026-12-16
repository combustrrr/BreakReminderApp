import time
import winsound
from pathlib import Path
from tkinter import messagebox
from tkinter import Tk, Label, Button, Toplevel, Entry
import json

DEFAULT_INTERVAL = 20
DEFAULT_COUNTDOWN_DURATION = 20


class BreakReminderApp:
    def __init__(self, master):
        self.master = master
        self.master.title("CVS Reminder")
        self.master.geometry("320x320")
        self.master.resizable(False, False)

        # Timer state attributes
        self.running = False
        self.timer_id = None
        self.deadline = None
        self.remaining_ms = None
        self.interval_ms = DEFAULT_INTERVAL * 60000
        self.reminder_window = None

        # UI setup
        self.setup_ui()

        self.load_settings()
        self.master.protocol("WM_DELETE_WINDOW", self.on_close)

    def setup_ui(self):
        """Setup all UI elements for the app."""
        self.label = Label(self.master, text="Periodic Break Reminder", font=("Arial", 14))
        self.label.pack(pady=10)

        self.interval_entry = Entry(self.master)
        self.interval_entry.insert(0, str(DEFAULT_INTERVAL))
        self.interval_entry.pack(pady=5)

        self.start_button = Button(self.master, text="Start", command=self.start_timer, width=10, bg="green",
                                   fg="white")
        self.start_button.pack(pady=5)

        self.stop_button = Button(self.master, text="Stop", command=self.stop_timer, width=10, bg="red", fg="white",
                                  state="disabled")
        self.stop_button.pack(pady=5)

        self.pause_button = Button(self.master, text="Pause", command=self.pause_timer, width=10, bg="orange",
                                   fg="white", state="disabled")
        self.pause_button.pack(pady=5)

        self.resume_button = Button(self.master, text="Resume", command=self.resume_timer, width=10, bg="blue",
                                    fg="white", state="disabled")
        self.resume_button.pack(pady=5)

    def _interval(self):
        value = int(self.interval_entry.get())
        if not 1 <= value <= 240:
            raise ValueError("Interval must be 1 to 240 minutes")
        return value

    def _cancel(self):
        if self.timer_id is not None:
            self.master.after_cancel(self.timer_id)
            self.timer_id = None

    def _schedule(self, delay):
        self._cancel()
        self.deadline = time.monotonic() + delay / 1000
        self.timer_id = self.master.after(delay, self._tick)

    def _tick(self):
        self.timer_id = None
        if self.running:
            self.show_reminder()
            self._schedule(self.interval_ms)

    def start_timer(self):
        if self.running or self.remaining_ms is not None:
            return
        try:
            self.interval_ms = self._interval() * 60000
        except ValueError:
            messagebox.showerror("Invalid interval", "Enter a whole number from 1 to 240 minutes.")
            return
        self.running = True
        self.start_button.config(state="disabled")
        self.stop_button.config(state="normal")
        self.pause_button.config(state="normal")
        self.resume_button.config(state="disabled")
        self._schedule(self.interval_ms)

    def stop_timer(self):
        self.running = False
        self._cancel()
        self.remaining_ms = None
        self.start_button.config(state="normal")
        self.stop_button.config(state="disabled")
        self.pause_button.config(state="disabled")
        self.resume_button.config(state="disabled")

    def pause_timer(self):
        if not self.running:
            return
        self.remaining_ms = max(1, int((self.deadline - time.monotonic()) * 1000))
        self.running = False
        self._cancel()
        self.pause_button.config(state="disabled")
        self.resume_button.config(state="normal")

    def resume_timer(self):
        if self.running or self.remaining_ms is None:
            return
        delay, self.remaining_ms = self.remaining_ms, None
        self.running = True
        self.resume_button.config(state="disabled")
        self.pause_button.config(state="normal")
        self._schedule(delay)

    def show_reminder(self):
        if self.reminder_window is not None and self.reminder_window.winfo_exists():
            return
        reminder_window = self.reminder_window = Toplevel(self.master)
        reminder_window.title("Time for a Break!")
        reminder_window.geometry("400x300")
        reminder_window.resizable(False, False)

        label = Label(reminder_window, text="Look at something 20 feet away\nfor 20 seconds!", font=("Arial", 16),
                      wraplength=380, justify="center")
        label.pack(pady=20)

        countdown_label = Label(reminder_window, text=f"{DEFAULT_COUNTDOWN_DURATION} seconds remaining",
                                font=("Arial", 14), fg="blue")
        countdown_label.pack()

        def countdown(seconds=DEFAULT_COUNTDOWN_DURATION):
            if not reminder_window.winfo_exists():
                return
            if seconds <= 0:
                reminder_window.destroy()
                return
            countdown_label.config(text=f"{seconds} seconds remaining")
            reminder_window.after(1000, countdown, seconds - 1)

        countdown()
        winsound.MessageBeep()

    def save_settings(self):
        try:
            settings = {"interval": str(self._interval())}
        except ValueError:
            return
        with Path(__file__).with_name("settings.json").open("w", encoding="utf-8") as f:
            json.dump(settings, f)

    def load_settings(self):
        try:
            with Path(__file__).with_name("settings.json").open(encoding="utf-8") as f:
                settings = json.load(f)
                interval = int(settings["interval"])
                if not 1 <= interval <= 240:
                    return
                self.interval_entry.delete(0, "end")
                self.interval_entry.insert(0, str(interval))
        except (OSError, ValueError, KeyError, TypeError):
            pass

    def on_close(self):
        self.stop_timer()
        try:
            self.save_settings()
        except OSError:
            pass
        self.master.destroy()


if __name__ == "__main__":
    root = Tk()
    app = BreakReminderApp(root)
    root.mainloop()