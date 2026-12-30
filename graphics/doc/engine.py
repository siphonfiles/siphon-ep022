"""Siphon Files motion graphics: a tiny, dependency-light engine (pycairo + ffmpeg).

Why not HyperFrames/Chrome: the render box on proprietarul's Mac (and any CI box) may have
no network to install Chrome; pycairo + ffmpeg are enough for cards, numbers, charts,
diagrams and kinetic type, and everything stays deterministic and free.

A scene is a function draw(ctx, t, d, **params): t = seconds since the scene started,
d = scene duration. The renderer composes scenes over a timeline and pipes BGRA frames
into ffmpeg, in parallel over CPU cores.
"""
import math
import os
import subprocess
from multiprocessing import Pool

import cairo

W, H, FPS = 1920, 1080, 30   # layout coordinates (scenes are drawn in this space)
SCALE = int(os.environ.get("SIPHON_SCALE", "2"))   # 2 -> renders 3840x2160 (4K)
OW, OH = W * SCALE, H * SCALE

# --- brand -------------------------------------------------------------------
# Background: #141920, a dark ink-blue. Lifted slightly off the old #0D0F12 because near-black
# bands and blocks under 8-bit video compression; this tone stays clean on Retina/4K screens.
BG = (0x14 / 255, 0x19 / 255, 0x20 / 255)
AMBER = (1.0, 0xB0 / 255, 0x20 / 255)
INK = (0xED / 255, 0xE8 / 255, 0xDF / 255)
GREY = (0x7A / 255, 0x80 / 255, 0x8A / 255)
DIM = (0x2A / 255, 0x2E / 255, 0x35 / 255)
RED = (0xE5 / 255, 0x48 / 255, 0x4D / 255)
GREEN = (0x3D / 255, 0xD6 / 255, 0x8C / 255)
HEAD = "Lato"            # headline face (Black / Bold weights via fontconfig)
MONO = "Noto Sans Mono"  # data, labels, timestamps
SERIF = "Lora"           # quotes

# --- per-episode theme ----------------------------------------------------------
# SIPHON_THEME=ep002 (Bitget, "night shift in the security office"): petrol-slate background with a
# faint surveillance grid and a slow scan line, signal-cyan accent instead of amber, cool white type,
# IBM Plex Sans Condensed / JetBrains Mono / IBM Plex Serif (all OFL, apt: fonts-ibm-plex,
# fonts-jetbrains-mono). Scene code keeps using the names below (AMBER = "the accent").
THEME = os.environ.get("SIPHON_THEME", "")
if THEME == "ep002":
    BG = (0x0E / 255, 0x1A / 255, 0x1D / 255)
    AMBER = (0x3E / 255, 0xE0 / 255, 0xD0 / 255)
    INK = (0xE4 / 255, 0xEF / 255, 0xEE / 255)
    GREY = (0x7C / 255, 0x93 / 255, 0x96 / 255)
    DIM = (0x1E / 255, 0x30 / 255, 0x33 / 255)
    RED = (0xFF / 255, 0x4D / 255, 0x5E / 255)
    HEAD = "IBM Plex Sans Condensed"
    MONO = "JetBrains Mono"
    SERIF = "IBM Plex Serif"
# SIPHON_THEME=ep003 (Coldcard, "inside the vault"): graphite-steel background with faint brushed-metal
# streaks, the slowly turning rings of a combination dial in a corner and a sparse field of flickering
# points (randomness), entropy-green accent, Inter / Fira Code / Noto Serif (OFL, apt: fonts-inter,
# fonts-firacode, fonts-noto-core).
elif THEME == "ep003":
    BG = (0x10 / 255, 0x13 / 255, 0x16 / 255)
    AMBER = (0x3F / 255, 0xE6 / 255, 0xA0 / 255)
    INK = (0xEC / 255, 0xEF / 255, 0xF1 / 255)
    GREY = (0x8A / 255, 0x94 / 255, 0x9C / 255)
    DIM = (0x1E / 255, 0x24 / 255, 0x28 / 255)
    RED = (0xFF / 255, 0x5A / 255, 0x4E / 255)
    HEAD = "Inter"
    MONO = "Fira Code"
    SERIF = "Noto Serif"
# SIPHON_THEME=ep004 (Ledger implant, "under the inspection lamp"): very dark violet-ink background,
# ultraviolet accent (inspection light / X-ray), red only for the theft; slow cellular signal rings from a
# point in the lower left, fine circuit traces, and an X-ray scan band drifting across.
# Montserrat / IBM Plex Mono / EB Garamond (OFL, apt: fonts-montserrat, fonts-ibm-plex, fonts-ebgaramond).
elif THEME == "ep004":
    BG = (0x13 / 255, 0x0F / 255, 0x1A / 255)
    AMBER = (0x9D / 255, 0x7B / 255, 0xFF / 255)
    INK = (0xEE / 255, 0xEB / 255, 0xF6 / 255)
    GREY = (0x8C / 255, 0x86 / 255, 0xA0 / 255)
    DIM = (0x25 / 255, 0x1F / 255, 0x33 / 255)
    RED = (0xFF / 255, 0x4F / 255, 0x5E / 255)
    HEAD = os.environ.get("SIPHON_HEAD", "Montserrat")
    MONO = os.environ.get("SIPHON_MONO", "IBM Plex Mono")
    SERIF = os.environ.get("SIPHON_SERIF", "EB Garamond")

# SIPHON_THEME=ep005 (10/10 crash, "the order book"): blue-black background, copper accent (sodium lamp),
# red only for liquidations; backdrop: an order-book ladder whose rows thin out, faint price candles falling
# and a slow clock tick in a corner. Barlow Condensed (OFL, downloaded in the workflow) / Noto Sans Mono / Source
# Serif 4 (OFL, downloaded) with Lato / Lora as fallbacks.
elif THEME == "ep005":
    BG = (0x0E / 255, 0x13 / 255, 0x18 / 255)
    AMBER = (0xE0 / 255, 0x7A / 255, 0x3F / 255)
    INK = (0xEE / 255, 0xEA / 255, 0xE4 / 255)
    GREY = (0x84 / 255, 0x8D / 255, 0x96 / 255)
    DIM = (0x1F / 255, 0x27 / 255, 0x2F / 255)
    RED = (0xF0 / 255, 0x46 / 255, 0x4B / 255)
    HEAD = os.environ.get("SIPHON_HEAD", "Barlow Condensed")
    MONO = os.environ.get("SIPHON_MONO", "Noto Sans Mono")
    SERIF = os.environ.get("SIPHON_SERIF", "Source Serif 4")

# SIPHON_THEME=ep006 (AI cryptography scare, "the lock"): near-black slate background, electric-blue accent,
# red only for the crashes; backdrop: the faint curve y^2 = x^3 + 7 with a point walking along it and slow
# columns of hex digits. Oswald (OFL, downloaded) / JetBrains Mono / Noto Serif, Lato / Lora as fallbacks.
elif THEME == "ep006":
    BG = (0x0B / 255, 0x0E / 255, 0x13 / 255)
    AMBER = (0x4C / 255, 0x9B / 255, 0xFF / 255)
    INK = (0xEC / 255, 0xEF / 255, 0xF4 / 255)
    GREY = (0x84 / 255, 0x8E / 255, 0x9C / 255)
    DIM = (0x1A / 255, 0x21 / 255, 0x2B / 255)
    RED = (0xFF / 255, 0x4A / 255, 0x4F / 255)
    HEAD = os.environ.get("SIPHON_HEAD", "Oswald")
    MONO = os.environ.get("SIPHON_MONO", "JetBrains Mono")
    SERIF = os.environ.get("SIPHON_SERIF", "Noto Serif")


# SIPHON_THEME=ep007 (forced sellers, "the lines"): graphite background, hazard-yellow accent, red only for
# liquidations; backdrop: faint dashed liquidation lines on the right, a slow price marker falling through them,
# each line flashing as it is crossed. Space Grotesk / Space Mono (OFL, downloaded) / IBM Plex Serif.
elif THEME == "ep007":
    BG = (0x0F / 255, 0x10 / 255, 0x11 / 255)
    AMBER = (0xF2 / 255, 0xC2 / 255, 0x30 / 255)
    INK = (0xEF / 255, 0xED / 255, 0xE6 / 255)
    GREY = (0x8E / 255, 0x8C / 255, 0x86 / 255)
    DIM = (0x22 / 255, 0x22 / 255, 0x20 / 255)
    RED = (0xFF / 255, 0x4D / 255, 0x3D / 255)
    HEAD = os.environ.get("SIPHON_HEAD", "Space Grotesk")
    MONO = os.environ.get("SIPHON_MONO", "Space Mono")
    SERIF = os.environ.get("SIPHON_SERIF", "IBM Plex Serif")


