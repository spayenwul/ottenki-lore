# Map of Rahat-Maar on the morning of day 67: planet panel, region panel (to scale), swamp inset.
import sys, math, random
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Ellipse, FancyArrowPatch, Rectangle
from matplotlib.gridspec import GridSpec
import matplotlib.patheffects as pe

plt.rcParams["font.family"] = ["Palatino Linotype", "DejaVu Sans"]
INK = "#3e2c1c"
SAND = "#ead7a8"
SAND_D = "#d8bf86"
PARCH = "#f3e9d2"
SALT = "#f6f3ea"
CORE = "#56653f"
FOG = "#a7b0a0"
WATER = "#7fa3b5"
OCEAN = "#9db7c4"
MARSH = "#8f9e5e"
MARSH_D = "#66753d"
COLD = "#e3eaee"
HIGH = "#bfa47b"
MOUNT = "#7d6142"
TRUNK = "#2f6d8f"
GM = "#b3261e"
halo = [pe.withStroke(linewidth=3, foreground=PARCH)]

def label(ax, x, y, s, size=9, color=INK, ha="center", va="center", style="normal", weight="normal", rot=0):
    ax.text(x, y, s, fontsize=size, color=color, ha=ha, va=va, style=style, weight=weight,
            rotation=rot, path_effects=halo, zorder=20)

def stipple(ax, x0, x1, y0, y1, n, seed, color=SAND_D, size=1.2):
    rnd = random.Random(seed)
    xs = [rnd.uniform(x0, x1) for _ in range(n)]
    ys = [rnd.uniform(y0, y1) for _ in range(n)]
    ax.scatter(xs, ys, s=size, c=color, alpha=0.55, linewidths=0, zorder=1)

def ridge(ax, p0, p1, n, h, color=MOUNT, zorder=6):
    (x0, y0), (x1, y1) = p0, p1
    for i in range(n):
        t = i / max(n - 1, 1)
        x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        ax.add_patch(Polygon([(x - h * 0.6, y - h * 0.35), (x, y + h * 0.65), (x + h * 0.6, y - h * 0.35)],
                             closed=True, fc="#a98b63", ec=color, lw=0.8, zorder=zorder))

def rocks(ax, x, y, r, seed, zorder=7):
    rnd = random.Random(seed)
    for _ in range(5):
        dx, dy = rnd.uniform(-r, r), rnd.uniform(-r * 0.6, r * 0.6)
        ax.add_patch(Polygon([(x + dx - r * 0.35, y + dy - r * 0.2), (x + dx, y + dy + r * 0.35),
                              (x + dx + r * 0.35, y + dy - r * 0.2)], closed=True,
                             fc="#9a8466", ec="#5e4a33", lw=0.6, zorder=zorder))

def swirl(ax, x, y, r, color="#b0864e"):
    t = [i / 40 * 4 * math.pi for i in range(41)]
    xs = [x + r * (k / (4 * math.pi)) * math.cos(k) for k in t]
    ys = [y + r * (k / (4 * math.pi)) * math.sin(k) for k in t]
    ax.plot(xs, ys, color=color, lw=1.0, zorder=8)

def scalebar(ax, x, y, length, text, h):
    ax.add_patch(Rectangle((x, y), length / 2, h, fc=INK, ec=INK, zorder=15))
    ax.add_patch(Rectangle((x + length / 2, y), length / 2, h, fc=PARCH, ec=INK, zorder=15))
    label(ax, x + length / 2, y - h * 2.2, text, size=8)

def north(ax, x, y, s):
    ax.add_patch(FancyArrowPatch((x, y - s), (x, y + s), arrowstyle="-|>", mutation_scale=14, color=INK, zorder=15))
    ax.text(x, y + s * 1.7, "С", fontsize=11, color=INK, ha="center", va="center", weight="bold", zorder=20)

def frame(ax):
    for sp in ax.spines.values():
        sp.set_color(INK); sp.set_linewidth(1.2)
    ax.set_xticks([]); ax.set_yticks([])


