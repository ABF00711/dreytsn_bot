import tkinter as tk

BORDER_W = 3
HANDLE_SZ = 12
MIN_SIZE = 40
BORDER_COLOR = '#00FF00'
HANDLE_COLOR = '#FF4444'
TRANSPARENT = 'black'


class CaptureOverlay:
    """Always-on-top draggable/resizable capture-region overlay."""

    def __init__(self, root, x=400, y=300, w=220, h=160):
        self.x = x
        self.y = y
        self.w = w
        self.h = h

        self.win = tk.Toplevel(root)
        self.win.overrideredirect(True)
        self.win.attributes('-topmost', True)
        self.win.attributes('-transparentcolor', TRANSPARENT)
        self.win.configure(bg=TRANSPARENT)

        self.canvas = tk.Canvas(self.win, bg=TRANSPARENT, highlightthickness=0)
        self.canvas.pack(fill='both', expand=True)

        self._drag = {}
        self._draw()
        self._bind()

    # ------------------------------------------------------------------

    def _draw(self):
        self.win.geometry(f'{self.w}x{self.h}+{self.x}+{self.y}')
        self.canvas.config(width=self.w, height=self.h)
        self.canvas.delete('all')
        w, h, b, hs = self.w, self.h, BORDER_W, HANDLE_SZ

        # Green border
        self.canvas.create_rectangle(
            b//2, b//2, w - b//2, h - b//2,
            outline=BORDER_COLOR, width=b, fill=''
        )

        # Corner resize handles
        corners = [(0, 0), (w - hs, 0), (0, h - hs), (w - hs, h - hs)]
        tags = ['nw', 'ne', 'sw', 'se']
        for (hx, hy), tag in zip(corners, tags):
            self.canvas.create_rectangle(
                hx, hy, hx + hs, hy + hs,
                fill=HANDLE_COLOR, outline=HANDLE_COLOR, tags=tag
            )

    def _bind(self):
        self.canvas.bind('<ButtonPress-1>', self._press)
        self.canvas.bind('<B1-Motion>', self._motion)
        self.canvas.bind('<ButtonRelease-1>', self._release)

    # ------------------------------------------------------------------

    def _hit_zone(self, ex, ey):
        hs = HANDLE_SZ
        w, h = self.w, self.h
        if ex < hs and ey < hs:         return 'nw'
        if ex > w - hs and ey < hs:     return 'ne'
        if ex < hs and ey > h - hs:     return 'sw'
        if ex > w - hs and ey > h - hs: return 'se'
        return 'move'

    def _press(self, e):
        self._drag = {
            'rx': e.x_root, 'ry': e.y_root,
            'ox': self.x,   'oy': self.y,
            'ow': self.w,   'oh': self.h,
            'action': self._hit_zone(e.x, e.y),
        }

    def _motion(self, e):
        d = self._drag
        dx = e.x_root - d['rx']
        dy = e.y_root - d['ry']
        a = d['action']
        ox, oy, ow, oh = d['ox'], d['oy'], d['ow'], d['oh']

        if a == 'move':
            self.x, self.y = ox + dx, oy + dy
        elif a == 'se':
            self.w = max(MIN_SIZE, ow + dx)
            self.h = max(MIN_SIZE, oh + dy)
        elif a == 'sw':
            nw = max(MIN_SIZE, ow - dx)
            self.x = ox + ow - nw
            self.w = nw
            self.h = max(MIN_SIZE, oh + dy)
        elif a == 'ne':
            self.w = max(MIN_SIZE, ow + dx)
            nh = max(MIN_SIZE, oh - dy)
            self.y = oy + oh - nh
            self.h = nh
        elif a == 'nw':
            nw = max(MIN_SIZE, ow - dx)
            nh = max(MIN_SIZE, oh - dy)
            self.x = ox + ow - nw
            self.y = oy + oh - nh
            self.w = nw
            self.h = nh

        self._draw()

    def _release(self, e):
        self._drag = {}

    # ------------------------------------------------------------------

    def get_region(self):
        return {'x': self.x, 'y': self.y, 'w': self.w, 'h': self.h}

    def destroy(self):
        self.win.destroy()