# SIPHON_THEME=ep008 (Bitcoin never broke, "the lock"): steel-ink background, brass accent (the lock), red only for
# thefts; backdrop: a large faint combination dial in the lower right turning a few degrees at a time, with tick
# marks, and a slow line of key teeth along the bottom. Roboto Condensed / IBM Plex Mono / Noto Serif (apt).
elif THEME == "ep008":
    BG = (0x0D / 255, 0x10 / 255, 0x14 / 255)
    AMBER = (0xD4 / 255, 0xA8 / 255, 0x4A / 255)
    INK = (0xEE / 255, 0xEC / 255, 0xE6 / 255)
    GREY = (0x8A / 255, 0x90 / 255, 0x98 / 255)
    DIM = (0x1D / 255, 0x22 / 255, 0x29 / 255)
    RED = (0xFF / 255, 0x4F / 255, 0x46 / 255)
    HEAD = os.environ.get("SIPHON_HEAD", "Roboto Condensed")
    MONO = os.environ.get("SIPHON_MONO", "IBM Plex Mono")
    SERIF = os.environ.get("SIPHON_SERIF", "Noto Serif")


# SIPHON_THEME=ep009 (Uncle Nearest, "the barrel"): charred-oak background, bourbon-amber accent, ledger cream for
# numbers "in the books", red only for the numbers investors were told; backdrop: faint vertical barrel staves on the
# right and ruled ledger lines scrolling slowly upward. Cormorant Garamond / DM Mono / Inter (OFL, downloaded).
elif THEME == "ep009":
    BG = (0x12 / 255, 0x0D / 255, 0x0A / 255)
    AMBER = (0xD9 / 255, 0x8E / 255, 0x32 / 255)
    INK = (0xEF / 255, 0xE4 / 255, 0xCC / 255)
    GREY = (0x9A / 255, 0x8B / 255, 0x78 / 255)
    DIM = (0x24 / 255, 0x1B / 255, 0x15 / 255)
    RED = (0xE8 / 255, 0x4A / 255, 0x3C / 255)
    HEAD = os.environ.get("SIPHON_HEAD", "Cormorant Garamond")
    MONO = os.environ.get("SIPHON_MONO", "DM Mono")
    SERIF = os.environ.get("SIPHON_SERIF", "Inter")


# SIPHON_THEME=ep011 (Elizabeth Holmes, "the record"): teal-black clinical background, cold cyan accent (lab light),
# blood red only for the drop and for what investors were told; backdrop: a faint 96-well sample plate on the right
# with a slow scan line, and a thin record-paper margin on the left. Archivo Narrow / Red Hat Mono / Newsreader (OFL).
elif THEME == "ep011":
    BG = (0x0A / 255, 0x13 / 255, 0x16 / 255)
    AMBER = (0x4F / 255, 0xC3 / 255, 0xC8 / 255)
    INK = (0xE9 / 255, 0xF0 / 255, 0xF1 / 255)
    GREY = (0x8A / 255, 0x9A / 255, 0xA0 / 255)
    DIM = (0x16 / 255, 0x23 / 255, 0x2A / 255)
    RED = (0xE0 / 255, 0x28 / 255, 0x3E / 255)
    HEAD = os.environ.get("SIPHON_HEAD", "Archivo Narrow")
    MONO = os.environ.get("SIPHON_MONO", "Red Hat Mono")
    SERIF = os.environ.get("SIPHON_SERIF", "Newsreader")


# SIPHON_THEME=ep012 (romance scam, "the armchair at night"): plum-black background, dusty rose accent (the
# lamp and the hearts the chat sends), red only for money lost; backdrop: faint rain on a window on the right and a
# slow phone-glow pulse low on the left. Archivo Narrow / DM Mono / Lora (OFL).
elif THEME == "ep012":
    BG = (0x14 / 255, 0x0F / 255, 0x14 / 255)
    AMBER = (0xE8 / 255, 0x9A / 255, 0x8C / 255)
    INK = (0xF1 / 255, 0xEA / 255, 0xE8 / 255)
    GREY = (0x9A / 255, 0x8E / 255, 0x96 / 255)
    DIM = (0x26 / 255, 0x1C / 255, 0x25 / 255)
    RED = (0xE2 / 255, 0x3D / 255, 0x45 / 255)
    HEAD = os.environ.get("SIPHON_HEAD", "Archivo Narrow")
    MONO = os.environ.get("SIPHON_MONO", "DM Mono")
    SERIF = os.environ.get("SIPHON_SERIF", "Lora")


# SIPHON_THEME=ep013 (Madoff, "the statements"): banker's ink-black background, old-gold accent (the letterhead),
# paper cream for numbers on statements, red only for money that never existed; backdrop: faint stacked account
# statements on the right with columns of figures drifting up, and a thin ticker rule low on the screen.
# EB Garamond / IBM Plex Mono / Lora.
elif THEME == "ep013":
    BG = (0x0E / 255, 0x11 / 255, 0x13 / 255)
    AMBER = (0xC8 / 255, 0xA1 / 255, 0x5A / 255)
    INK = (0xEF / 255, 0xE9 / 255, 0xDC / 255)
    GREY = (0x93 / 255, 0x90 / 255, 0x88 / 255)
    DIM = (0x1E / 255, 0x22 / 255, 0x25 / 255)
    RED = (0xD9 / 255, 0x44 / 255, 0x3C / 255)
    HEAD = os.environ.get("SIPHON_HEAD", "EB Garamond")
    MONO = os.environ.get("SIPHON_MONO", "IBM Plex Mono")
    SERIF = os.environ.get("SIPHON_SERIF", "Lora")


# SIPHON_THEME=ep014 (FTX, "the back door"): deep sea-black background, cold teal accent (exchange screens),
# paper white for figures, red only for the hole; backdrop: a faint order book on the right whose bars drain down
# toward a narrow door of light, plus a slow ledger rule. Inter / JetBrains Mono / Noto Serif.
elif THEME == "ep014":
    BG = (0x0B / 255, 0x11 / 255, 0x14 / 255)
    AMBER = (0x3F / 255, 0xC8 / 255, 0xC0 / 255)
    INK = (0xEC / 255, 0xF1 / 255, 0xF0 / 255)
    GREY = (0x8A / 255, 0x97 / 255, 0x98 / 255)
    DIM = (0x18 / 255, 0x22 / 255, 0x26 / 255)
    RED = (0xE5 / 255, 0x48 / 255, 0x4D / 255)
    HEAD = os.environ.get("SIPHON_HEAD", "Inter")
    MONO = os.environ.get("SIPHON_MONO", "JetBrains Mono")
    SERIF = os.environ.get("SIPHON_SERIF", "Noto Serif")


# SIPHON_THEME=ep015 (Binance hack, "where did the $6.3 billion go"): blue-black background, amber-gold accent,
# warm paper white, red only for the theft; backdrop: one point of light that keeps splitting into a faint fan of
# wallets drifting to the right (the laundering), plus a slow ledger rule. Inter / JetBrains Mono / Noto Serif.
elif THEME == "ep015":
    BG = (0x0C / 255, 0x0F / 255, 0x15 / 255)
    AMBER = (0xE8 / 255, 0xA3 / 255, 0x3D / 255)
    INK = (0xF1 / 255, 0xEE / 255, 0xE8 / 255)
    GREY = (0x8F / 255, 0x96 / 255, 0xA0 / 255)
    DIM = (0x1A / 255, 0x1E / 255, 0x26 / 255)
    RED = (0xE2 / 255, 0x46 / 255, 0x3F / 255)
    HEAD = os.environ.get("SIPHON_HEAD", "Inter")
    MONO = os.environ.get("SIPHON_MONO", "JetBrains Mono")
    SERIF = os.environ.get("SIPHON_SERIF", "Noto Serif")