def legend_box(ax, gm):
    x0, y0, w, h = -155, -203, 112, 74 if gm else 64
    ax.add_patch(Rectangle((x0, y0), w, h, fc=PARCH, ec=INK, lw=0.8, alpha=0.92, zorder=16))
    rows = [("star", "храм Рияды · Дверь"), ("sq", "касан, караван-сарай"), ("x", "точка закрытия ствола"),
            ("trunk", "глубокий ствол (… — не прослежен)"), ("twins", "путь близняшек"),
            ("agn", "ночной путь Агнейра"), ("dia", "путь диаспоры")]
    if gm:
        rows.append(("gm", "только мастеру"))
    for i, (k, t) in enumerate(rows):
        yy = y0 + h - 7 - i * 8.6
        xx = x0 + 9
        if k == "star": ax.plot(xx, yy, marker="*", ms=10, color="#b8860b", mec=INK, zorder=17)
        if k == "sq": ax.plot(xx, yy, marker="s", ms=5, color=INK, zorder=17)
        if k == "x": ax.plot(xx, yy, marker="x", ms=7, mew=2, color="#1b3e52", zorder=17)
        if k == "trunk": ax.plot([xx - 6, xx + 6], [yy, yy], color=TRUNK, lw=2.2, zorder=17)
        if k == "twins": ax.plot([xx - 6, xx + 6], [yy, yy], color="#a0522d", lw=1.8, ls=(0, (1, 2.2)), zorder=17)
        if k == "agn": ax.plot([xx - 6, xx + 6], [yy, yy], color="#5b3a8c", lw=1.5, ls=(0, (6, 3)), zorder=17)
        if k == "dia": ax.plot([xx - 6, xx + 6], [yy, yy], color="#8b4513", lw=1.2, ls=(0, (6, 2, 1, 2)), zorder=17)
        if k == "gm": ax.plot(xx, yy, marker="^", ms=7, color=GM, zorder=17)
        ax.text(xx + 10, yy, t, fontsize=7.5, color=INK, va="center", zorder=17)

