#!/usr/bin/env python3
"""
Render a tokenizer-fertility comparison image from a precomputed JSON
(no tokenization happens here, we only draw what the JSON already contains).

Usage:
    python render_fertility.py                       # uses defaults below
    python render_fertility.py data.json out.png     # override paths

Requires: Pillow  (pip install pillow)
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# ───────────────────────────── CONFIG ─────────────────────────────

INPUT_JSON = "notebook_showcase.json"
OUTPUT_PNG = "tokenizer_fertility.png"

# Languages to show, in order. Code -> prefix searched at the start of "label".
# (generic samples use "generic:en" / "generic:es" instead of ISO-like codes)
LANGUAGES = ["top", "sei", "amu", "eng", "spa"]
LABEL_PREFIX = {"eng": "generic:en", "spa": "generic:es"}
# Optional display-name overrides (otherwise taken from the label after "—")
LANGUAGE_NAMES = {"eng": "Inglés", "spa": "Español"}

# Tokenizers to compare, in order: json `tokenizer_key` -> display name.
TOKENIZERS = {
    "ours": "Tachiwin",
    "cl100k": "GPT-4",
    "deepseek_v4": "DeepSeek",
}
HIGHLIGHT_KEY = "ours"          # drawn with bold label; None to disable

# How the "space" marker (Ġ / ▁) is shown inside capsules: "underscore" | "space"
SPACE_STYLE = "underscore"
SHOW_TOKEN_COUNT = True         # "25 tokens" next to tokenizer name
MAX_TEXT_CHARS = None           # truncate raw text (None = as in the json)
BYTE_REPLACEMENT = "�"          # shown for token fragments that are partial UTF-8

# Layout / style
SCALE = 2                       # supersampling factor (2 = crisp output)
WIDTH = 1500                    # logical px (final = WIDTH * SCALE)
MARGIN = 56
LABEL_COL = 190                 # width of left column with tokenizer names
ROW_GAP = 44                    # vertical space between languages
BLOCK_GAP = 14                  # between tokenizer rows
CAPSULE_PAD_X, CAPSULE_PAD_Y = 9, 5
CAPSULE_GAP = 4
CAPSULE_RADIUS = 9
FONT_SIZE_TEXT = 19
FONT_SIZE_TOKEN = 16
FONT_SIZE_LABEL = 14

BG = (255, 255, 255)
INK = (28, 28, 30)
MUTED = (140, 140, 148)
CAPSULE_INK = (40, 40, 48)
# soft pastel palette, cycled per token
PALETTE = [
    (255, 214, 214), (255, 232, 200), (255, 247, 196), (214, 240, 214),
    (205, 236, 240), (211, 224, 255), (231, 217, 250), (252, 215, 237),
]

# Fonts: first existing path wins. Add your own at the front (e.g. Noto Sans Mono).
FONT_SANS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
    "C:/Windows/Fonts/segoeui.ttf",
    "/System/Library/Fonts/Supplemental/Arial Unicode.ttf",
]
FONT_SANS_BOLD = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
    "C:/Windows/Fonts/segoeuib.ttf",
] + FONT_SANS
FONT_MONO = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    "/usr/share/fonts/truetype/noto/NotoSansMono-Regular.ttf",
    "C:/Windows/Fonts/consola.ttf",
    "/System/Library/Fonts/Menlo.ttc",
]

# ──────────────────────────── DATA HELPERS ────────────────────────────


def _bytes_to_unicode():
    """GPT-2 byte<->unicode table (used by byte-level BPE tokenizers)."""
    bs = (list(range(ord("!"), ord("~") + 1))
          + list(range(ord("¡"), ord("¬") + 1))
          + list(range(ord("®"), ord("ÿ") + 1)))
    cs, n = bs[:], 0
    for b in range(256):
        if b not in bs:
            bs.append(b)
            cs.append(256 + n)
            n += 1
    return dict(zip(bs, map(chr, cs)))


_U2B = {c: b for b, c in _bytes_to_unicode().items()}


def _byte_decode(tok):
    try:
        return bytes(_U2B[c] for c in tok)
    except KeyError:
        return None


def is_byte_level(tokens, reference):
    """True if the tokens are GPT-2 byte-level encoded (Ġ, Ã±...), detected by
    checking that decoding the whole sequence reproduces the reference text."""
    raw = b""
    for t in tokens:
        b = _byte_decode(t)
        if b is None:
            return False
        raw += b
    return raw.decode("utf-8", errors="replace") == reference


def clean_tokens(tokens, reference):
    """Return human-readable token strings (real chars, visible spaces)."""
    byte_level = is_byte_level(tokens, reference)
    out = []
    for t in tokens:
        if byte_level:
            s = _byte_decode(t).decode("utf-8", errors="replace").replace("\ufffd", BYTE_REPLACEMENT)
        else:
            s = t
        s = s.replace("▁", " ").replace("\n", "↵").replace("\t", "⇥")
        if SPACE_STYLE == "underscore":
            s = s.replace(" ", "_")
        out.append(s)
    return out


def find_sample(data, code):
    prefix = LABEL_PREFIX.get(code, code)
    for item in data:
        label = item["label"]
        if label.startswith(prefix + " ") or label == prefix:
            return item
    raise SystemExit(f"No sample found for '{code}' (looked for label starting with '{prefix}')")


def display_name(code, label):
    if code in LANGUAGE_NAMES:
        return LANGUAGE_NAMES[code]
    return label.split("—", 1)[1].strip() if "—" in label else label


# ───────────────────────────── RENDERING ─────────────────────────────


def load_font(paths, size):
    for p in paths:
        if Path(p).exists():
            try:
                return ImageFont.truetype(p, size * SCALE)
            except OSError:
                continue
    return ImageFont.load_default()


def wrap_words(draw, text, font, max_w):
    lines, cur = [], ""
    for w in text.split(" "):
        trial = f"{cur} {w}".strip()
        if cur and draw.textlength(trial, font=font) > max_w:
            lines.append(cur)
            cur = w
        else:
            cur = trial
    if cur:
        lines.append(cur)
    return lines


def layout_capsules(draw, tokens, font, x0, max_x):
    """Flow capsules left->right with wrapping. Returns [(x, line, text, color_idx)], n_lines."""
    s = SCALE
    placed, x, line = [], x0, 0
    for i, t in enumerate(tokens):
        w = draw.textlength(t, font=font) + 2 * CAPSULE_PAD_X * s
        if x + w > max_x and x > x0:
            x, line = x0, line + 1
        placed.append((x, line, t, i))
        x += w + CAPSULE_GAP * s
    return placed, line + 1


def render(data):
    s = SCALE
    f_text = load_font(FONT_SANS, FONT_SIZE_TEXT)
    f_label = load_font(FONT_SANS, FONT_SIZE_LABEL)
    f_label_b = load_font(FONT_SANS_BOLD, FONT_SIZE_LABEL)
    f_tok = load_font(FONT_MONO, FONT_SIZE_TOKEN)

    W = WIDTH * s
    m = MARGIN * s
    x_caps = m + LABEL_COL * s
    max_x = W - m
    cap_h = FONT_SIZE_TOKEN * s + 2 * CAPSULE_PAD_Y * s
    line_h = cap_h + 6 * s

    # Pre-compute everything so we know the image height
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    blocks = []
    for code in LANGUAGES:
        item = find_sample(data, code)
        text = item["text"]
        if MAX_TEXT_CHARS and len(text) > MAX_TEXT_CHARS:
            text = text[:MAX_TEXT_CHARS].rstrip() + "…"
        text_lines = wrap_words(probe, text.replace("\n", " "), f_text, W - 2 * m)
        rows = []
        by_key = {t["tokenizer_key"]: t for t in item["tokenizers"]}
        for key, name in TOKENIZERS.items():
            if key not in by_key:
                raise SystemExit(f"Tokenizer '{key}' missing in sample '{item['label']}'")
            toks = clean_tokens(by_key[key]["tokens"], item["text"])
            placed, n_lines = layout_capsules(probe, toks, f_tok, x_caps, max_x)
            rows.append((key, name, len(toks), placed, n_lines))
        blocks.append((code, display_name(code, item["label"]), text_lines, rows))

    H = m
    for _, _, text_lines, rows in blocks:
        H += 18 * s + len(text_lines) * int(FONT_SIZE_TEXT * 1.45 * s) + 12 * s
        for *_, n_lines in rows:
            H += n_lines * line_h + BLOCK_GAP * s
        H += ROW_GAP * s
    H += m - ROW_GAP * s

    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    y = m
    for code, lang, text_lines, rows in blocks:
        # language tag (small, muted)
        d.text((m, y), f"{code}  ·  {lang}".upper(), font=f_label, fill=MUTED)
        y += 18 * s
        # raw text
        for ln in text_lines:
            d.text((m, y), ln, font=f_text, fill=INK)
            y += int(FONT_SIZE_TEXT * 1.45 * s)
        y += 12 * s
        # tokenizer rows
        for key, name, n_tok, placed, n_lines in rows:
            font = f_label_b if key == HIGHLIGHT_KEY else f_label
            d.text((m, y + CAPSULE_PAD_Y * s), name, font=font,
                   fill=INK if key == HIGHLIGHT_KEY else MUTED)
            if SHOW_TOKEN_COUNT:
                d.text((m, y + CAPSULE_PAD_Y * s + 20 * s), f"{n_tok} tokens",
                       font=f_label, fill=MUTED)
            for x, line, t, i in placed:
                w = d.textlength(t, font=f_tok) + 2 * CAPSULE_PAD_X * s
                top = y + line * line_h
                d.rounded_rectangle([x, top, x + w, top + cap_h],
                                    radius=CAPSULE_RADIUS * s, fill=PALETTE[i % len(PALETTE)])
                d.text((x + CAPSULE_PAD_X * s, top + CAPSULE_PAD_Y * s), t,
                       font=f_tok, fill=CAPSULE_INK)
            y += n_lines * line_h + BLOCK_GAP * s
        y += ROW_GAP * s

    return img


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else INPUT_JSON
    dst = sys.argv[2] if len(sys.argv) > 2 else OUTPUT_PNG
    with open(src, encoding="utf-8") as f:
        data = json.load(f)
    render(data).save(dst)
    print(f"saved {dst}")


if __name__ == "__main__":
    main()