# SIPHON_THEME=ep016 (Gelsenkirchen vault heist, one year later): concrete charcoal, sodium-orange car-park light,
# warm paper white, red only for the alarm and the theft; backdrop: a faint wall of safe deposit boxes whose doors
# swing open one by one, plus a slow torch beam. Inter / JetBrains Mono / Noto Serif.
elif THEME == "ep016":
    BG = (0x0E / 255, 0x10 / 255, 0x13 / 255)
    AMBER = (0xF0 / 255, 0x90 / 255, 0x2E / 255)
    INK = (0xEE / 255, 0xEC / 255, 0xE7 / 255)
    GREY = (0x8E / 255, 0x94 / 255, 0x9A / 255)
    DIM = (0x1B / 255, 0x1E / 255, 0x22 / 255)
    RED = (0xE2 / 255, 0x46 / 255, 0x3F / 255)
    HEAD = os.environ.get("SIPHON_HEAD", "Inter")
    MONO = os.environ.get("SIPHON_MONO", "JetBrains Mono")
    SERIF = os.environ.get("SIPHON_SERIF", "Noto Serif")


# SIPHON_THEME=ep017 (Bank of Maharashtra cyber heist): deep night navy, saffron accent (Indian evening light),
# warm white, red only for the unauthorised transfers; backdrop: one source on the left fanning out faint transfer
# lines to 57 bank ticks on the right, a pulse travelling along a different line every moment.
elif THEME == "ep017":
    BG = (0x0B / 255, 0x10 / 255, 0x16 / 255)
    AMBER = (0xF2 / 255, 0xA3 / 255, 0x3A / 255)
    INK = (0xEF / 255, 0xEC / 255, 0xE4 / 255)
    GREY = (0x8C / 255, 0x95 / 255, 0x9E / 255)
    DIM = (0x18 / 255, 0x1F / 255, 0x27 / 255)
    RED = (0xE5 / 255, 0x48 / 255, 0x3E / 255)
    HEAD = os.environ.get("SIPHON_HEAD", "Inter")
    MONO = os.environ.get("SIPHON_MONO", "JetBrains Mono")
    SERIF = os.environ.get("SIPHON_SERIF", "Noto Serif")


# SIPHON_THEME=ep018 (ATM jackpotting): near-black navy, cold cyan screen light as accent, warm sodium only
# as a second colour, red only for the thefts; backdrop: a faint cash-machine keypad grid and a dispenser slot
# whose light breathes, with thin "notes" sliding out now and then.
elif THEME == "ep018":
    BG = (0x0A / 255, 0x0E / 255, 0x14 / 255)
    AMBER = (0x5C / 255, 0xD6 / 255, 0xE8 / 255)
    INK = (0xEC / 255, 0xEF / 255, 0xF2 / 255)
    GREY = (0x8A / 255, 0x96 / 255, 0xA3 / 255)
    DIM = (0x16 / 255, 0x1D / 255, 0x27 / 255)
    RED = (0xE8 / 255, 0x4A / 255, 0x3C / 255)
    HEAD = os.environ.get("SIPHON_HEAD", "Inter")
    MONO = os.environ.get("SIPHON_MONO", "JetBrains Mono")
    SERIF = os.environ.get("SIPHON_SERIF", "Noto Serif")


# SIPHON_THEME=ep019 (OneCoin): violet-black, old gold as accent (the "Cryptoqueen" stage gold), red only for
# the losses; backdrop: a faint coin with a star that turns slowly, and a price line that only ever rises,
# drawn into a dashed line that leads nowhere.
elif THEME == "ep019":
    BG = (0x0E / 255, 0x0A / 255, 0x14 / 255)
    AMBER = (0xD9 / 255, 0xB4 / 255, 0x5A / 255)
    INK = (0xEE / 255, 0xEB / 255, 0xF2 / 255)
    GREY = (0x96 / 255, 0x8F / 255, 0xA6 / 255)
    DIM = (0x1C / 255, 0x16 / 255, 0x27 / 255)
    RED = (0xE5 / 255, 0x48 / 255, 0x4A / 255)
    HEAD = os.environ.get("SIPHON_HEAD", "Inter")
    MONO = os.environ.get("SIPHON_MONO", "JetBrains Mono")
    SERIF = os.environ.get("SIPHON_SERIF", "Noto Serif")


# SIPHON_THEME=ep020 (1MDB): deep teal-green black (humid tropical night), amber lamplight as accent, red only for
# the losses; backdrop: three faint doors side by side, light leaking under one at a time, dots of money
# drifting through them.
elif THEME == "ep020":
    BG = (0x08 / 255, 0x12 / 255, 0x0F / 255)
    AMBER = (0xE8 / 255, 0x91 / 255, 0x3A / 255)
    INK = (0xE9 / 255, 0xF1 / 255, 0xEE / 255)
    GREY = (0x8F / 255, 0xA3 / 255, 0x9C / 255)
    DIM = (0x13 / 255, 0x22 / 255, 0x1D / 255)
    RED = (0xE5 / 255, 0x48 / 255, 0x4A / 255)
    HEAD = os.environ.get("SIPHON_HEAD", "Inter")
    MONO = os.environ.get("SIPHON_MONO", "JetBrains Mono")
    SERIF = os.environ.get("SIPHON_SERIF", "Noto Serif")


# SIPHON_THEME=ep021 (Satoshi): blue-black night, warm gold-orange accent, red only for threats; backdrop: a faint
# grid of blocks scrolling slowly left, one column of gold blocks that never changes.
elif THEME == "ep021":
    BG = (0x07 / 255, 0x0B / 255, 0x12 / 255)
    AMBER = (0xF2 / 255, 0xA3 / 255, 0x3A / 255)
    INK = (0xEC / 255, 0xEF / 255, 0xF4 / 255)
    GREY = (0x8E / 255, 0x99 / 255, 0xA8 / 255)
    DIM = (0x12 / 255, 0x19 / 255, 0x24 / 255)
    RED = (0xE5 / 255, 0x48 / 255, 0x4A / 255)
    HEAD = os.environ.get("SIPHON_HEAD", "Inter")
    MONO = os.environ.get("SIPHON_MONO", "JetBrains Mono")
    SERIF = os.environ.get("SIPHON_SERIF", "Noto Serif")


# SIPHON_THEME=ep022 (Chen Zhi / 127,271 BTC): wine-black night, cold jade accent (the key), red only for force;
# backdrop: a faint key outline on the right whose teeth are "guessed" one by one, then reset.
elif THEME == "ep022":
    BG = (0x0F / 255, 0x0A / 255, 0x0E / 255)
    AMBER = (0x4F / 255, 0xD1 / 255, 0xB0 / 255)
    INK = (0xF0 / 255, 0xEC / 255, 0xEE / 255)
    GREY = (0x9E / 255, 0x93 / 255, 0x9A / 255)
    DIM = (0x1C / 255, 0x13 / 255, 0x19 / 255)
    RED = (0xE5 / 255, 0x48 / 255, 0x4A / 255)
    HEAD = os.environ.get("SIPHON_HEAD", "Inter")
    MONO = os.environ.get("SIPHON_MONO", "JetBrains Mono")
    SERIF = os.environ.get("SIPHON_SERIF", "Noto Serif")


# --- easing ------------------------------------------------------------------
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_in_out(x):
    x = clamp(x)
    return 3 * x * x - 2 * x * x * x


def prog(t, start, dur):
    return clamp((t - start) / dur) if dur > 0 else float(t >= start)


def fade_io(t, d, fi=0.35, fo=0.35):
    return min(prog(t, 0, fi), 1 - prog(t, d - fo, fo))


# --- drawing helpers ---------------------------------------------------------
def rgba(ctx, c, a=1.0):
    ctx.set_source_rgba(c[0], c[1], c[2], a)


def font(ctx, face=HEAD, size=60, bold=True, italic=False):
    ctx.select_font_face(face, cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)


def text(ctx, s, x, y, color=INK, a=1.0, align="left", face=HEAD, size=60, bold=True,
         italic=False, tracking=0.0):
    """Draw s with its baseline at y. align: left|center|right. Returns width."""
    if face == MONO and "\u20b9" in s:      # the mono fonts have no rupee sign: write the currency code
        s = s.replace("\u20b9 ", "INR ").replace("\u20b9", "INR ")
    font(ctx, face, size, bold, italic)
    if tracking:
        widths = [ctx.text_extents(ch).x_advance + tracking for ch in s]
        w = sum(widths) - tracking
    else:
        w = ctx.text_extents(s).x_advance
    x0 = x - w / 2 if align == "center" else x - w if align == "right" else x
    rgba(ctx, color, a)
    if tracking:
        cx = x0
        for ch, cw in zip(s, widths):
            ctx.move_to(cx, y)
            ctx.show_text(ch)
            cx += cw
    else:
        ctx.move_to(x0, y)
        ctx.show_text(s)
    return w