def region(ax, gm):
    ax.set_facecolor(SAND)
    ax.set_xlim(-160, 230); ax.set_ylim(-205, 205); ax.set_aspect("equal")
    stipple(ax, -160, 230, -205, 205, 2600, 1)
    # Kashar's marsh belt beyond the Kahir ridge: x + y >= 232
    ax.add_patch(Polygon([(27, 205), (230, 205), (230, 2)], closed=True, fc=MARSH, ec=MARSH_D, lw=1.2,
                         hatch="////", alpha=0.9, zorder=2))
    for k, (a, b) in enumerate([((70, 205), (230, 120)), ((110, 205), (230, 160)), ((40, 205), (230, 70))]):
        xs = [a[0] + (b[0] - a[0]) * t / 30 for t in range(31)]
        ys = [a[1] + (b[1] - a[1]) * t / 30 + 4 * math.sin(t * 0.9 + k) for t in range(31)]
        ax.plot(xs, ys, color=WATER, lw=1.6, zorder=3)
    label(ax, 170, 150, "ПОЯС ТОПЕЙ КАШАРА\nвотчина бога вод и туманов", size=10.5, weight="bold", color="#3f4a22")
    label(ax, 186, 104, "→ к восточному морю", size=8, style="italic", color="#3f4a22")
    # Kahir ridge (x + y = 185) and Alamia's storms on its desert side
    ridge(ax, (40, 145), (145, 40), 15, 9)
    label(ax, 104, 98, "хребет Кахир", size=9.5, style="italic", rot=-45)
    for x, y in [(60, 102), (85, 77), (110, 52), (40, 124)]:
        swirl(ax, x, y, 6)
    label(ax, 132, 22, "бури Аламии\nна подступах", size=8, style="italic", color="#8a5d27")
    # Bone Peaks and Al-Hamra
    ridge(ax, (-50, -113), (45, -110), 12, 8)
    label(ax, 0, -128, "Костяные Пики", size=9.5, style="italic")
    ax.plot(0, -97, marker="s", ms=5, color=INK, zorder=12)
    label(ax, 0, -88, "Аль-Хамра", size=8.5)
    # Hassir's lake, Ugarit ruins
    ax.add_patch(Ellipse((19, -46), 14, 8, fc=WATER, ec="#4f7387", lw=1, zorder=5))
    label(ax, 19, -60, "озеро Хассира · руины Угарита\nкратер Великого Червя · диаспора", size=8)
    # Al-Jabri rocks
    rocks(ax, -14, 52, 7, 3)
    label(ax, -14, 64, "Аль-Джабри (скалы)", size=8.5)
    # swamp (to scale): white ring r=20, core r=6.5
    ax.add_patch(Circle((0, 0), 20, fc=SALT, ec="#bdb6a5", lw=1, zorder=5))
    ax.add_patch(Circle((0, 0), 6.5, fc=CORE, ec="#3d4a2c", lw=0.8, zorder=6))
    label(ax, -40, 22, "Касан Калафат\nболото: ядро ~7 км,\nбелая полоса до 20 км", size=8.5)
    ax.plot([-22, -8], [18, 5], color=INK, lw=0.6, zorder=6)
    # deep trunk: traced to ~60 km, then dotted to the foothills
    ax.plot([4, 43], [4, 43], color=TRUNK, lw=2.4, zorder=9)
    ax.plot([43, 80], [43, 80], color=TRUNK, lw=2.0, ls=(0, (2, 2)), zorder=9)
    ax.plot(24, 24, marker="x", ms=9, mew=2.4, color="#1b3e52", zorder=10)
    label(ax, 66, 30, "глубокий ствол кяриза\n(прослежен 40+ км)\n× точка закрытия", size=8, color="#1b3e52")
    # eastern rocks / forward camp, temple, routes
    rocks(ax, 23, 1, 4, 5)
    label(ax, 30, 13, "восточный скальный выход\nпередовой лагерь", size=8, ha="left")
    ax.plot(122, -44, marker="*", ms=14, color="#b8860b", mec=INK, zorder=12)
    label(ax, 136, -62, "храм Рияды · грот Источника\nДверь ↔ башня Агнейра", size=8.5, weight="bold")
    ax.plot([121, 95, 60, 21], [-47, -42, -30, -4], color="#a0522d", lw=1.8, ls=(0, (1, 2.2)), zorder=8)
    label(ax, 46, -31, "путь близняшек ~4 дня", size=8, color="#7a3b1c", rot=-34)
    ax.plot([118, 90, 55, 26], [-38, -24, -8, 2], color="#5b3a8c", lw=1.5, ls=(0, (6, 3)), zorder=8)
    label(ax, 84, -10, "ночь 67: песком ~110 км", size=8, color="#4b2f73", rot=-24)
    ax.plot([120, 70, 26], [-47, -50, -46], color="#8b4513", lw=1.2, ls=(0, (6, 2, 1, 2)), zorder=8)
    label(ax, 72, -55, "путь диаспоры", size=7.5, color="#6b3410")
    # Al-Zahir
    ax.plot(170, -168, marker="s", ms=5, color=INK, zorder=12)
    label(ax, 170, -180, "Аль-Захир (~250 км)", size=8)
    # off-map pointers
    label(ax, -150, 196, "↑ Соляные Равнины Кавир ~300 км\n↑ Хладные Пустоши (Тулдар) 2 500+ км", size=8, ha="left", va="top")
    label(ax, -152, -8, "← вся пустыня\n«Море Тишины»\nдо западного моря\n~5–6 тыс. км", size=8.5, ha="left", style="italic")
    if gm:
        ax.plot(-9, -10, marker="^", ms=8, color=GM, zorder=13)
        ax.add_patch(FancyArrowPatch((-6, -6), (36, 36), connectionstyle="arc3,rad=-0.45", arrowstyle="-|>",
                                     mutation_scale=11, color=GM, lw=1.3, ls="--", zorder=13))
        label(ax, -58, -30, "охотник, утро 67\n(Бир-Сахель, выжигает яд)\n→ к 68–70 на линию ствола", size=8, color=GM)
    scalebar(ax, 55, -195, 50, "50 км", 3)
    legend_box(ax, gm)
    north(ax, 215, 185, 9)
    frame(ax)
    ax.set_title("Край кампании — восточная окраина Зар'ана (в масштабе)", fontsize=12, color=INK, pad=6)

