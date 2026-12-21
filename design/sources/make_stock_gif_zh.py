from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 720
WHITE = "#FFFFFF"
INK = "#0F172A"
TEXT = "#334155"
MUTED = "#64748B"
LIGHT = "#94A3B8"
BORDER = "#DDE5EE"
BARC = "#E2E8F0"
TEAL = "#0D9488"
TEAL_D = "#0F766E"
SOFT = "#F0FDFA"

F_MONO = r"C:\Windows\Fonts\consola.ttf"
F_MONOB = r"C:\Windows\Fonts\consolab.ttf"
F_SANS = r"C:\Windows\Fonts\msyh.ttc"
F_SANSB = r"C:\Windows\Fonts\msyhbd.ttc"

IMG_DIR = Path(r"C:\Users\12628\Desktop\Claude_Pj\Stock_analysis\docs\images")


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


F = {
    "title": font(F_SANSB, 30),
    "sub": font(F_SANS, 16),
    "label": font(F_SANSB, 12.5),
    "h2": font(F_SANSB, 24),
    "body": font(F_SANS, 16),
    "small": font(F_SANS, 13.5),
    "mono": font(F_MONO, 13),
    "end_title": font(F_SANSB, 60),
    "end_sub": font(F_SANS, 24),
    "end_body": font(F_SANS, 16),
    "end_url": font(F_MONOB, 24),
}


def header(d: ImageDraw.ImageDraw):
    d.text((50, 34), "AI Stock Lab", font=F["title"], fill=INK)
    d.text((256, 46), "AI 股票分析提示词回测与选股系统", font=F["sub"], fill=MUTED)
    d.text((1230, 48), "github.com/Zhangfan-io/stock-ai-lab", font=F["mono"], fill=LIGHT, anchor="ra")
    d.line((50, 88, 1230, 88), fill=BARC, width=1)


def rounded_screenshot(img: Image.Image, path: Path, x: int, y: int, w: int) -> tuple[int, int]:
    shot = Image.open(path).convert("RGB")
    h = round(shot.height * w / shot.width)
    shot = shot.resize((w, h), Image.LANCZOS)
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), radius=10, fill=255)
    img.paste(shot, (x, y), mask)
    return w, h


def scene(idx: int) -> Image.Image:
    specs = [
        {
            "file": "screenshot-lists.png",
            "label": "01 · 股票列表",
            "title": "每只股票一眼看清",
            "bullets": [
                "导入股票并维护自定义清单",
                "最近信号、评分与 30 日收益",
                "点击行查看完整分析报告",
            ],
            "stat": "8 只演示股票 · 2 个清单 · 离线演示数据",
        },
        {
            "file": "screenshot-analysis.png",
            "label": "02 · 批量分析",
            "title": "用回测证据比较提示词",
            "bullets": [
                "DeepSeek 批量生成 AI 研报",
                "提示词成绩单：买入收益、95% 置信区间、胜率",
                "同一截止日并排对照两个提示词版本",
            ],
            "stat": "3 买入 / 2 持有 · 对照 HS300 与对照提示词",
        },
        {
            "file": "screenshot-backtest.png",
            "label": "03 · 组合回测",
            "title": "按真实交易规则做回测",
            "bullets": [
                "等权、评分加权或自定义仓位",
                "逐日净值、回撤、基准与超额收益",
                "前复权日线 · 开盘价买入 · T+1 收盘卖出",
            ],
            "stat": "3 个持仓 · 逐日曲线 · 自动抽稀",
        },
    ]
    sp = specs[idx]
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    header(d)

    # screenshot card
    sx, sy, sw = 50, 108, 740
    d.rounded_rectangle((sx - 2, sy - 2, sx + sw + 2, sy + 592), radius=12, fill=WHITE, outline=BORDER, width=2)
    rounded_screenshot(img, IMG_DIR / sp["file"], sx, sy, sw)

    # right column
    rx = 826
    d.text((rx, 130), sp["label"], font=F["label"], fill=TEAL)
    d.text((rx, 160), sp["title"], font=F["h2"], fill=INK)
    yy = 232
    for b in sp["bullets"]:
        d.ellipse((rx, yy + 9, rx + 8, yy + 17), fill=TEAL)
        d.text((rx + 20, yy), b, font=F["body"], fill=TEXT)
        yy += 46
    d.line((rx, 396, 1230, 396), fill=BARC, width=1)
    d.text((rx, 416), "亮点", font=F["label"], fill=TEAL)
    tags = ["无未来信息", "前复权", "离线演示", "388 项测试", "MIT 许可"]
    py = 448
    px = rx
    for t in tags:
        tw = d.textlength(t, font=F["small"]) + 26
        if px + tw > 1232:
            px = rx
            py += 42
        d.rounded_rectangle((px, py, px + tw, py + 32), radius=16, fill=SOFT, outline="#99F6E4")
        d.text((px + tw / 2, py + 16), t, font=F["small"], fill=TEAL_D, anchor="mm")
        px += tw + 10
    d.text((rx, 590), sp["stat"], font=F["small"], fill=LIGHT)
    d.text((50, 692), "演示数据为合成数据，仅用于界面展示 · 不构成投资建议", font=F["small"], fill=LIGHT)
    return img