def text_width(ctx, s, face=HEAD, size=60, bold=True):
    font(ctx, face, size, bold)
    return ctx.text_extents(s).x_advance


def wrap(ctx, s, max_w, face=HEAD, size=60, bold=True):
    font(ctx, face, size, bold)
    lines, cur = [], ""
    for word in s.split():
        trial = (cur + " " + word).strip()
        if ctx.text_extents(trial).x_advance > max_w and cur:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    if cur:
        lines.append(cur)
    if len(lines) > 1:  # balance the lines: no one-word widows at the end
        n, lo, hi = len(lines), 50.0, float(max_w)
        for _ in range(14):
            mid = (lo + hi) / 2
            got, c = [], ""
            for word in s.split():
                trial = (c + " " + word).strip()
                if ctx.text_extents(trial).x_advance > mid and c:
                    got.append(c)
                    c = word
                else:
                    c = trial
            got.append(c)
            if len(got) <= n:
                hi = mid
            else:
                lo = mid
        bal, c = [], ""
        for word in s.split():
            trial = (c + " " + word).strip()
            if ctx.text_extents(trial).x_advance > hi and c:
                bal.append(c)
                c = word
            else:
                c = trial
        bal.append(c)
        if len(bal) == n:
            lines = bal
    return lines


def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()


def source_tag(ctx, s, a=1.0):
    """Small source reference, bottom-left (editorial policy: every claim sourced)."""
    text(ctx, s, 80, H - 60, GREY, 0.85 * a, face=MONO, size=24, bold=False)


def siphon_mark(ctx, cx, cy, scale, a=1.0, draw_drop=1.0):
    """The channel mark (S + drop), drawn from brand/mark.svg geometry (800x800 box)."""
    ctx.save()
    ctx.translate(cx - 400 * scale, cy - 400 * scale)
    ctx.scale(scale, scale)
    rgba(ctx, AMBER, a)
    ctx.set_line_width(84)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(516, 236)
    ctx.curve_to(452, 186, 286, 192, 286, 298)
    ctx.curve_to(286, 396, 522, 390, 522, 490)
    ctx.curve_to(522, 596, 356, 602, 292, 552)
    ctx.stroke()
    if draw_drop > 0:
        ctx.translate(0, (1 - draw_drop) * -60)
        rgba(ctx, AMBER, a * draw_drop)
        ctx.move_to(400, 630)
        ctx.curve_to(368, 676, 356, 700, 356, 716)
        ctx.arc_negative(400, 716, 44, math.pi, 0)
        ctx.curve_to(444, 700, 432, 676, 400, 630)
        ctx.close_path()
        ctx.fill()
    ctx.restore()


# --- finishing layers (vignette + film grain), built once per process ---------
_FINISH = {}


def _finish_layers():
    """Soft vignette + fine full-resolution dither (±1-2 levels). The dither is what keeps the
    dark gradients smooth (no banding) after compression; it is far too fine to read as grain."""
    if _FINISH:
        return _FINISH
    import numpy as np
    vig = cairo.ImageSurface(cairo.FORMAT_ARGB32, OW, OH)
    c = cairo.Context(vig)
    g = cairo.RadialGradient(OW / 2, OH / 2, OH * 0.45, OW / 2, OH / 2, OH * 1.1)
    g.add_color_stop_rgba(0, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.30)
    c.set_source(g)
    c.paint()
    _FINISH["vignette"] = vig
    dith = []
    for k in range(1):  # one static pattern: smooth gradients without costing bitrate every frame
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, OW, OH)
        stride = s.get_stride()
        rng = np.random.default_rng(k)
        white = rng.random((OH, OW)) < 0.5
        al = 5  # premultiplied: white at alpha 5 or black at alpha 5 -> about ±1 level
        arr = np.zeros((OH, stride // 4, 4), dtype=np.uint8)
        arr[:, :OW, 0] = arr[:, :OW, 1] = arr[:, :OW, 2] = np.where(white, al, 0)
        arr[:, :OW, 3] = al
        s.get_data()[:] = arr.tobytes()
        s.mark_dirty()
        dith.append(s)
    _FINISH["dither"] = dith
    return _FINISH


def finish(ctx, frame_idx):
    f = _finish_layers()
    ctx.save()
    ctx.identity_matrix()
    ctx.set_source_surface(f["vignette"], 0, 0)
    ctx.paint()
    ctx.set_source_surface(f["dither"][frame_idx % len(f["dither"])], 0, 0)
    ctx.paint()
    ctx.restore()


def backdrop(ctx, t):
    """ep002 backdrop: faint 60 px surveillance grid, brighter every 5th line, a soft scan band drifting
    down every ~9 s and four thin corner marks (like a monitor in the security office)."""
    ctx.save()
    ctx.set_line_width(1)
    for k, x in enumerate(range(0, W + 1, 60)):
        ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.06 if k % 5 == 0 else 0.025)
        ctx.move_to(x + 0.5, 0)
        ctx.line_to(x + 0.5, H)
        ctx.stroke()
    for k, y in enumerate(range(0, H + 1, 60)):
        ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.06 if k % 5 == 0 else 0.025)
        ctx.move_to(0, y + 0.5)
        ctx.line_to(W, y + 0.5)
        ctx.stroke()
    y = (t / 9.0 % 1.0) * (H + 300) - 150
    g = cairo.LinearGradient(0, y - 150, 0, y + 150)
    g.add_color_stop_rgba(0, AMBER[0], AMBER[1], AMBER[2], 0)
    g.add_color_stop_rgba(0.5, AMBER[0], AMBER[1], AMBER[2], 0.035)
    g.add_color_stop_rgba(1, AMBER[0], AMBER[1], AMBER[2], 0)
    ctx.set_source(g)
    ctx.rectangle(0, y - 150, W, 300)
    ctx.fill()
    ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.35)
    ctx.set_line_width(2)
    for cx, cy, dx, dy in ((40, 40, 1, 1), (W - 40, 40, -1, 1), (40, H - 40, 1, -1), (W - 40, H - 40, -1, -1)):
        ctx.move_to(cx, cy + dy * 36)
        ctx.line_to(cx, cy)
        ctx.line_to(cx + dx * 36, cy)
        ctx.stroke()
    ctx.restore()


_VAULT = {}


def backdrop_vault(ctx, t):
    """ep003 backdrop: brushed-steel streaks (static), the rings and ticks of a combination dial turning
    very slowly in the lower right, and a sparse field of points that flicker at random (entropy)."""
    import random as _r
    if "streaks" not in _VAULT:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        c = cairo.Context(s)
        rnd = _r.Random(3)
        for _ in range(420):
            y = rnd.uniform(0, H)
            x = rnd.uniform(-200, W)
            ln = rnd.uniform(120, 900)
            c.set_source_rgba(1, 1, 1, rnd.uniform(0.006, 0.02))
            c.set_line_width(rnd.uniform(0.6, 1.6))
            c.move_to(x, y)
            c.line_to(x + ln, y)
            c.stroke()
        _VAULT["streaks"] = s
        rp = _r.Random(11)
        _VAULT["pts"] = [(rp.uniform(0, W), rp.uniform(0, H), rp.uniform(0.3, 2.0), rp.uniform(0, 6.28)) for _ in range(90)]
    ctx.save()
    ctx.set_source_surface(_VAULT["streaks"], 0, 0)
    ctx.paint()
    cx, cy = W - 170, H + 40
    ctx.set_line_width(1.2)
    for k, r in enumerate((300, 360, 430, 520)):
        ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.05 if k != 1 else 0.08)
        ctx.arc(cx, cy, r, 0, 2 * math.pi)
        ctx.stroke()
    ang = t * 0.035
    for i in range(100):
        a0 = ang + i * 2 * math.pi / 100
        r0, r1 = (360, 380) if i % 10 else (350, 392)
        ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.10 if i % 10 == 0 else 0.05)
        ctx.move_to(cx + r0 * math.cos(a0), cy + r0 * math.sin(a0))
        ctx.line_to(cx + r1 * math.cos(a0), cy + r1 * math.sin(a0))
        ctx.stroke()
    for x, y, hz, ph in _VAULT["pts"]:
        k = math.sin(t * hz + ph)
        if k > 0.55:
            ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.25 * (k - 0.55) / 0.45)
            ctx.rectangle(x, y, 2, 2)
            ctx.fill()
    ctx.restore()