def inset(ax, gm):
    ax.set_facecolor(SAND)
    ax.set_xlim(-32, 32); ax.set_ylim(-32, 32); ax.set_aspect("equal")
    stipple(ax, -32, 32, -32, 32, 700, 7, size=1.6)
    ax.add_patch(Circle((0, 0), 20, fc=SALT, ec="#9e9786", lw=1.2, ls="--", zorder=2))
    rnd = random.Random(11)
    for _ in range(140):
        r = rnd.uniform(7, 19.5); a = rnd.uniform(0, 2 * math.pi)
        x, y = r * math.cos(a), r * math.sin(a)
        b = rnd.uniform(0, math.pi)
        ax.plot([x, x + 1.1 * math.cos(b)], [y, y + 1.1 * math.sin(b)], color="#cfc8b6", lw=0.7, zorder=3)
    ax.add_patch(Circle((0, 0), 6.5, fc=CORE, ec="#34412a", lw=1, zorder=4))
    for k in range(9):
        a = k / 9 * 2 * math.pi
        ax.add_patch(Circle((3.4 * math.cos(a), 3.4 * math.sin(a)), 2.4, fc=FOG, ec="none", alpha=0.35, zorder=5))
    ax.add_patch(Rectangle((-3, -2.5), 6, 5, fc="none", ec="#e9e3c9", lw=1, ls=":", zorder=6))
    ax.plot(0, 0, marker="s", ms=6, color="#e9d9a0", mec=INK, zorder=7)
    label(ax, 0, -9.2, "Касан под водой\nДом Матери · Шурали", size=7.5)
    ax.plot([2.8, 9.5], [2.2, 7.5], color=INK, lw=0.6, zorder=7)
    label(ax, 13.5, 8.6, "пустота под ядром\n(георазведка)", size=6.8)
    oases = {"Бир-Сахель\nвода чистится": (-5.3, -5.3), "Ханна-аль-Кебир": (0, -11),
             "лагерь Аль-Шарах": (-11, 0), "Бир-Мааруф": (0, 11)}
    for name, (x, y) in oases.items():
        d = math.hypot(x, y)
        ax.plot([x * 6.5 / d, x], [y * 6.5 / d, y], color="#8d8a80", lw=1, ls=(0, (3, 2)), zorder=6)
        ax.plot(x, y, marker="o", ms=5.5, color=WATER, mec="#3f6475", zorder=8)
    label(ax, -12.5, -8.2, "Бир-Сахель\nвода чистится", size=7)
    label(ax, 0, -14, "Ханна-аль-Кебир", size=7)
    label(ax, -11, 3, "лагерь\nАль-Шарах", size=7)
    label(ax, 0, 13.6, "Бир-Мааруф", size=7)
    ax.plot([0, 32], [0, 32], color=TRUNK, lw=2.6, zorder=9)
    ax.plot(24, 24, marker="x", ms=10, mew=2.6, color="#1b3e52", zorder=10)
    label(ax, 17.5, 27.5, "× закрыть ствол\nвне болота", size=7, color="#1b3e52")
    label(ax, 25, 17, "глубокий ствол → СВ,\nк Кахиру", size=7, color="#1b3e52")
    rocks(ax, 23, 0.5, 2.2, 9)
    label(ax, 25.5, -5, "скалы, лагерь", size=7)
    ax.plot(21, -3, marker="P", ms=6, color="#a0522d", zorder=10)
    label(ax, 19, -14.5, "место ритуала (Игра 34):\nкрай — в 800 м к западу", size=6.8, color="#7a3b1c")
    label(ax, -9, 15.5, "белая полоса (соль)", size=7, style="italic")
    label(ax, 14, -24.5, "граница болота на пике (день 53)", size=6.5, style="italic", color="#6e6757")
    if gm:
        ax.plot(-9.5, -10.5, marker="^", ms=8, color=GM, zorder=12)
        label(ax, -20.5, -15, "охотник", size=7.5, color=GM)
    scalebar(ax, -29, -29.5, 10, "10 км", 0.7)
    frame(ax)
    ax.set_title("Болото Калафата — врезка", fontsize=11, color=INK, pad=5)

