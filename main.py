import tkinter as tk
from tkinter import ttk
import keyboard

from overlay import CaptureOverlay
from bot import Bot


class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title('dreytsn Bot')
        self.root.resizable(False, False)
        self.root.attributes('-topmost', True)

        self.overlay = CaptureOverlay(self.root)
        self.bot = Bot(get_region=self.overlay.get_region, on_status=self._on_status)

        self._build_ui()
        self._bind_hotkeys()
        self.root.protocol('WM_DELETE_WINDOW', self._close)

    # ------------------------------------------------------------------

    def _build_ui(self):
        pad = {'padx': 6, 'pady': 3}
        f = ttk.Frame(self.root, padding=12)
        f.pack()

        ttk.Label(f, text='dreytsn Bot', font=('Arial', 11, 'bold')).grid(
            row=0, column=0, columnspan=2, pady=(0, 6))

        ttk.Label(f, text='F1 = Start    F2 = Stop', foreground='gray').grid(
            row=1, column=0, columnspan=2, pady=(0, 8))

        self.btn_start = ttk.Button(f, text='Start (F1)', command=self.start, width=12)
        self.btn_start.grid(row=2, column=0, **pad)

        self.btn_stop = ttk.Button(f, text='Stop (F2)', command=self.stop, width=12, state='disabled')
        self.btn_stop.grid(row=2, column=1, **pad)

        ttk.Separator(f, orient='horizontal').grid(
            row=3, column=0, columnspan=2, sticky='ew', pady=8)

        ttk.Label(f, text='Status:').grid(row=4, column=0, sticky='w')
        self.lbl_status = ttk.Label(f, text='Idle', foreground='gray', width=24)
        self.lbl_status.grid(row=4, column=1, sticky='w')

        ttk.Label(
            f,
            text='Drag green border to move.\nDrag red corners to resize.',
            justify='left', foreground='gray'
        ).grid(row=5, column=0, columnspan=2, pady=(10, 0))

    def _bind_hotkeys(self):
        keyboard.add_hotkey('f1', self.start)
        keyboard.add_hotkey('f2', self.stop)

    # ------------------------------------------------------------------

    def start(self):
        self.bot.start()
        self.root.after(0, lambda: (
            self.btn_start.config(state='disabled'),
            self.btn_stop.config(state='normal'),
        ))

    def stop(self):
        self.bot.stop()
        self.root.after(0, lambda: (
            self.btn_start.config(state='normal'),
            self.btn_stop.config(state='disabled'),
        ))

    def _on_status(self, msg):
        color = 'green' if 'CLICK' in msg else 'blue' if 'Running' in msg else 'gray'
        self.root.after(0, lambda: self.lbl_status.config(text=msg, foreground=color))

    def _close(self):
        self.bot.stop()
        keyboard.unhook_all()
        self.overlay.destroy()
        self.root.destroy()

    # ------------------------------------------------------------------

    def run(self):
        self.root.mainloop()


if __name__ == '__main__':
    App().run()