_SIGNAL = {}


def backdrop_signal(ctx, t):
    """ep004 backdrop: fine circuit traces (static), cellular signal rings expanding slowly from a point
    in the lower left (the implant calling out), and a soft X-ray scan band crossing left to right."""
    import random as _r
    if "traces" not in _SIGNAL:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        c = cairo.Context(s)
        rnd = _r.Random(4)
        c.set_line_width(1)
        for _ in range(46):
            x, y = rnd.randrange(0, W, 40), rnd.randrange(0, H, 40)
            c.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], rnd.uniform(0.025, 0.055))
            c.move_to(x + 0.5, y + 0.5)
            for _ in range(rnd.randint(2, 4)):
                if rnd.random() < 0.5:
                    x += rnd.choice((-1, 1)) * rnd.randrange(80, 360, 40)
                else:
                    y += rnd.choice((-1, 1)) * rnd.randrange(40, 200, 40)
                c.line_to(x + 0.5, y + 0.5)
            c.stroke()
            c.arc(x + 0.5, y + 0.5, 3, 0, 2 * math.pi)
            c.stroke()
        _SIGNAL["traces"] = s
    ctx.save()
    ctx.set_source_surface(_SIGNAL["traces"], 0, 0)
    ctx.paint()
    cx, cy = 150, H - 110
    ctx.set_line_width(1.4)
    for k in range(5):
        ph = (t / 7.0 + k / 5.0) % 1.0
        r = 40 + ph * 900
        ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.11 * (1 - ph) ** 1.6)
        ctx.arc(cx, cy, r, -math.pi * 0.62, math.pi * 0.12)
        ctx.stroke()
    x = (t / 11.0 % 1.0) * (W + 360) - 180
    g = cairo.LinearGradient(x - 180, 0, x + 180, 0)
    g.add_color_stop_rgba(0, AMBER[0], AMBER[1], AMBER[2], 0)
    g.add_color_stop_rgba(0.5, AMBER[0], AMBER[1], AMBER[2], 0.04)
    g.add_color_stop_rgba(1, AMBER[0], AMBER[1], AMBER[2], 0)
    ctx.set_source(g)
    ctx.rectangle(x - 180, 0, 360, H)
    ctx.fill()
    ctx.restore()


def backdrop_book(ctx, t):
    """ep005 backdrop: an order-book ladder on the right whose rows thin out over time, faint price candles
    sliding left and falling, and a small clock hand ticking in the lower left."""
    import random as _r
    ctx.save()
    rnd = _r.Random(5)
    x0, rows = W - 330, 34
    for i in range(rows):
        y = 70 + i * 28
        w0 = rnd.uniform(40, 240)
        k = 0.55 + 0.45 * math.cos(t / 9.0 + i * 0.7)
        w = w0 * (0.35 + 0.65 * k)
        col = AMBER if i < rows // 2 else (0.55, 0.62, 0.70)
        ctx.set_source_rgba(col[0], col[1], col[2], 0.045)
        ctx.rectangle(x0 + 250 - w, y, w, 18)
        ctx.fill()
    step = 46
    off = (t * 9.0) % step
    rnd = _r.Random(11)
    y = 520.0
    for i in range(int(W / step) + 2):
        x = W - i * step - off
        o = y
        y += rnd.uniform(-22, 30)
        lo, hi = min(o, y) - rnd.uniform(4, 22), max(o, y) + rnd.uniform(4, 22)
        col = RED if y > o else AMBER
        ctx.set_source_rgba(col[0], col[1], col[2], 0.05)
        ctx.set_line_width(2)
        ctx.move_to(x, lo)
        ctx.line_to(x, hi)
        ctx.stroke()
        ctx.rectangle(x - 9, min(o, y), 18, max(abs(y - o), 3))
        ctx.fill()
        if y > 900:
            y = 360.0
    cx, cy, r = 110, H - 110, 34
    ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.10)
    ctx.set_line_width(2)
    ctx.arc(cx, cy, r, 0, 2 * math.pi)
    ctx.stroke()
    ang = -math.pi / 2 + 2 * math.pi * (int(t) % 60) / 60.0
    ctx.move_to(cx, cy)
    ctx.line_to(cx + r * 0.85 * math.cos(ang), cy + r * 0.85 * math.sin(ang))
    ctx.stroke()
    ctx.restore()


def backdrop_curve(ctx, t):
    """ep006 backdrop: the elliptic curve y^2 = x^3 + 7 drawn faintly on the right, a point walking along it,
    and slow columns of hex digits drifting down on the left."""
    import random as _r
    ctx.save()
    cx, cy, sx, sy = W - 520, H / 2, 95.0, 60.0
    for sign in (1, -1):
        ctx.new_path()
        first = True
        x = -1.913
        while x < 4.2:
            y = sign * math.sqrt(max(x ** 3 + 7, 0))
            px, py = cx + x * sx, cy - y * sy
            if first:
                ctx.move_to(px, py)
                first = False
            else:
                ctx.line_to(px, py)
            x += 0.01
        ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.08)
        ctx.set_line_width(2)
        ctx.stroke()
    u = (t / 14.0) % 2.0
    xx = -1.9 + 6.0 * (u if u < 1 else 2 - u)
    yy = math.sqrt(max(xx ** 3 + 7, 0)) * (1 if int(t / 28.0) % 2 == 0 else -1)
    ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.22)
    ctx.arc(cx + xx * sx, cy - yy * sy, 5, 0, 2 * math.pi)
    ctx.fill()
    rnd = _r.Random(6)
    ctx.select_font_face("monospace", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(18)
    for col in range(9):
        x = 40 + col * 46
        speed = rnd.uniform(14, 30)
        off = (t * speed + rnd.uniform(0, 400)) % 1300
        chars = [rnd.choice("0123456789abcdef") for _ in range(30)]
        for k, ch in enumerate(chars):
            y = (off + k * 44) % 1300 - 100
            ctx.set_source_rgba(0.6, 0.7, 0.85, 0.035)
            ctx.move_to(x, y)
            ctx.show_text(ch)
    ctx.restore()


def backdrop_lines(ctx, t):
    """ep007 backdrop: dashed liquidation lines stacked on the right; a price marker falls through them every
    48 s and each line flashes red, then fades, as it is crossed."""
    ctx.save()
    x0, x1 = W - 700, W - 60
    n, top, gap = 14, 120, 62
    cyc = (t % 48.0) / 48.0
    py = top - 40 + cyc * (n * gap + 80)
    for k in range(n):
        y = top + k * gap
        crossed = py > y
        since = (py - y) / 160.0 if crossed else 0
        if crossed:
            al = 0.16 * max(0.0, 1 - since) + 0.015
            col = RED
        else:
            al = 0.05
            col = AMBER
        ctx.set_source_rgba(col[0], col[1], col[2], al)
        ctx.set_line_width(2)
        ctx.set_dash([10, 12], (t * 8) % 22)
        ctx.move_to(x0, y)
        ctx.line_to(x1, y)
        ctx.stroke()
    ctx.set_dash([])
    ctx.set_source_rgba(INK[0], INK[1], INK[2], 0.10)
    ctx.set_line_width(2)
    ctx.move_to(x0 - 20, py)
    ctx.line_to(x1 + 20, py)
    ctx.stroke()
    ctx.set_source_rgba(INK[0], INK[1], INK[2], 0.16)
    ctx.arc(x1 + 20, py, 5, 0, 2 * math.pi)
    ctx.fill()
    ctx.restore()


def backdrop_dial(ctx, t):
    """ep008 backdrop: a big faint combination dial in the lower right that turns a few clicks every 6 s."""
    ctx.save()
    cx, cy, r = W - 230, H + 60, 520
    clicks = int(t / 6.0) * 7 + min(1.0, (t % 6.0) / 0.5) * 7
    ang = math.radians(clicks * 3.6)
    ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.05)
    ctx.set_line_width(2)
    ctx.arc(cx, cy, r, 0, 2 * math.pi)
    ctx.stroke()
    ctx.arc(cx, cy, r - 60, 0, 2 * math.pi)
    ctx.stroke()
    for k in range(100):
        a = ang + k * 2 * math.pi / 100
        L = 34 if k % 10 == 0 else 16
        ctx.set_source_rgba(INK[0], INK[1], INK[2], 0.07 if k % 10 == 0 else 0.04)
        ctx.move_to(cx + (r - 8) * math.cos(a), cy + (r - 8) * math.sin(a))
        ctx.line_to(cx + (r - 8 - L) * math.cos(a), cy + (r - 8 - L) * math.sin(a))
        ctx.stroke()
    # fixed index mark at the top of the dial
    ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.14)
    ctx.move_to(cx - 10, cy - r - 26)
    ctx.line_to(cx + 10, cy - r - 26)
    ctx.line_to(cx, cy - r - 6)
    ctx.close_path()
    ctx.fill()
    ctx.restore()


