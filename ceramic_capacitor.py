"""
Ceramic Disc Capacitor Lab  -  Amir Arzani (4041131004), amirarzani.ir
Electromagnetics, Sahand University of Technology
Axisymmetric finite-volume solution of  div(eps grad V) = 0  in (r, z).

Install: pip install numpy scipy pyvista pyvistaqt qtpy PyQt5        Run: python ceramic_capacitor.py
"""
import base64
import threading
import time
from qtpy import QtCore, QtGui, QtWidgets

LOGO = """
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
/wMLoSonbACE5AAAAABJRU5ErkJggg==
"""


class Splash(QtWidgets.QWidget):
    """Start-up screen: a capacitor that charges while the program loads."""
    W, H = 760, 450

    def __init__(self):
        super().__init__(None, QtCore.Qt.FramelessWindowHint | QtCore.Qt.WindowStaysOnTopHint | QtCore.Qt.SplashScreen)
        self.setAttribute(QtCore.Qt.WA_TranslucentBackground)
        self.resize(self.W, self.H)
        self.move(QtWidgets.QApplication.primaryScreen().geometry().center() - self.rect().center())
        self.logo = QtGui.QPixmap()
        self.logo.loadFromData(base64.b64decode(LOGO))
        self.target, self.shown, self.text, self.tick = 0.0, 0.0, "Starting…", 0
        timer = QtCore.QTimer(self, interval=16)
        timer.timeout.connect(self.advance)
        timer.start()

    def advance(self):
        self.tick += 1
        self.shown += (self.target - self.shown) * 0.07      # eased progress
        self.update()

    def set(self, pct, text=None):
        self.target = pct
        self.text = text or self.text
        QtWidgets.QApplication.processEvents()

    def wait(self, thread, lo, hi):
        """Keep animating while a background thread works; progress creeps from lo towards hi."""
        k = 0
        while thread.is_alive():
            k += 1
            self.target = lo + (hi - lo) * (1 - 0.985 ** k)
            QtWidgets.QApplication.processEvents()
            time.sleep(0.008)
        self.target = hi

    def finish(self, window):
        self.set(100, "Ready")
        for _ in range(35):                                  # let the bar reach 100 %
            QtWidgets.QApplication.processEvents()
            time.sleep(0.012)
        window.show()
        fade = QtCore.QPropertyAnimation(self, b"windowOpacity", self, duration=350)
        fade.setStartValue(1.0)
        fade.setEndValue(0.0)
        fade.finished.connect(self.close)
        fade.start()
        self.fade = fade

    def paintEvent(self, _):
        qp = QtGui.QPainter(self)
        qp.setRenderHints(QtGui.QPainter.Antialiasing | QtGui.QPainter.TextAntialiasing)
        W, H, pct = self.W, self.H, self.shown
        bg = QtGui.QLinearGradient(0, 0, W, H)
        bg.setColorAt(0, QtGui.QColor("#0a1433"))
        bg.setColorAt(1, QtGui.QColor("#1c428a"))
        qp.setBrush(bg)
        qp.setPen(QtGui.QPen(QtGui.QColor("#3a5db0"), 2))
        qp.drawRoundedRect(2, 2, W - 4, H - 4, 26, 26)

        def text(x, y, string, size, color, bold=False, align=QtCore.Qt.AlignLeft, w=600):
            qp.setPen(QtGui.QColor(color))
            qp.setFont(QtGui.QFont("Segoe UI", -1, QtGui.QFont.Bold if bold else QtGui.QFont.Normal, False))
            f = qp.font()
            f.setPixelSize(size)
            qp.setFont(f)
            qp.drawText(QtCore.QRectF(x if align == QtCore.Qt.AlignLeft else x - w, y - size, w, size * 1.6),
                        align | QtCore.Qt.AlignVCenter, string)

        logo = self.logo.scaledToHeight(78, QtCore.Qt.SmoothTransformation)
        qp.drawPixmap(34, 26, logo)
        x0 = 34 + logo.width() + 22
        text(x0, 58, "SAHAND UNIVERSITY", 24, "white", True)
        text(x0, 88, "OF TECHNOLOGY", 15, "#b9c8ee")
        text(W - 34, 58, "Amir Arzani", 20, "white", True, QtCore.Qt.AlignRight)
        text(W - 34, 86, "Electromagnetics", 13, "#ffc43d", False, QtCore.Qt.AlignRight)

        # --- charging capacitor animation ---
        cx, top, bot, half = W / 2, 178, 262, 170
        glow = int(40 + 2.1 * pct)
        for n in range(15):                                  # field lines with moving "pulses"
            x = cx - half + 22 + n * (2 * half - 44) / 14
            qp.setPen(QtGui.QPen(QtGui.QColor(95, 212, 255, glow // 2), 1.2))
            qp.drawLine(QtCore.QPointF(x, top + 5), QtCore.QPointF(x, bot - 5))
            phase = ((self.tick * 0.9 + n * 17) % 100) / 100
            qp.setPen(QtCore.Qt.NoPen)
            qp.setBrush(QtGui.QColor(255, 196, 61, min(255, glow + 60)))
            qp.drawEllipse(QtCore.QPointF(x, top + 8 + phase * (bot - top - 16)), 2.6, 2.6)
        for sgn in (-1, 1):                                  # fringing field
            for r in (14, 26, 38):
                path = QtGui.QPainterPath(QtCore.QPointF(cx + sgn * half, top + 4))
                path.cubicTo(cx + sgn * (half + r * 1.4), top + 10, cx + sgn * (half + r * 1.4), bot - 10,
                             cx + sgn * half, bot - 4)
                qp.setPen(QtGui.QPen(QtGui.QColor(95, 212, 255, glow // 3), 1))
                qp.setBrush(QtCore.Qt.NoBrush)
                qp.drawPath(path)
        for y, col in ((top, "#e3172f"), (bot, "#1457d9")):
            qp.setPen(QtCore.Qt.NoPen)
            qp.setBrush(QtGui.QColor("#d5dbe3"))
            qp.drawRoundedRect(QtCore.QRectF(cx - half, y - 4, 2 * half, 8), 4, 4)
        charges = int(pct / 100 * 26)                        # charge accumulates with progress
        for n in range(charges):
            x = cx - half + 12 + n * (2 * half - 24) / 25
            fade = min(1.0, (pct / 100 * 26 - n))
            qp.setPen(QtGui.QPen(QtGui.QColor(227, 23, 47, int(255 * fade)), 2.2))
            qp.drawLine(QtCore.QPointF(x - 4, top - 13), QtCore.QPointF(x + 4, top - 13))
            qp.drawLine(QtCore.QPointF(x, top - 17), QtCore.QPointF(x, top - 9))
            qp.setPen(QtGui.QPen(QtGui.QColor(60, 130, 255, int(255 * fade)), 2.2))
            qp.drawLine(QtCore.QPointF(x - 4, bot + 13), QtCore.QPointF(x + 4, bot + 13))

        text(60, 330, "CERAMIC CAPACITOR LAB", 30, "white", True)
        text(60, 358, self.text, 13, "#b9c8ee")
        text(W - 60, 382, f"{pct:.0f} %", 13, "#ffc43d", True, QtCore.Qt.AlignRight, 120)
        qp.setPen(QtCore.Qt.NoPen)
        qp.setBrush(QtGui.QColor(255, 255, 255, 38))
        qp.drawRoundedRect(QtCore.QRectF(60, 392, W - 120, 9), 4.5, 4.5)
        bar = QtGui.QLinearGradient(60, 0, W - 60, 0)
        bar.setColorAt(0, QtGui.QColor("#5fd4ff"))
        bar.setColorAt(1, QtGui.QColor("#ffc43d"))
        qp.setBrush(bar)
        qp.drawRoundedRect(QtCore.QRectF(60, 392, max(9, (W - 120) * pct / 100), 9), 4.5, 4.5)
        text(60, 432, "Student 4041131004   •   amirarzani.ir", 12, "#8d9cc8")


if __name__ == "__main__":                                   # show the splash before the heavy imports
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
    SPLASH = Splash()
    SPLASH.show()
    SPLASH.set(3, "Loading scientific libraries…")
    _heavy = threading.Thread(target=lambda: [__import__(m) for m in
                              ("numpy", "scipy.sparse.linalg", "PIL.ImageDraw", "pyvista", "pyvistaqt")], daemon=True)
    _heavy.start()
    SPLASH.wait(_heavy, 3, 38)

from functools import lru_cache
from pathlib import Path
import base64
import io
import tempfile
import numpy as np
import pyvista as pv
from pyvistaqt import QtInteractor
from qtpy import QtCore, QtGui, QtWidgets
from PIL import Image, ImageDraw, ImageFont
import scipy.sparse as sp
from scipy.sparse.linalg import spsolve

EPS0, COAT, EPS_COAT = 8.8541878128e-12, 0.6, 4.0       # F/m, mm, epoxy
MATERIALS = [("Air (test)", 1), ("C0G (class 1)", 60),
             ("X7R (class 2)", 3000), ("Y5V (class 2)", 10000)]   # typical eps_r


E_BIAS = [None, None, 1.5, 0.5]      # kV/mm: field at which class-2 eps_r has dropped to 50 %
E_BREAK = [3, 12, 10, 8]             # kV/mm: typical dielectric strength (air, C0G, X7R, Y5V)
R_SERIES = 1e3                       # ohm, series resistance used for the charging time constant


def er_effective(k, er0, V0, d, T):
    """Typical (illustrative) datasheet behaviour of the dielectric classes.
    C0G: +-30 ppm/K.  X7R: about -15 % at the temperature limits.  Y5V: strong dip.
    Class 2 also loses permittivity with DC bias:  er = er0 / (1 + (E/E0)^2),  E = V/d."""
    tc = [1.0, 1 + 30e-6 * (T - 25), 1 - 1.5e-5 * (T - 25)**2, max(.1, 1 - 2e-4 * (T - 25)**2)][k]
    er = er0 * tc
    if E_BIAS[k]:
        er /= 1 + (V0 / d / 1000 / E_BIAS[k])**2
    return max(1.0, float(f"{er:.3g}"))      # 3 significant digits: fewer distinct solves


def axis(marks, core, h, far):
    """Mesh with nodes exactly on 'marks', fine up to core, stretched to far."""
    pts = [0.0]
    for m in [*marks, core]:
        n = max(1, int(np.ceil((m - pts[-1]) / h)))
        pts += list(np.linspace(pts[-1], m, n + 1)[1:])
    step = h
    while pts[-1] < far:
        step *= 1.2
        pts.append(pts[-1] + step)
    return np.array(pts)


@lru_cache(maxsize=32)
def solve(D, d, er, coated=True):
    R, a = D / 2, D / 2 - 0.5                       # ceramic / electrode radius
    h = min(d / 8, 0.1)
    r = axis([a, R], R + 1.5, h, 12 * R)
    zp = axis([d / 2], d / 2 + 1.5, h, 12 * R)
    z = np.r_[-zp[:0:-1], zp]
    nr, nz = len(r), len(z)
    rc, zc = (r[:-1] + r[1:]) / 2, (z[:-1] + z[1:]) / 2
    RC, ZC = np.meshgrid(rc, zc)
    eps = np.ones(RC.shape)
    if coated:
        eps[(RC < R + COAT) & (np.abs(ZC) < d / 2 + COAT)] = EPS_COAT
    eps[(RC < R) & (np.abs(ZC) < d / 2)] = er

    dr, dz = np.diff(r) * 1e-3, np.diff(z) * 1e-3
    rm, rcm = r * 1e-3, rc * 1e-3
    # radial links: flux through cylindrical half-faces of the two adjacent cells
    half = np.pad(eps, ((1, 1), (0, 0))) * np.r_[0, dz, 0][:, None] / 2
    gr = (half[:-1] + half[1:]) * 2 * np.pi * rcm / dr
    # axial links: flux through the inner and outer annular half-faces
    inner = np.pi * (rcm**2 - rm[:-1]**2)
    outer = np.pi * (rm[1:]**2 - rcm**2)
    gz = np.zeros((nz - 1, nr))
    gz[:, :-1] += eps * inner
    gz[:, 1:] += eps * outer
    gz /= dz[:, None]

    idx = np.arange(nr * nz).reshape(nz, nr)
    I = np.r_[idx[:, :-1].ravel(), idx[:-1].ravel()]
    J = np.r_[idx[:, 1:].ravel(), idx[1:].ravel()]
    g = np.r_[gr.ravel(), gz.ravel()]
    A = sp.coo_matrix((np.r_[g, g, -g, -g], (np.r_[I, J, I, J], np.r_[I, J, J, I]))).tocsr()

    V = np.zeros((nz, nr))
    fixed = np.zeros_like(V, bool)
    fixed[[0, -1]] = fixed[:, -1] = True
    for zz, v in ((d / 2, 0.5), (-d / 2, -0.5)):
        row, on = np.argmin(abs(z - zz)), r <= a + 1e-9
        fixed[row, on], V[row, on] = True, v
    V, f = V.ravel(), fixed.ravel()
    V[~f] = spsolve(A[~f][:, ~f].tocsc(), -(A[~f][:, f] @ V[f]))
    C = EPS0 * (V @ (A @ V))                        # energy method, V_diff = 1 V
    V = V.reshape(nz, nr)
    q = EPS0 * (A @ V.ravel()).reshape(nz, nr)      # node charges per volt
    top, on = np.argmin(abs(z - d / 2)), r <= a + 1e-9
    return r, z, V, C, a, R, r[on], q[top, on]


def kirchhoff(a, d):
    """Thin circular plates in uniform medium (air), valid for d << a."""
    a, d = a * 1e-3, d * 1e-3
    return EPS0 * (np.pi * a * a / d + a * (np.log(16 * np.pi * a / d) - 1))


def header_card():
    """Draw the university / student title card as an image (drawn at 2x for sharpness)."""
    W, Hc = 2000, 320
    navy, blue = np.array((12, 26, 64)), np.array((28, 66, 138))
    t = np.linspace(0, 1, W)[None, :, None]
    bg = Image.fromarray(np.repeat(navy + (blue - navy) * t, Hc, 0).astype(np.uint8)).convert("RGBA")
    mask = Image.new("L", (W, Hc), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, W - 1, Hc - 1), 36, fill=255)
    bg.putalpha(mask)
    draw = ImageDraw.Draw(bg)

    def font(size, bold=False):
        for name in (("segoeuib.ttf", "arialbd.ttf", "DejaVuSans-Bold.ttf") if bold
                     else ("segoeui.ttf", "arial.ttf", "DejaVuSans.ttf")):
            try:
                return ImageFont.truetype(name, size)
            except OSError:
                pass
        return ImageFont.load_default(size)

    gold, white, soft = "#ffc43d", "#ffffff", "#b9c8ee"
    # university logo (white, transparent background), embedded so no extra file is needed
    logo = Image.open(io.BytesIO(base64.b64decode(LOGO))).convert("RGBA")
    logo = logo.resize((round(logo.width * 280 / logo.height), 280), Image.LANCZOS)
    bg.alpha_composite(logo, (48, 20))
    x = 48 + logo.width + 56

    draw.text((x, 56), "SAHAND UNIVERSITY", font=font(68, True), fill=white)
    draw.text((x, 142), "OF TECHNOLOGY", font=font(42), fill=soft)
    draw.text((x, 224), "Electromagnetics", font=font(42, True), fill=gold)
    draw.line((1380, 56, 1380, 264), fill="#5b74b8", width=3)
    draw.text((1944, 48), "Amir Arzani", font=font(76, True), fill=white, anchor="ra")
    draw.text((1944, 150), "ID  4041131004", font=font(44), fill=soft, anchor="ra")
    draw.text((1944, 224), "amirarzani.ir", font=font(46, True), fill="#5fd4ff", anchor="ra")
    global ADDRESS_BOX                                  # clickable area of the web address (image pixels)
    ADDRESS_BOX = draw.textbbox((1944, 224), "amirarzani.ir", font=font(46, True), anchor="ra")
    path = Path(tempfile.gettempdir()) / "capacitor_header.png"
    bg.save(path)
    return str(path)


# ------------------------------ user interface ------------------------------
MAT_COLOR = ["#bfe3ff", "#d9b384", "#8a5142", "#4a241c"]     # illustrative
SIGN_PLUS = pv.Box((-.17, .17, -.04, .04, -.045, .045)).merge(pv.Box((-.045, .045, -.04, .04, -.17, .17)))
SIGN_MINUS = pv.Box((-.17, .17, -.04, .04, -.05, .05))


def disc(radius, y0, y1):
    return pv.Cylinder(center=(0, (y0 + y1) / 2, 0), direction=(0, 1, 0),
                       radius=radius, height=y1 - y0, resolution=90)


def section(D, d, er, V0):
    """Computed (r, z) solution mirrored into a grid with V and E fields."""
    r, z, V, *_ = solve(D, d, er)
    ir, iz = r <= D / 2 + 1.5, np.abs(z) <= d / 2 + 1.5
    rs, zs, Vs = r[ir], z[iz], V[np.ix_(iz, ir)] * V0
    x = np.r_[-rs[:0:-1], rs]
    Vm = np.c_[Vs[:, :0:-1], Vs]
    X, Z = np.meshgrid(x, zs)
    grid = pv.StructuredGrid(X, np.zeros_like(X), Z)
    grid["V (volt)"] = Vm.ravel(order="F")
    Ez, Ex = np.gradient(-Vm, zs * 1e-3, x * 1e-3)
    grid["E"] = np.c_[Ex.ravel(order="F"), 0 * X.ravel(), Ez.ravel(order="F")]
    return grid


def streamlines(grid, xs, D):
    seeds = pv.PolyData(np.c_[xs, 0 * xs, 0 * xs])
    return grid.streamlines_from_source(seeds, vectors="E", integration_direction="both",
                                        max_length=4 * D, terminal_speed=1e-9)


@lru_cache(maxsize=32)
def section_cache(D, d, er):
    """Cross-section grid and its field lines at 1 V (shape is independent of V)."""
    grid = section(D, d, er, 1.0)
    R = D / 2
    return grid, None, grid.contour(11, scalars="V (volt)")


@lru_cache(maxsize=64)
def dlines(D, d, er, n):
    """n field lines of the cross-section (equal flux per line)."""
    return streamlines(section_cache(D, d, er)[0], np.linspace(-D / 2 - .8, D / 2 + .8, n), D)


@lru_cache(maxsize=64)
def fringing(D, d, er, count):
    """Computed edge field lines revolved about the disc axis, merged into one mesh."""
    a, R = D / 2 - .5, D / 2
    lines = streamlines(section_cache(D, d, er)[0], np.linspace(a - .2, R + 1.2, count), D)
    flat = lines.points.copy()
    copies = []
    for ang in np.linspace(0, 2 * np.pi, 16, endpoint=False):
        m = lines.copy()
        m.points = np.c_[flat[:, 0] * np.cos(ang), -flat[:, 2], flat[:, 0] * np.sin(ang)]
        copies.append(m.extract_points(flat[:, 0] > 0, adjacent_cells=False))
    return pv.merge(copies, merge_points=False)


def charge_points(n, r_on, q_on):
    """Sunflower pattern whose radial density follows the COMPUTED surface charge."""
    cdf = np.cumsum(q_on) / q_on.sum()
    k = np.arange(n)
    rad = np.interp((k + .5) / n, np.r_[0, cdf], np.r_[0, r_on])
    ang = k * 2.39996
    return np.c_[rad * np.cos(ang), 0 * k, rad * np.sin(ang)]


SITE_URL = "https://amirarzani.ir"
ADDRESS_BOX = (0, 0, 0, 0)


class ClickableCard(QtWidgets.QLabel):
    """Header card; clicking the web address opens the site in the default browser."""

    def __init__(self, pixmap, full_size):
        super().__init__()
        self.setPixmap(pixmap)
        self.scale = pixmap.height() / full_size
        self.setMouseTracking(True)
        self.setToolTip(f"Click the address to open {SITE_URL}")

    def on_link(self, pos):
        pm = self.pixmap()
        x = pos.x() / self.scale
        y = (pos.y() - (self.height() - pm.height()) / 2) / self.scale
        x0, y0, x1, y1 = ADDRESS_BOX
        return x0 - 20 <= x <= x1 + 20 and y0 - 20 <= y <= y1 + 20

    def mouseMoveEvent(self, event):
        self.setCursor(QtCore.Qt.PointingHandCursor if self.on_link(event.pos()) else QtCore.Qt.ArrowCursor)

    def mousePressEvent(self, event):
        if event.button() == QtCore.Qt.LeftButton and self.on_link(event.pos()):
            QtGui.QDesktopServices.openUrl(QtCore.QUrl(SITE_URL))


class Lab(QtWidgets.QMainWindow):
    checkReady = QtCore.Signal(object)

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ceramic Capacitor Lab - Amir Arzani")
        self.resize(1600, 960)
        root = QtWidgets.QWidget()
        self.setCentralWidget(root)
        main = QtWidgets.QVBoxLayout(root)
        top = QtWidgets.QHBoxLayout()
        card_path = header_card()
        card = ClickableCard(QtGui.QPixmap(card_path).scaledToHeight(120, QtCore.Qt.SmoothTransformation),
                             QtGui.QPixmap(card_path).height())
        title = QtWidgets.QLabel("CERAMIC CAPACITOR LAB\nAxisymmetric electrostatic field analysis")
        title.setObjectName("title")
        title.setAlignment(QtCore.Qt.AlignRight | QtCore.Qt.AlignVCenter)
        top.addWidget(card)
        top.addWidget(title, 1)
        main.addLayout(top)
        body = QtWidgets.QHBoxLayout()
        main.addLayout(body, 1)

        side = QtWidgets.QVBoxLayout()
        panel = QtWidgets.QWidget()
        panel.setLayout(side)
        panel.setFixedWidth(310)
        body.addWidget(panel)

        def group(name):
            box = QtWidgets.QGroupBox(name)
            form = QtWidgets.QVBoxLayout(box)
            side.addWidget(box)
            return form

        self.timer = QtCore.QTimer(singleShot=True, interval=90, timeout=self.refresh)

        self.defaults = []
        self.air, self.air_busy = {}, set()
        self.checkReady.connect(self.store_check)

        def slider(form, name, lo, hi, init, scale, unit):
            label = QtWidgets.QLabel()
            s = QtWidgets.QSlider(QtCore.Qt.Horizontal)
            s.setRange(round(lo / scale), round(hi / scale))
            show = lambda v: label.setText(f"{name}:  {v * scale:g} {unit}")
            s.valueChanged.connect(show)
            s.valueChanged.connect(lambda _: self.timer.start())
            s.setValue(round(init / scale))
            show(s.value())
            self.defaults.append((s, s.value()))
            form.addWidget(label)
            form.addWidget(s)
            return lambda: round(s.value() * scale, 2)

        play = QtWidgets.QPushButton("▶   ANIMATE CHARGING")
        play.setObjectName("play")
        play.clicked.connect(self.animate)
        side.addWidget(play)
        geo = group("1 | GEOMETRY")
        self.D = slider(geo, "Disc diameter", 6, 14, 10, 0.5, "mm")
        self.d = slider(geo, "Dielectric thickness", 0.3, 2, 1, 0.1, "mm")
        mat = group("2 | DIELECTRIC MATERIAL")
        self.mat = QtWidgets.QComboBox()
        self.mat.addItems([f"{n}   (εr = {e})" for n, e in MATERIALS])
        self.mat.setCurrentIndex(2)
        self.mat.currentIndexChanged.connect(lambda _: self.timer.start())
        mat.addWidget(self.mat)
        exc = group("3 | EXCITATION AND ENVIRONMENT")
        self.V = slider(exc, "Applied voltage", 1, 100, 50, 1, "V")
        self.T = slider(exc, "Temperature", -55, 125, 25, 5, "°C")
        view = group("4 | 3D VIEW")
        self.physics = QtWidgets.QCheckBox("Physics view (exploded, not to scale)")
        self.cut = QtWidgets.QCheckBox("Cut-away (shows − charges)")
        self.labels = QtWidgets.QCheckBox("Part labels")
        self.lines = QtWidgets.QCheckBox("Electric field lines")
        for box, on in ((self.physics, False), (self.cut, True), (self.labels, True), (self.lines, True)):
            box.setChecked(on)
            view.addWidget(box)
        self.physics.toggled.connect(lambda _: (self.refresh(), self.set_camera()))
        for box in (self.cut, self.labels):
            box.toggled.connect(lambda _: self.timer.start())
        self.lines.toggled.connect(lambda _: self.timer.start())
        save = QtWidgets.QPushButton("Export screenshot (PNG)")
        save.clicked.connect(lambda: self.grab().save("capacitor_result.png"))
        side.addWidget(save)
        reset = QtWidgets.QPushButton("Reset to defaults")
        reset.clicked.connect(self.reset)
        side.addWidget(reset)
        side.addStretch()

        def viewport(name, stretch, parent):
            box = QtWidgets.QGroupBox(name)
            lay = QtWidgets.QVBoxLayout(box)
            p = QtInteractor(box)
            p.set_background("white")
            lay.addWidget(p.interactor)
            parent.addWidget(box, stretch)
            return p

        self.v3d = viewport("3D MODEL", 5, body)
        right = QtWidgets.QVBoxLayout()
        body.addLayout(right, 4)
        self.v2d = viewport("CROSS-SECTION  |  potential, equipotentials (white), field (black)", 3, right)
        self.table = QtWidgets.QTableWidget(16, 2)
        self.table.setHorizontalHeaderLabels(["Quantity", "Value"])
        self.table.verticalHeader().hide()
        self.table.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        self.table.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self.table.setFixedHeight(440)
        self.table.verticalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        self.table.setVerticalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        self.table.setAlternatingRowColors(True)
        right.addWidget(self.table)
        self.statusBar().showMessage("Charge-sign and dipole counts are illustrative (log scale); "
                                     "values in the table are computed.")
        self.refresh()
        self.set_camera()
        self.v2d.camera_position = [(0, -40, 0), (0, 0, 0), (0, 0, 1)]
        self.v2d.enable_parallel_projection()
        self.v2d.interactor.setEnabled(False)          # static view: no rotate / zoom / pan
        self.fit2d()

    def reset(self):
        for s, v in self.defaults:
            s.setValue(v)
        self.mat.setCurrentIndex(2)
        self.physics.setChecked(False)
        self.labels.setChecked(True)
        self.cut.setChecked(True)
        self.lines.setChecked(True)
        self.set_camera()

    def fit2d(self):
        """Fit the whole cross-section into the 2-D panel."""
        widget = self.v2d.interactor
        aspect = widget.width() / max(widget.height(), 1)
        self.v2d.camera.parallel_scale = 1.04 * max((self.D() / 2 + 1.5) / aspect, self.d() / 2 + 1.5)
        self.v2d.render()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        if hasattr(self, "v2d"):
            QtCore.QTimer.singleShot(0, self.fit2d)

    def set_camera(self):
        self.v3d.camera_position = ([(54, -18, 14), (0, 0, -1), (0, 0, 1)] if self.physics.isChecked()
                                    else [(5, -52, 8), (-1, 0, -3), (0, 0, 1)])

    def values(self):
        D, d, V0, k = self.D(), self.d(), self.V(), self.mat.currentIndex()
        return D, d, V0, k, er_effective(k, MATERIALS[k][1], V0, d, self.T())

    def charges(self, fraction=1.0):
        """Draw +/- signs; their number grows with log10(Q)."""
        D, d, V0, k, er = self.values()
        sol = solve(D, d, er)
        Q_pC = sol[3] * V0 * 1e12
        n = max(2, int(fraction * (20 + 35 * max(np.log10(Q_pC), 0))))
        pts = charge_points(n, sol[6], sol[7])
        phys = self.physics.isChecked()
        half = (1.5 + d) if phys else d / 2
        keep = ~((pts[:, 0] > 0) & (pts[:, 2] > 0)) if self.cut.isChecked() and not phys else slice(None)
        for name, sign, y, color, P in (("qp", SIGN_PLUS, -half - .14, "#e3172f", pts[keep]),
                                        ("qm", SIGN_MINUS, half - .14, "#1457d9", pts)):
            cloud = pv.PolyData(P + (0, y, 0))
            self.v3d.add_mesh(cloud.glyph(geom=sign, orient=False, scale=False),
                              name=name, color=color, reset_camera=False)

    def model(self):
        D, d, V0, k, er = self.values()
        p, R, a = self.v3d, D / 2, D / 2 - .5
        phys = self.physics.isChecked()
        half = (1.5 + d) if phys else d / 2
        p.clear_actors()

        def add(mesh, color, **kw):
            p.add_mesh(mesh, color=color, smooth_shading=True, split_sharp_edges=True,
                       reset_camera=False, **kw)

        cut = self.cut.isChecked() and not phys
        wedge = lambda m: m.clip_box((0, 99, -99, 99, 0, 99), invert=True) if cut else m   # remove one quadrant
        add(wedge(disc(R, -half, half)), MAT_COLOR[k], opacity=0.16 if phys else 1)
        add(wedge(disc(a, -half - .07, -half)), "#b4bcc4", specular=.8, opacity=0.55 if phys else 1)
        add(disc(a, half, half + .07), "#b4bcc4", specular=.8, opacity=0.55 if phys else 1)
        if not phys:
            add(disc(R + COAT, half, half + COAT), "#e8b800")
            add(disc(R + COAT, -half - COAT, half).clip(normal=(1, 0, 0), origin=(-.62 * R, 0, 0)), "#f4c900")
        front = -half - (.25 if phys else COAT + .25)
        leads = [[(.15 * R, -half - .3, .35 * R), (-.45 * R, front, -.35 * R), (-.5 * R, front, -R - .5),
                  (-.5 * R, front, -R - 1.6), (-.68 * R, front, -R - 2.1), (-.5 * R, front, -R - 2.6),
                  (-.5 * R, front, -R - 6)],
                 [(.4 * R, half + .2, -.3 * R), (.45 * R, half + .2, -R - .8), (.45 * R, half + .2, -R - 1.6),
                  (.27 * R, half + .2, -R - 2.1), (.45 * R, half + .2, -R - 2.6), (.45 * R, half + .2, -R - 6)]]
        for pts in leads:
            add(pv.Spline(np.array(pts, float), 150).tube(radius=.22), "#c9ced3", specular=1)

        count = 3 + int(V0 // 12)                       # more lines at higher voltage
        hot = pv.Color("#ffb000" if V0 < 34 else "#ff6a00" if V0 < 67 else "#d5001c")
        if self.lines.isChecked() and not phys:         # computed fringing field, revolved
            p.add_mesh(fringing(D, d, er, count), color=hot, line_width=2, reset_camera=False)
        if phys:
            if self.lines.isChecked():                  # uniform field inside: + to -
                arrows = [pv.Arrow(start=(q[0], -half + .2, q[2]), direction=(0, 1, 0), scale=2 * half - .4,
                                   shaft_radius=.05 / (2 * half), tip_radius=.17 / (2 * half),
                                   tip_length=.4 / (2 * half))
                          for q in charge_points(2 * count, np.array([a * .9]), np.array([1.0]))]
                add(pv.merge(arrows), hot)
            ndip = int(12 * np.log10(er))               # polarisation grows with eps_r
            if ndip:
                rng = np.random.default_rng(1)
                rad, ang = a * np.sqrt(rng.random(ndip)), rng.random(ndip) * 2 * np.pi
                c = np.c_[rad * np.cos(ang), rng.uniform(-.75, .75, ndip) * half, rad * np.sin(ang)]
                for shift, color in ((-.17, "#1457d9"), (.17, "#e3172f")):   # -q faces the + plate
                    ball = pv.PolyData(c + (0, shift, 0)).glyph(geom=pv.Sphere(radius=.14), orient=False, scale=False)
                    add(ball, color)
        self.charges()
        if not phys:                                    # dimension line  Ø D
            zt = R + COAT + 1.0
            for pa, pb in (((-R, front, zt), (R, front, zt)), ((-R, front, zt - .3), (-R, front, zt + .3)),
                           ((R, front, zt - .3), (R, front, zt + .3))):
                p.add_mesh(pv.Line(pa, pb), color="#14213d", line_width=2, reset_camera=False)
            p.add_point_labels([(0, front, zt + .5)], [f"Ø {D:g} mm"], font_size=15, text_color="#14213d",
                               shape=None, show_points=False, always_visible=True, reset_camera=False)

        if self.labels.isChecked() and not phys:
            for text, (lx, lz), (tx, tz) in [
                    ("Protective\ncoating", (-2.3 * R, .9 * R), (-.85 * R, .55 * R)),
                    ("Ceramic disc\n(dielectric)", (1.35 * R, .95 * R), (.68 * R, .68 * R)),
                    ("Electrode", (-2.3 * R, -.25 * R), (-.15 * R, -.3 * R)),
                    ("Hold-off kink", (-2.4 * R, -R - 2.1), (-.72 * R, -R - 2.1)),
                    ("Connecting\nwire", (1.3 * R, -R - 3.6), (.5 * R, -R - 4.2))]:
                start = np.array((lx + (R if lx < 0 else 0), front, lz))
                vec = np.array((tx, front, tz)) - start
                L = np.linalg.norm(vec)
                add(pv.Arrow(start=start, direction=vec, scale=L, shaft_radius=.06 / L,
                             tip_radius=.2 / L, tip_length=.7 / L), "#c1121f")
                p.add_point_labels([(lx, front, lz)], [text], font_size=15, text_color="black",
                                   shape=None, show_points=False, always_visible=True, reset_camera=False)

    def section_view(self):
        D, d, V0, k, er = self.values()
        p, R, a = self.v2d, D / 2, D / 2 - .5
        grid, _, equi = section_cache(D, d, er)
        kw = dict(reset_camera=False)
        if getattr(self, "shown", None) != (D, d, er):  # geometry-dependent drawing
            self.shown = (D, d, er)
            for n in ("ann", "dim"):
                p.remove_actor(n)
            p.add_mesh(equi, name="equi", color="white", **kw)
            for sgn in (1, -1):
                p.add_mesh(pv.Line((-a, -.03, sgn * d / 2), (a, -.03, sgn * d / 2)), name=f"el{sgn}",
                           color="#33383d", line_width=7, **kw)
            xd = R + .95                                # dimension line for the thickness d
            dim = pv.merge([pv.Line((xd, -.03, -d / 2), (xd, -.03, d / 2)),
                            pv.Line((xd - .2, -.03, d / 2), (xd + .2, -.03, d / 2)),
                            pv.Line((xd - .2, -.03, -d / 2), (xd + .2, -.03, -d / 2))])
            p.add_mesh(dim, name="dim", color="black", line_width=2, **kw)
            p.add_point_labels([(-R * .7, 0, d / 2 + .95), (-R * .7, 0, -d / 2 - .95), (R * .12, 0, d / 2 + .95)],
                               ["Top electrode  +V/2", "Bottom electrode  −V/2",
                                f"Dielectric thickness  d = {d:g} mm"], name="ann", font_size=11,
                               text_color="black", shape=None, show_points=False, **kw)

        # --- everything below depends on voltage and/or material ---
        g = grid.copy()
        g["V (volt)"] = grid["V (volt)"] * V0           # true volts on the colour map
        p.add_mesh(g, name="map", scalars="V (volt)", cmap="coolwarm", clim=(-V0 / 2, V0 / 2),
                   lighting=False, scalar_bar_args=dict(title="Potential (V)", color="black", vertical=False,
                   position_x=.27, position_y=.03, width=.46, height=.07, n_labels=5, fmt="%.0f", title_font_size=11, label_font_size=10), **kw)
        p.add_mesh(pv.Plane(center=(0, -.01, 0), direction=(0, 1, 0), i_size=d, j_size=D),
                   name="diel", color=MAT_COLOR[k], opacity=.5, **kw)
        for name, size, color in (("coat", R + COAT, "#e8b800"), ("cer", R, "#6b3f35")):
            h = d / 2 + (COAT if name == "coat" else 0)
            p.add_mesh(pv.lines_from_points(np.array([(-size, -.02, -h), (size, -.02, -h), (size, -.02, h),
                                                      (-size, -.02, h), (-size, -.02, -h)])),
                       name=name, color=color, line_width=3, **kw)
        Q_pC = solve(D, d, er)[3] * V0 * 1e12
        logq = max(np.log10(Q_pC), 0)
        p.add_mesh(dlines(D, d, er, int(10 + 7 * logq)), name="flux", color="black", line_width=1.6, **kw)

        nf = int(6 + 5 * logq)                           # free charges, density from the computed solution
        nb = int(round(nf * (1 - 1 / er)))               # bound charge: exactly (1 - 1/er) of the free charge
        _, _, _, _, _, _, r_on, q_on = solve(D, d, er)
        pts = charge_points(nf, r_on, q_on)[:, 0] * np.where(np.arange(nf) % 2, 1, -1)
        sc = min(1.0, d / 1.6)
        for name, sign, z, color, xs in (
                ("qft", SIGN_PLUS, d / 2 + .25 * sc, "#e3172f", pts), ("qfb", SIGN_MINUS, -d / 2 - .25 * sc, "#1457d9", pts),
                ("qbt", SIGN_MINUS, d / 2 - .22 * sc, "#1457d9", pts[:nb]), ("qbb", SIGN_PLUS, -d / 2 + .22 * sc, "#e3172f", pts[:nb])):
            if len(xs) == 0:
                p.remove_actor(name)
                continue
            cloud = pv.PolyData(np.c_[xs, np.full(len(xs), -.04), np.full(len(xs), z)])
            p.add_mesh(cloud.glyph(geom=sign.scale(sc * (1 if name.startswith("qf") else .65), inplace=False), orient=False, scale=False),
                       name=name, color=color, **kw)

    def refresh(self):
        D, d, V0, k, er = self.values()
        for view in (self.v3d, self.v2d):
            view.suppress_rendering = True
        self.model()
        self.section_view()
        self.v2d.add_text(f"Dielectric: {MATERIALS[k][0]}  (εr = {er})      V = {V0:g} V\n"
                          "Large signs: free charge on electrodes  |  small signs inside: bound (polarisation) charge",
                          name="legend", position="upper_left", font_size=8, color="#14213d")
        for view in (self.v3d, self.v2d):
            view.suppress_rendering = False
            view.render()
        self.fit2d()
        C, a = solve(D, d, er)[3], D / 2 - .5
        er0, E = MATERIALS[k][1], V0 / d / 1000                        # E in kV/mm
        ideal = EPS0 * er * np.pi * (a * 1e-3)**2 / (d * 1e-3)
        key = (D, d)
        if key not in self.air and key not in self.air_busy:       # validation solve, off the GUI thread
            self.air_busy.add(key)
            threading.Thread(target=self.air_check, args=(D, d), daemon=True).start()
        check = self.air.get(key)
        tau = R_SERIES * C
        tau_text = f"{tau * 1e9:,.1f} ns" if tau < 1e-6 else f"{tau * 1e6:,.2f} µs"
        margin = E / E_BREAK[k] * 100
        rows = [("Capacitance C (simulation)", f"{C * 1e12:,.1f} pF"),
                ("Ideal  ε·A/d", f"{ideal * 1e12:,.1f} pF"),
                ("Charge  Q = C·V", f"{C * V0 * 1e9:,.3f} nC"),
                ("Stored energy  ½CV²", f"{.5 * C * V0**2 * 1e6:,.4f} µJ"),
                ("Field in dielectric  ≈ V/d", f"{E:.3f} kV/mm"),
                ("Flux density  D = ε·E", f"{EPS0 * er * E * 1e9:,.3f} µC/m²"),
                ("Polarisation  P = ε0(εr−1)E", f"{EPS0 * (er - 1) * E * 1e9:,.3f} µC/m²"),
                ("εr nominal (25 °C, 0 V)", f"{er0:g}"),
                ("εr at this V and T", f"{er:g}"),
                ("Capacitance change vs nominal", f"{(er / er0 - 1) * 100:+.1f} %"),
                ("Electrode area  A = πa²", f"{np.pi * a * a:,.1f} mm²"),
                ("Fringing gain  C/C_ideal − 1", f"{(C / ideal - 1) * 100:+.1f} %"),
                ("Energy density  ½εE²", f"{.5 * EPS0 * er * (E * 1e6)**2:,.2f} J/m³"),
                ("Field / breakdown (typical)", f"{margin:.1f} %" + ("   ⚠ BREAKDOWN" if margin >= 100 else "")),
                (f"Charging constant τ = R·C  (R = {R_SERIES / 1e3:g} kΩ)", tau_text),
                ("Air check vs Kirchhoff", "computing…" if check is None else f"{check * 100:+.2f} %")]
        for i, row in enumerate(rows):
            for j, text in enumerate(row):
                self.table.setItem(i, j, QtWidgets.QTableWidgetItem(text))

    def air_check(self, D, d):
        a = D / 2 - .5
        self.checkReady.emit(((D, d), solve(D, d, 1, False)[3] / kirchhoff(a, d) - 1))

    def store_check(self, payload):
        self.air[payload[0]] = payload[1]
        self.air_busy.discard(payload[0])
        if payload[0] == (self.D(), self.d()):
            self.table.setItem(15, 1, QtWidgets.QTableWidgetItem(f"{payload[1] * 100:+.2f} %"))

    def animate(self):
        D, d, V0, k, er = self.values()
        tau = R_SERIES * solve(D, d, er)[3]
        for f in np.linspace(.03, 1, 40):               # RC-like charging curve
            q = (1 - np.exp(-4 * f)) / (1 - np.exp(-4))
            self.charges(q)
            self.v3d.add_text(f"Charging   t = {4 * f:.1f} τ  ({4 * f * tau * 1e6:.2f} µs)    Q = {q:.0%} of final", name="anim",
                              position="upper_left", font_size=12, color="#0a7d3b")
            self.v3d.render()
            QtWidgets.QApplication.processEvents()
            QtCore.QThread.msleep(40)
        self.v3d.remove_actor("anim")
        self.v3d.render()


STYLE = """
QWidget { background:#eef1f6; color:#14213d; font-size:13px; }
QGroupBox { background:white; border:1px solid #c5cede; border-radius:6px; margin-top:20px; padding:8px; font-weight:bold; }
QGroupBox::title { subcontrol-origin:margin; left:8px; color:#1c428a; }
QGroupBox QWidget { background:white; font-weight:normal; }
QPushButton { background:#1c428a; color:white; border-radius:5px; padding:8px; }
QPushButton:hover { background:#2b5cb8; }
QPushButton#play { background:#0a7d3b; font-size:15px; font-weight:bold; padding:12px; }
QPushButton#play:hover { background:#10a04f; }
QGroupBox QPushButton { background:#1c428a; color:white; }
QLabel#title { font-size:21px; font-weight:bold; color:#0c1a40; }
QHeaderView::section { background:#0c1a40; color:white; padding:5px; border:none; }
QTableWidget { background:white; }
"""

def warm_up():
    """Pre-compute the default configuration (same values as the sliders start with)."""
    D, d, V0, k, T = 10.0, 1.0, 50, 2, 25
    er = er_effective(k, MATERIALS[k][1], V0, d, T)
    sol = solve(D, d, er)
    section_cache(D, d, er)
    logq = max(np.log10(sol[3] * V0 * 1e12), 0)
    dlines(D, d, er, int(10 + 7 * logq))
    fringing(D, d, er, 3 + int(V0 // 12))


if __name__ == "__main__":
    app.setStyleSheet(STYLE)
    SPLASH.set(40, "Meshing geometry and solving  ∇·(ε∇V) = 0 …")
    _warm = threading.Thread(target=warm_up, daemon=True)
    _warm.start()
    SPLASH.wait(_warm, 40, 82)
    SPLASH.set(86, "Building the 3-D scene …")
    lab = Lab()
    SPLASH.set(97, "Almost ready …")
    SPLASH.finish(lab)
    app.exec_()