def end_scene() -> Image.Image:
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 6), fill=TEAL)
    d.text((W / 2, 210), "AI Stock Lab", font=F["end_title"], fill=INK, anchor="mm")
    d.text((W / 2, 272), "AI 股票分析提示词回测与选股系统", font=F["end_sub"], fill=TEXT, anchor="mm")
    d.text((W / 2, 306), "DeepSeek 批量研报 · 无未来信息数据 · 前复权组合回测", font=F["end_body"], fill=MUTED, anchor="mm")
    d.line((W / 2 - 70, 346, W / 2 + 70, 346), fill=TEAL, width=3)
    pills = ["DeepSeek", "FastAPI", "AkShare", "Chart.js", "388 项测试", "MIT 许可"]
    widths = [d.textlength(p, font=F["small"]) + 34 for p in pills]
    total = sum(widths) + 12 * (len(pills) - 1)
    px = (W - total) / 2
    for p, w in zip(pills, widths):
        d.rounded_rectangle((px, 388, px + w, 428), radius=20, fill=SOFT, outline="#99F6E4")
        d.text((px + w / 2, 408), p, font=F["small"], fill=TEAL_D, anchor="mm")
        px += w + 12
    d.text((W / 2, 512), "github.com/Zhangfan-io/stock-ai-lab", font=F["end_url"], fill=TEAL_D, anchor="mm")
    d.text((W / 2, 614), "Copyright (c) 2026 zhangfan · SPDX-License-Identifier: MIT", font=F["small"], fill=LIGHT, anchor="mm")
    return img


def fade(a: Image.Image, b: Image.Image, n: int = 5):
    return [Image.blend(a, b, i / n) for i in range(1, n + 1)]


def main() -> None:
    frames: list[Image.Image] = []
    durs: list[int] = []

    def add(im, ms):
        frames.append(im)
        durs.append(ms)

    scenes = [scene(0), scene(1), scene(2)]
    end = end_scene()
    add(scenes[0], 2300)
    for i in range(1, 3):
        for f in fade(scenes[i - 1], scenes[i], 5):
            add(f, 45)
        add(scenes[i], 2500)
    for f in fade(scenes[2], end, 5):
        add(f, 45)
    add(end, 3200)

    out = IMG_DIR / "demo.zh-CN.gif"
    pal = [im.convert("P", palette=Image.ADAPTIVE, colors=96) for im in frames]
    pal[0].save(out, save_all=True, append_images=pal[1:], duration=durs, loop=0, optimize=True, disposal=2)
    print("saved", out, out.stat().st_size, "bytes", "frames", len(pal), "ms", sum(durs))


if __name__ == "__main__":
    main()