def backdrop_staves(ctx, t):
    """ep009 backdrop: faint barrel staves on the right edge + ruled ledger lines drifting up."""
    ctx.save()
    x0 = W - 420
    for k in range(7):
        x = x0 + k * 62
        ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.035 + 0.012 * (k % 2))
        ctx.rectangle(x, -10, 56, H + 20)
        ctx.fill()
    for y in (170, H - 190):
        ctx.set_source_rgba(INK[0], INK[1], INK[2], 0.05)
        ctx.rectangle(x0 - 10, y, 7 * 62 + 20, 14)
        ctx.fill()
    off = (t * 6.0) % 54
    ctx.set_line_width(1.2)
    for k in range(-1, H // 54 + 2):
        y = k * 54 - off
        ctx.set_source_rgba(INK[0], INK[1], INK[2], 0.035)
        ctx.move_to(60, y)
        ctx.line_to(x0 - 40, y)
        ctx.stroke()
    ctx.set_source_rgba(RED[0], RED[1], RED[2], 0.05)
    ctx.move_to(150, 0)
    ctx.line_to(150, H)
    ctx.stroke()
    ctx.restore()



def backdrop_plate(ctx, t):
    """ep011 backdrop: a faint 96-well plate on the right (12 x 8), a slow scan line, one well that stays red."""
    ctx.save()
    x0, y0, step, r = W - 560, 170, 46, 15
    scan = (t * 22.0) % (12 * step + 200) - 100
    for i in range(12):
        for j in range(8):
            x, y = x0 + i * step, y0 + j * step
            near = max(0.0, 1.0 - abs(x - (x0 + scan)) / 70.0)
            ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.045 + 0.06 * near)
            ctx.set_line_width(1.5)
            ctx.arc(x, y, r, 0, 2 * math.pi)
            ctx.stroke()
    ctx.set_source_rgba(RED[0], RED[1], RED[2], 0.10)
    ctx.arc(x0 + 7 * step, y0 + 3 * step, r - 3, 0, 2 * math.pi)
    ctx.fill()
    ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.05)
    ctx.rectangle(x0 + scan - 1, y0 - 40, 2, 8 * step + 30)
    ctx.fill()
    off = (t * 5.0) % 48
    ctx.set_line_width(1.0)
    for k in range(-1, H // 48 + 2):
        y = k * 48 - off
        ctx.set_source_rgba(INK[0], INK[1], INK[2], 0.025)
        ctx.move_to(60, y)
        ctx.line_to(x0 - 80, y)
        ctx.stroke()
    ctx.restore()


def backdrop_rain(ctx, t):
    """ep012 backdrop: faint rain streaks running down a tall window frame on the right, a slow cold glow low left."""
    import random as _r
    ctx.save()
    x0, x1 = W - 520, W - 120
    ctx.set_source_rgba(INK[0], INK[1], INK[2], 0.035)
    ctx.set_line_width(3)
    ctx.rectangle(x0, 120, x1 - x0, H - 240)
    ctx.move_to((x0 + x1) / 2, 120)
    ctx.line_to((x0 + x1) / 2, H - 120)
    ctx.stroke()
    rnd = _r.Random(12)
    ctx.set_line_width(1.4)
    for k in range(46):
        x = rnd.uniform(x0 + 8, x1 - 8)
        sp = rnd.uniform(60, 150)
        ln = rnd.uniform(30, 90)
        y = 120 + ((rnd.uniform(0, 1) * (H - 240) + t * sp) % (H - 240))
        ctx.set_source_rgba(INK[0], INK[1], INK[2], 0.05)
        ctx.move_to(x, y)
        ctx.line_to(x, min(H - 120, y + ln))
        ctx.stroke()
    pulse = 0.5 + 0.5 * math.sin(t * 0.9)
    g = cairo.RadialGradient(260, H - 160, 10, 260, H - 160, 520)
    g.add_color_stop_rgba(0, 0.35, 0.55, 0.95, 0.06 + 0.03 * pulse)
    g.add_color_stop_rgba(1, 0.35, 0.55, 0.95, 0)
    ctx.set_source(g)
    ctx.paint()
    ctx.restore()


def backdrop_statements(ctx, t):
    """ep013 backdrop: three faint statement sheets on the right with rows of figures drifting up; a ticker rule."""
    import random as _r
    ctx.save()
    for k, (x0, rot) in enumerate(((W - 600, -0.035), (W - 560, 0.02), (W - 520, -0.01))):
        ctx.save()
        ctx.translate(x0 + 200, H / 2)
        ctx.rotate(rot)
        ctx.set_source_rgba(INK[0], INK[1], INK[2], 0.018 + 0.008 * k)
        ctx.rectangle(-210, -380, 420, 760)
        ctx.fill()
        ctx.restore()
    rnd = _r.Random(13)
    off = (t * 7.0) % 38
    ctx.select_font_face(MONO, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(15)
    rows = [(rnd.randint(10, 99), rnd.randint(100, 999), rnd.randint(100, 999)) for _ in range(40)]
    for j in range(H // 38 + 2):
        y = 110 + j * 38 - off
        if y < 110 or y > H - 110:
            continue
        a, b, c = rows[(j + int(t * 7.0 // 38)) % len(rows)]
        ctx.set_source_rgba(INK[0], INK[1], INK[2], 0.045)
        ctx.move_to(W - 500, y)
        ctx.show_text(f"{a:02d}/12   {b},{c:03d}.00")
        ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.05)
        ctx.rectangle(W - 500, y + 9, 330, 1)
        ctx.fill()
    ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.06)
    ctx.rectangle(0, H - 64, W, 1.5)
    ctx.fill()
    ctx.restore()


def backdrop_orderbook(ctx, t):
    """ep014 backdrop: a faint order book on the right; its bars slowly drain toward a thin vertical door of light."""
    import random as _r
    ctx.save()
    rnd = _r.Random(14)
    widths = [rnd.uniform(0.25, 1.0) for _ in range(60)]
    off = (t * 6.0) % 30
    for j in range(H // 30 + 2):
        y = 120 + j * 30 - off
        if y < 120 or y > H - 120:
            continue
        w0 = widths[(j + int(t * 6.0 // 30)) % len(widths)]
        drain = 0.55 + 0.45 * math.cos(t * 0.21 + j * 0.37)
        ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.045)
        ctx.rectangle(W - 140 - 360 * w0 * drain, y, 360 * w0 * drain, 12)
        ctx.fill()
    ctx.set_source_rgba(INK[0], INK[1], INK[2], 0.05 + 0.02 * math.sin(t * 0.8))
    ctx.rectangle(W - 110, 140, 3, H - 280)
    ctx.fill()
    ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.06)
    ctx.rectangle(0, H - 64, W, 1.5)
    ctx.fill()
    ctx.restore()


def backdrop_fanout(ctx, t):
    """ep015 backdrop: a faint point on the left keeps splitting into a fan of wallets drifting right."""
    import random as _r
    ctx.save()
    rnd = _r.Random(15)
    pts = [(rnd.uniform(0, 1), rnd.uniform(-1, 1), rnd.uniform(0.3, 1.0)) for _ in range(140)]
    ox, oy = 120, H * 0.5
    for k, (u0, v, s0) in enumerate(pts):
        u = (u0 + t * 0.012 * s0) % 1.0
        x = ox + u * (W - 260)
        y = oy + v * (40 + u * 430)
        al = 0.07 * (1 - u) + 0.015
        ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], al)
        ctx.arc(x, y, 1.6 + 1.6 * (1 - u), 0, 2 * math.pi)
        ctx.fill()
        if k % 7 == 0:
            ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], al * 0.35)
            ctx.set_line_width(1)
            ctx.move_to(ox, oy)
            ctx.line_to(x, y)
            ctx.stroke()
    ctx.set_source_rgba(INK[0], INK[1], INK[2], 0.05 + 0.02 * math.sin(t * 0.9))
    ctx.arc(ox, oy, 4, 0, 2 * math.pi)
    ctx.fill()
    ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.06)
    ctx.rectangle(0, H - 64, W, 1.5)
    ctx.fill()
    ctx.restore()


def backdrop_boxes(ctx, t):
    """ep016 backdrop: a faint wall of safe deposit boxes; a door swings open every few seconds; a slow torch beam."""
    ctx.save()
    cols, rows = 14, 8
    bw, bh, gap = 74, 46, 10
    x0, y0 = W - cols * (bw + gap) - 60, (H - rows * (bh + gap)) / 2
    n = cols * rows
    opened = int(t / 2.6) % (n + 1)
    order = [(k * 37) % n for k in range(n)]
    open_set = set(order[:opened])
    beam = (W * 0.55) + math.sin(t * 0.25) * W * 0.3
    for k in range(n):
        cx, cy = k % cols, k // cols
        x = x0 + cx * (bw + gap)
        y = y0 + cy * (bh + gap)
        lit = max(0.0, 1 - abs(x + bw / 2 - beam) / 320)
        al = 0.035 + 0.05 * lit
        ctx.set_source_rgba(INK[0], INK[1], INK[2], al)
        ctx.set_line_width(1.2)
        ctx.rectangle(x, y, bw, bh)
        ctx.stroke()
        if k in open_set:
            ctx.set_source_rgba(0, 0, 0, 0.25)
            ctx.rectangle(x + 1, y + 1, bw - 2, bh - 2)
            ctx.fill()
            ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], al * 1.4)
            ctx.move_to(x, y)
            ctx.line_to(x - 18, y + 8)
            ctx.line_to(x - 18, y + bh - 8)
            ctx.line_to(x, y + bh)
            ctx.stroke()
        else:
            ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], al * 1.2)
            ctx.arc(x + bw - 14, y + bh / 2, 3, 0, 2 * math.pi)
            ctx.fill()
    g = cairo.RadialGradient(beam, H * 0.5, 20, beam, H * 0.5, 420)
    g.add_color_stop_rgba(0, AMBER[0], AMBER[1], AMBER[2], 0.035)
    g.add_color_stop_rgba(1, AMBER[0], AMBER[1], AMBER[2], 0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()
    ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.06)
    ctx.rectangle(0, H - 64, W, 1.5)
    ctx.fill()
    ctx.restore()



