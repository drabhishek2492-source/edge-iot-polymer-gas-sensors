"""Figure 1 (three-tier edge IoT framework) for the edge IoT polymer sensor paper.
Straight horizontal/vertical arrows only, so no line crosses another line or a box.
Run: python make_fig1.py   (writes fig1_paper2.png)"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
from matplotlib import font_manager as fm

names = {f.name for f in fm.fontManager.ttflist}
FONT = next((n for n in ("Liberation Serif", "Times New Roman", "DejaVu Serif") if n in names), "serif")
plt.rcParams["font.family"] = FONT
FS = 6.6
DARK, MID, WHITE = "#d4d4d4", "#ececec", "#ffffff"

def canvas(w_px, h_px):
    fig = plt.figure(figsize=(w_px / 300, h_px / 300), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    return fig, ax

def box(ax, cx, y, w, h, text, fill=WHITE):
    ax.add_patch(FancyBboxPatch((cx - w / 2, y), w, h, boxstyle="round,pad=0,rounding_size=0.012",
                                fc=fill, ec="#222", lw=0.7, zorder=3))
    ax.text(cx, y + h / 2, text, ha="center", va="center", fontsize=FS, zorder=4, linespacing=1.25)

def line(ax, pts, arrow=True, dashed=False):
    xs, ys = zip(*pts)
    ls = (0, (3, 2.2)) if dashed else "-"
    ax.plot(xs[:-1] if arrow else xs, ys[:-1] if arrow else ys, color="#222", lw=0.8, ls=ls,
            solid_capstyle="butt", zorder=2)
    if arrow:
        ax.annotate("", xy=pts[-1], xytext=pts[-2],
                    arrowprops=dict(arrowstyle="-|>", color="#222", lw=0.8, shrinkA=0, shrinkB=0,
                                    mutation_scale=7, ls="-"), zorder=5)
        ax.plot([pts[-2][0], pts[-1][0]], [pts[-2][1], pts[-1][1]], color="#222", lw=0.8, ls=ls, zorder=2)

# ---------------- Paper 2 ----------------
def paper2():
    fig, ax = canvas(2152, 1122)
    bands = [("DEVICE TIER", 0.70, 0.985), ("GATEWAY TIER", 0.355, 0.64), ("CLOUD TIER", 0.02, 0.305)]
    for lab, y0, y1 in bands:
        ax.add_patch(Rectangle((0.01, y0), 0.98, y1 - y0, fc="#fafafa", ec="#777", lw=0.6, ls=(0, (2, 2)), zorder=1))
        ax.text(0.02, y1 - 0.018, lab, fontsize=FS, fontweight="bold", va="top", zorder=2)
    h = 0.15
    # device tier (5 boxes)
    dy = 0.715
    dw = 0.15
    dx = [0.10, 0.28, 0.46, 0.64, 0.82]
    dt = ["8 conducting-polymer\nchemiresistors\n+ RH/T chip", "Signal conditioning\n2 Hz sampling\nbaseline R₀",
          "Edge features\n50 numbers\nper 150 s cycle", "TinyML model\n(INT8)\n+ health check", "Uplink\n4–100 B\nper cycle"]
    df = [WHITE, WHITE, WHITE, DARK, WHITE]
    for cx, s, f in zip(dx, dt, df):
        box(ax, cx, dy, dw, h, s, f)
    for a, b in zip(dx[:-1], dx[1:]):
        line(ax, [(a + dw / 2, dy + h / 2), (b - dw / 2, dy + h / 2)])
    # gateway tier (flows right to left, directly under Uplink)
    gy = 0.395
    gx = [0.82, 0.50, 0.18]; gw = [0.20, 0.26, 0.26]
    gt = ["LoRaWAN / BLE / Wi-Fi\nreceiver, MQTT broker", "Drift handling:\nre-centring, few-shot\nrecalibration",
          "Local alarms, buffering,\nsecurity (encryption,\naccess control)"]
    gf = [WHITE, DARK, WHITE]
    for cx, w_, s, f in zip(gx, gw, gt, gf):
        box(ax, cx, gy, w_, h, s, f)
    line(ax, [(dx[4], dy), (dx[4], gy + h)])                               # uplink -> receiver
    line(ax, [(gx[0] - gw[0] / 2, gy + h / 2), (gx[1] + gw[1] / 2, gy + h / 2)])
    line(ax, [(gx[1] - gw[1] / 2, gy + h / 2), (gx[2] + gw[2] / 2, gy + h / 2)])
    # cloud tier
    cy = 0.06
    cx_ = [0.18, 0.50, 0.82]; cw = [0.26, 0.26, 0.20]
    ct = ["Fleet database,\ndashboards, traceability", "Periodic retraining /\nfederated learning",
          "Updated model pushed\nover the air (OTA)"]
    cf = [WHITE, DARK, WHITE]
    for cx, w_, s, f in zip(cx_, cw, ct, cf):
        box(ax, cx, cy, w_, h, s, f)
    gap = 0.33
    line(ax, [(gx[1], gy), (gx[1], gap), (cx_[0], gap), (cx_[0], cy + h)])    # drift -> fleet database
    line(ax, [(cx_[0] + cw[0] / 2, cy + h / 2), (cx_[1] - cw[1] / 2, cy + h / 2)])
    line(ax, [(cx_[1] + cw[1] / 2, cy + h / 2), (cx_[2] - cw[2] / 2, cy + h / 2)])
    # dashed return path: along the right margin, over the device row, down into the TinyML box
    mx, top = 0.958, dy + h + 0.028
    line(ax, [(cx_[2] + cw[2] / 2, cy + h / 2), (mx, cy + h / 2), (mx, top), (dx[3], top), (dx[3], dy + h)], dashed=True)
    fig.savefig("fig1_paper2.png", dpi=300, facecolor="white"); plt.close(fig)

if __name__ == "__main__":
    paper2()
