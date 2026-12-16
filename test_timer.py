import json
import tempfile
import unittest
from pathlib import Path
from tkinter import Tk
from unittest.mock import patch
from BreakReminderApp import BreakReminderApp

class TimerTests(unittest.TestCase):
    def setUp(self):
        self.root = Tk(); self.root.withdraw()
        with patch.object(BreakReminderApp, 'load_settings'):
            self.app = BreakReminderApp(self.root)
    def tearDown(self):
        self.app.stop_timer(); self.root.destroy()
    def test_repeated_pause_resume_has_one_callback(self):
        self.app.start_timer()
        for _ in range(5):
            self.app.pause_timer()
            self.assertEqual(len(self.root.tk.call('after','info')), 0)
            self.app.resume_timer(); self.app.resume_timer()
            self.assertEqual(len(self.root.tk.call('after','info')), 1)
        self.app.stop_timer()
        self.assertEqual(len(self.root.tk.call('after','info')), 0)
    def test_invalid_intervals_do_not_schedule(self):
        for value in ['bad','0','-1','241','1.5']:
            self.app.interval_entry.delete(0,'end'); self.app.interval_entry.insert(0,value)
            with patch('BreakReminderApp.messagebox.showerror') as error:
                self.app.start_timer(); error.assert_called_once()
            self.assertFalse(self.app.running)
            self.assertIsNone(self.app.timer_id)
    def test_reminder_is_nonblocking(self):
        with patch('BreakReminderApp.winsound.MessageBeep'):
            self.app.show_reminder()
        self.assertTrue(self.app.reminder_window.winfo_exists())
        self.assertEqual(len(self.root.tk.call('after','info')), 1)
        self.app.reminder_window.destroy()

if __name__ == '__main__': unittest.main()