def backdrop_coin(ctx, t):
    """ep019 backdrop: a faint coin with a five-point star turning slowly (right), and a price line that only
    rises, then turns into a dashed line that leads nowhere (bottom left)."""
    ctx.save()
    cx, cy, r = W - 300, 420, 190
    sx = abs(math.cos(t * 0.25)) * 0.85 + 0.15
    ctx.translate(cx, cy)
    ctx.scale(sx, 1)
    ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.045)
    ctx.set_line_width(3 / max(sx, 0.2))
    ctx.arc(0, 0, r, 0, 2 * math.pi)
    ctx.stroke()
    ctx.arc(0, 0, r - 22, 0, 2 * math.pi)
    ctx.stroke()
    for k in range(10):
        ang = -math.pi / 2 + k * math.pi / 5
        rr = 110 if k % 2 == 0 else 45
        (ctx.move_to if k == 0 else ctx.line_to)(rr * math.cos(ang), rr * math.sin(ang))
    ctx.close_path()
    ctx.stroke()
    ctx.restore()
    ctx.save()
    x0, y0, w, h = 140, H - 170, 760, 260
    n = 40
    ph = (t * 0.06) % 1.0
    ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.06)
    ctx.set_line_width(2)
    for i in range(n + 1):
        u = i / n
        x = x0 + w * 0.7 * u
        y = y0 - h * (u ** 1.6) - 6 * math.sin(i * 1.7 + t)
        (ctx.move_to if i == 0 else ctx.line_to)(x, y)
    ctx.stroke()
    ctx.set_dash([10, 12], (t * 12) % 22)
    ctx.move_to(x0 + w * 0.7, y0 - h)
    ctx.line_to(x0 + w * (0.7 + 0.3 * (0.4 + 0.6 * ph)), y0 - h - 40)
    ctx.stroke()
    ctx.restore()


def backdrop_doors(ctx, t):
    """ep020 backdrop: three faint doors on the right; light leaks under one at a time; amber dots drift
    left to right through the doors and fade out."""
    ctx.save()
    x0, y0, dw, dh, g = W - 640, 250, 150, 330, 40
    lit = int(t / 6.0) % 3
    for k in range(3):
        x = x0 + k * (dw + g)
        ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.05)
        ctx.set_line_width(2.5)
        ctx.rectangle(x, y0, dw, dh)
        ctx.stroke()
        ctx.arc(x + dw - 24, y0 + dh * 0.55, 5, 0, 2 * math.pi)
        ctx.stroke()
        a = 0.10 * (0.6 + 0.4 * math.sin(t * 1.3)) if k == lit else 0.025
        ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], a)
        ctx.rectangle(x + 6, y0 + dh + 4, dw - 12, 3)
        ctx.fill()
    for i in range(14):
        u = ((t * 0.035) + i / 14.0) % 1.0
        k = i % 3
        x = x0 - 260 + u * (3 * (dw + g) + 260)
        y = y0 + dh * (0.35 + 0.08 * k) + 10 * math.sin(i * 2.1 + t * 0.7)
        al = 0.07 * math.sin(math.pi * u)
        ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], al)
        ctx.arc(x, y, 3.2, 0, 2 * math.pi)
        ctx.fill()
    ctx.restore()


def backdrop_blocks(ctx, t):
    """ep021 backdrop: a faint grid of blocks drifting left on the right side; new blocks light up briefly
    at the right edge; one column of gold blocks stays put and never changes."""
    ctx.save()
    k, g, rows = 58, 14, 7
    x0, y0 = W - 760, 230
    shift = (t * 9.0) % (k + g)
    for c in range(11):
        x = x0 + c * (k + g) - shift
        if x < x0 - k:
            continue
        for r in range(rows):
            y = y0 + r * (k + g)
            seed = (int((t * 9.0) // (k + g)) + c) * 7 + r * 3
            a = 0.028 + 0.02 * ((seed % 5) / 4.0)
            if c == 10:
                a += 0.05 * max(0.0, math.sin((t * 9.0 % (k + g)) / (k + g) * math.pi))
            ctx.set_source_rgba(INK[0], INK[1], INK[2], a)
            ctx.set_line_width(1.2)
            ctx.rectangle(x, y, k, k)
            ctx.stroke()
    gx = x0 + 2 * (k + g) + 20
    br = 0.5 + 0.5 * math.sin(t * 0.6)
    for r in range(rows):
        y = y0 + r * (k + g)
        ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.05 + 0.025 * br)
        ctx.rectangle(gx, y, k, k)
        ctx.fill()
        ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.10)
        ctx.set_line_width(1.4)
        ctx.rectangle(gx, y, k, k)
        ctx.stroke()
    ctx.restore()

def backdrop_key(ctx, t):
    """ep022 backdrop: a faint key outline on the right; its teeth are tried one by one (guessed), the right
    one lights up in jade, then the cycle resets — the weak key being guessed."""
    ctx.save()
    cx, cy = W - 430, 560
    a0 = 0.045
    ctx.set_line_width(1.6)
    ctx.set_source_rgba(INK[0], INK[1], INK[2], a0)
    ctx.arc(cx, cy, 120, 0, 2 * math.pi)
    ctx.stroke()
    ctx.arc(cx, cy, 52, 0, 2 * math.pi)
    ctx.stroke()
    ctx.rectangle(cx + 120, cy - 22, 520, 44)
    ctx.stroke()
    cyc = 14.0
    ph = (t % cyc) / cyc
    for i in range(7):
        x = cx + 220 + i * 62
        on = ph * 9 > i + 1
        h = 30 + 26 * ((i * 37) % 3)
        if on:
            ctx.set_source_rgba(AMBER[0], AMBER[1], AMBER[2], 0.10)
        else:
            flick = 0.5 + 0.5 * math.sin(t * 7 + i * 1.3)
            ctx.set_source_rgba(INK[0], INK[1], INK[2], 0.02 + 0.03 * flick * (ph * 9 > i))
        ctx.rectangle(x, cy + 22, 40, h)
        ctx.fill()
    ctx.restore()

