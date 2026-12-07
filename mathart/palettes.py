"""
Named palettes. Each one has:
  colors  the trail, from its darkest (start) to its brightest (end)
  bg      the background gradient, (bottom, top)
  ink     the label color
"""
PALETTES = {
    # the original Aizawa colors
    "glacier":  {"colors": ["#0A1A2F", "#1D4E89", "#4DA4EA", "#8FD3F4", "#DFF6FF"],
                 "bg": ("#0A0A0C", "#1A1A1C"), "ink": "#FFFFFF"},
    # Japanese indigo (aizome)
    "indigo":   {"colors": ["#0B1230", "#1B2A6B", "#264E9E", "#5B8DEF", "#CFE0FF"],
                 "bg": ("#05070F", "#10152A"), "ink": "#E6ECFF"},
    "ember":    {"colors": ["#1A0A05", "#6B1E0E", "#C2410C", "#F59E0B", "#FFF1C1"],
                 "bg": ("#0A0706", "#1A1310"), "ink": "#FFF4E6"},
    # charcoal and gold, after kintsugi
    "kintsugi": {"colors": ["#14110B", "#4A3A16", "#A67C2E", "#E3B75C", "#FFF4D6"],
                 "bg": ("#0B0A08", "#1A1814"), "ink": "#FFF4D6"},
    "aurora":   {"colors": ["#04131A", "#0F5257", "#2BB3A3", "#9BE564", "#F4FFE0"],
                 "bg": ("#030A0D", "#0E1A1E"), "ink": "#EFFFF8"},
    # the original Clifford colors
    "neon":     {"colors": ["#12071D", "#3D1B5F", "#8A2BE2", "#FF5C8A", "#FFC857", "#F2F7FF"],
                 "bg": ("#0B1020", "#121828"), "ink": "#F5F7FA"},
    # the one light palette: ink on paper
    "paper":    {"colors": ["#E9E4D8", "#9AA7B8", "#3B6EA8", "#1D3B6B", "#111827"],
                 "bg": ("#EDE8DC", "#F7F4EC"), "ink": "#1D1D1F", "light": True},
}