def planet(ax):
    ax.set_facecolor(OCEAN)
    ax.set_xlim(-6.2, 6.2); ax.set_ylim(-4.6, 5.0); ax.set_aspect("equal")
    cont = [(-4.6, 2.4), (-4.4, 3.6), (-2.5, 4.4), (0.5, 4.6), (3.2, 4.2), (4.9, 3.0), (5.0, 1.0), (4.6, -1.6),
            (3.6, -3.0), (1.6, -3.7), (-0.8, -3.9), (-3.0, -3.3), (-4.3, -1.8), (-4.8, 0.2)]
    ax.add_patch(Polygon(cont, closed=True, fc=SAND, ec="#6d5a3c", lw=1.4, zorder=2))
    ax.add_patch(Polygon([(-4.5, 2.5), (-4.4, 3.6), (-2.5, 4.4), (0.5, 4.6), (3.2, 4.2), (4.85, 3.05), (4.0, 2.7),
                          (1.0, 2.9), (-2.0, 2.8)], closed=True, fc=COLD, ec="#9aa9b0", lw=0.8, zorder=3))
    label(ax, 0.1, 3.75, "ХЛАДНЫЕ ПУСТОШИ — Тулдар", size=9, weight="bold", color="#45606b")
    ax.add_patch(Polygon([(3.0, 2.6), (4.0, 2.7), (4.9, 2.9), (5.0, 1.0), (4.6, -1.6), (3.9, -2.2), (3.0, -1.2),
                          (2.75, 0.6)], closed=True, fc=MARSH, ec=MARSH_D, lw=0.9, hatch="///", zorder=3))
    for k, y0 in enumerate([1.6, 0.4, -0.8]):
        xs = [2.9 + t * 0.075 for t in range(29)]
        ys = [y0 + 0.12 * math.sin(t * 0.8 + k) for t in range(29)]
        ax.plot(xs, ys, color=WATER, lw=1.2, zorder=4)
    label(ax, 3.95, 0.25, "ТОПИ И ДЕЛЬТЫ\nКашар", size=8.5, weight="bold", color="#3f4a22")
    ax.add_patch(Polygon([(-3.0, -3.3), (-0.8, -3.9), (1.6, -3.7), (2.6, -3.2), (1.2, -2.7), (-1.5, -2.7),
                          (-3.4, -2.6)], closed=True, fc=HIGH, ec="#8b7350", lw=0.8, zorder=3))
    ridge(ax, (-2.6, -3.15), (1.6, -3.05), 9, 0.32, zorder=5)
    label(ax, -0.5, -2.45, "горные твердыни — Эль (место ⚑)", size=8, color="#5b4528")
    label(ax, -0.6, 0.6, "ВЕЛИКАЯ ПУСТЫНЯ\n«МОРЕ ТИШИНЫ»\nАламия · ~30 млн км²", size=10.5, weight="bold")
    stipple(ax, -4.2, 2.6, -2.5, 2.6, 900, 21, size=1.0)
    ax.plot(2.55, 0.35, marker="o", ms=7, color=GM, mec=INK, zorder=12)
    label(ax, 2.35, 1.45, "Калафат · Дверь", size=8.5, weight="bold", color="#7a1d17")
    label(ax, -5.55, 1.4, "мировой\nокеан —\nНишар", size=8.5, weight="bold", color="#2f4f5e")
    label(ax, 5.65, -2.8, "восточное\nморе", size=8, color="#2f4f5e")
    for (x, y, w, h) in [(-5.6, -4.0, 1.4, 0.9), (5.2, 4.1, 1.0, 0.7), (-5.7, 4.2, 1.2, 0.8)]:
        ax.add_patch(Ellipse((x, y), w, h, fc="#e2d3b0", ec="#8a7a5a", lw=0.6, alpha=0.7, zorder=2))
    label(ax, -5.4, -3.35, "иные земли ⚖️", size=7, style="italic")
    scalebar(ax, 3.4, -4.3, 1.0, "1 000 км", 0.08)
    frame(ax)
    ax.set_title("Планета Рахат-Маар — земли Пятерых (схема)", fontsize=11, color=INK, pad=5)

def draw(gm, path):
    fig = plt.figure(figsize=(16.6, 11.2), dpi=150, facecolor=PARCH)
    gs = GridSpec(2, 2, figure=fig, width_ratios=[1.55, 1.0], height_ratios=[1, 1],
                  left=0.015, right=0.99, top=0.905, bottom=0.065, wspace=0.04, hspace=0.13)
    region(fig.add_subplot(gs[:, 0]), gm)
    planet(fig.add_subplot(gs[0, 1]))
    inset(fig.add_subplot(gs[1, 1]), gm)
    who = "карта мастера" if gm else "карта игрока"
    fig.suptitle(f"РАХАТ-МААР — утро дня 67  ·  {who}", fontsize=19, color=INK, weight="bold", y=0.965)
    note = ("Слово мастера (11.12.2026): Рахат-Маар — целая планета; Калафат на востоке пустыни, у границ Кашара; "
            "путь близняшек ~4 дня.  Остальные расстояния и площади — предложение свода (⚑).")
    if gm:
        note += "  Красным — только мастеру."
    fig.text(0.5, 0.025, note, ha="center", fontsize=10, color=INK, style="italic")
    fig.savefig(path, facecolor=PARCH)
    plt.close(fig)

if __name__ == "__main__":
    out_dir = sys.argv[1]
    draw(True, out_dir + "/Рахат-Маар — карта мастера (день 67).png")
    draw(False, out_dir + "/Рахат-Маар — карта игрока (день 67).png")
    print("ok")