def backdrop_keypad(ctx, t):
    """ep018 backdrop: a faint 3x4 keypad on the right, a dispenser slot whose light breathes, notes sliding out."""
    ctx.save()
    x0, y0, k, g = W - 420, 300, 92, 18
    for r in range(4):
        for c in range(3):
            x, y = x0 + c * (k + g), y0 + r * (k + g)
            ctx.set_source_rgba(INK[0], INK[1], INK[2], 0.030)
            ctx.set_line_width(1.2)
            ctx.rectangle(x, y, k, k * 0.7)
            ctx.stroke()
    sx, sy, sw = 160, H - 230, 520
    br = 0.5 + 0.5 * math.sin(t * 0.9)
    g2 = cairo.LinearGradient(0, sy - 60, 0, sy + 60)
    g2.add_color_stop_rgba(0, AMBER[0], AMBER[1], AMBER[2], 0)
    g2.add_color_stop_rgba(0.5, AMBER[0], AMBER[1], AMBER[2], 0.035 + 0.035 * br)
    g2.add_color_stop_rgba(1, AMBER[0], AMBER[1], AMBER[2], 0)
    ctx.set_source(g2)
    ctx.rectangle(sx - 40, sy - 60, sw + 80, 120)
    ctx.fill()
    ctx.set_source_rgba(INK[0], INK[1], INK[2], 0.07)
    ctx.rectangle(sx, sy - 3, sw, 6)
    ctx.fill()
    ph = (t * 0.25) % 1.0
    if ph < 0.4:
        u = ph / 0.4
        for j in range(3):
            off = (u * 120 - j * 14)
            if off > 0:
                ctx.set_source_rgba(INK[0], INK[1], INK[2], 0.05 * (1 - u))
                ctx.rectangle(sx + 40 + j * 6, sy + 4, sw - 80, min(off, 110))
                ctx.fill()
    ctx.restore()


def backdrop_transfers(ctx, t):
    """ep017 backdrop: one source fanning out faint transfer lines to 57 bank ticks; pulses run along the lines."""
    ctx.save()
    sx, sy = 120, H / 2
    n = 57
    top, bot = 70, H - 70
    xr = W - 90
    for k in range(n):
        y = top + (bot - top) * k / (n - 1)
        ctx.set_source_rgba(INK[0], INK[1], INK[2], 0.028)
        ctx.set_line_width(1.0)
        ctx.move_to(sx, sy)
        ctx.curve_to(W * 0.45, sy, W * 0.55, y, xr, y)
        ctx.stroke()
        ctx.set_source_rgba(INK[0], INK[1], INK[2], 0.07)
        ctx.rectangle(xr + 6, y - 1, 16, 2)
        ctx.fill()
    for j in range(5):
        ph = (t * 0.32 + j * 0.2) % 1.0
        k = int((t * 0.32 + j * 0.2) // 1.0 * 23 + j * 11) % n
        y = top + (bot - top) * k / (n - 1)
        u = ph
        a = (1 - u) ** 3; b = 3 * (1 - u) ** 2 * u; c = 3 * (1 - u) * u * u; d = u ** 3
        px = a * sx + b * W * 0.45 + c * W * 0.55 + d * xr
        py = a * sy + b * sy + c * y + d * y
        g = cairo.RadialGradient(px, py, 0, px, py, 26)
        g.add_color_stop_rgba(0, AMBER[0], AMBER[1], AMBER[2], 0.10 * math.sin(math.pi * u))
        g.add_color_stop_rgba(1, AMBER[0], AMBER[1], AMBER[2], 0)
        ctx.set_source(g)
        ctx.arc(px, py, 26, 0, 2 * math.pi)
        ctx.fill()
    g = cairo.RadialGradient(sx, sy, 0, sx, sy, 160)
    g.add_color_stop_rgba(0, AMBER[0], AMBER[1], AMBER[2], 0.05)
    g.add_color_stop_rgba(1, AMBER[0], AMBER[1], AMBER[2], 0)
    ctx.set_source(g)
    ctx.arc(sx, sy, 160, 0, 2 * math.pi)
    ctx.fill()
    ctx.restore()


# --- rendering ---------------------------------------------------------------
_TIMELINE = None


def _render_frame(i):
    t = i / FPS
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, OW, OH)
    ctx = cairo.Context(surf)
    ctx.set_antialias(cairo.ANTIALIAS_BEST)
    ctx.scale(SCALE, SCALE)
    rgba(ctx, BG)
    ctx.paint()
    if THEME == "ep002":
        backdrop(ctx, t)
    elif THEME == "ep003":
        backdrop_vault(ctx, t)
    elif THEME == "ep004":
        backdrop_signal(ctx, t)
    elif THEME == "ep005":
        backdrop_book(ctx, t)
    elif THEME == "ep006":
        backdrop_curve(ctx, t)
    elif THEME == "ep007":
        backdrop_lines(ctx, t)
    elif THEME == "ep008":
        backdrop_dial(ctx, t)
    elif THEME == "ep009":
        backdrop_staves(ctx, t)
    elif THEME == "ep011":
        backdrop_plate(ctx, t)
    elif THEME == "ep012":
        backdrop_rain(ctx, t)
    elif THEME == "ep013":
        backdrop_statements(ctx, t)
    elif THEME == "ep014":
        backdrop_orderbook(ctx, t)
    elif THEME == "ep015":
        backdrop_fanout(ctx, t)
    elif THEME == "ep016":
        backdrop_boxes(ctx, t)
    elif THEME == "ep017":
        backdrop_transfers(ctx, t)
    elif THEME == "ep018":
        backdrop_keypad(ctx, t)
    elif THEME == "ep019":
        backdrop_coin(ctx, t)
    elif THEME == "ep020":
        backdrop_doors(ctx, t)
    elif THEME == "ep021":
        backdrop_blocks(ctx, t)
    elif THEME == "ep022":
        backdrop_key(ctx, t)
    for start, end, fn, params in _TIMELINE:
        if start <= t < end:
            ctx.save()
            fn(ctx, t - start, end - start, **params)
            ctx.restore()
    finish(ctx, i)
    surf.flush()
    return bytes(surf.get_data())


def _init(timeline):
    global _TIMELINE
    _TIMELINE = timeline
    _finish_layers()


def _render_segment(job):
    """One worker renders a contiguous frame range straight into its own MP4 (low memory)."""
    a, b, path = job
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
           # 10-bit H.264 (High 10): no banding in dark gradients; YouTube accepts it.
           # BT.709 tags so Macs/Retina show the intended colours and gamma.
           "-vf", "scale=out_color_matrix=bt709:out_range=tv",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p10le",
           "-profile:v", "high10", "-colorspace", "bt709", "-color_primaries", "bt709",
           "-color_trc", "bt709", "-color_range", "tv", "-threads", "2", path]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(a, b):
        ff.stdin.write(_render_frame(i))
    ff.stdin.close()
    ff.wait()
    return path


def render(timeline, total, out_path, audio=None, workers=None, frames=None, seg_seconds=10):
    """timeline: list of (start, end, draw_fn, params). Writes an H.264 MP4 (with audio if given).
    Frames are rendered in ~10 s segments in parallel, then concatenated without re-encoding."""
    n = int(round(total * FPS))
    a0, b0 = (frames.start, frames.stop) if frames is not None else (0, n)
    import tempfile
    tmp = tempfile.mkdtemp(prefix="siphon_parts_")  # outside the project folder
    step = seg_seconds * FPS
    jobs = [(a, min(a + step, b0), os.path.join(tmp, f"seg_{k:04d}.mp4"))
            for k, a in enumerate(range(a0, b0, step))]
    default_workers = 2 if SCALE >= 2 else max(1, (os.cpu_count() or 2) - 1)  # 4K frames need RAM
    with Pool(workers or default_workers, initializer=_init,
              initargs=(timeline,)) as pool:
        parts = pool.map(_render_segment, jobs, chunksize=1)
    lst = os.path.join(tmp, "list.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{os.path.abspath(p)}'\n" for p in parts)
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst]
    if audio:
        cmd += ["-ss", str(a0 / FPS), "-i", audio, "-map", "0:v", "-map", "1:a", "-c:a", "aac",
                "-b:a", "192k", "-shortest"]
    cmd += ["-c:v", "copy", "-movflags", "+faststart", out_path]
    subprocess.run(cmd, check=True)
    for p in parts:
        os.remove(p)
    os.remove(lst)
    os.rmdir(tmp)
    return out_path


def still(timeline, t, png_path):
    _init(timeline)
    data = _render_frame(int(t * FPS))
    surf = cairo.ImageSurface.create_for_data(bytearray(data), cairo.FORMAT_ARGB32, OW, OH)
    surf.write_to_png(png_path)
    return png_path
