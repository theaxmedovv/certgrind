"""O'quvchi ikonkasi foni: o'quvchi ID si asosida palitradagi ranglardan biri.
Rang o'zgarmaydi va tanlanmaydi."""

PALETTE = [
    "#6C3BFF", "#22C55E", "#FF4D6D", "#2D6CF6", "#EA580C",
    "#8B5CF6", "#1FA85A", "#E5334B", "#0EA5E9", "#D97706",
]


def color_for(key):
    """key — o'quvchi (yoki, o'quvchi hisobisiz eski yozuvlar uchun, ishtirokchi) ID si."""
    return PALETTE[int(key or 0) % len(PALETTE)]
