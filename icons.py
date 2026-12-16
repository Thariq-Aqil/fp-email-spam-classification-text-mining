"""Ikon (Lucide) dan ilustrasi SVG yang sama dengan desain Figma."""

from urllib.parse import quote

ICONS = {
    "book-open": '<path d="M12 5v16"/><path d="M20.001 19A2 2 0 0 0 22 17V5a2 2 0 0 0-1.999-2L16 3.002A5 5 0 0 0 12 5a5 5 0 0 0-4-2H4a2 2 0 0 0-2 2v12a2 2 0 0 0 1.999 2H8a5 5 0 0 1 4 2 5 5 0 0 1 4-2z"/>',
    "chart-column": '<path d="M3 3v16a2 2 0 0 0 2 2h16"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/>',
    "chevron-down": '<path d="m6 9 6 6 6-6"/>',
    "circle-alert": '<circle cx="12" cy="12" r="10"/><line x1="12" x2="12" y1="8" y2="12"/><line x1="12" x2="12.01" y1="16" y2="16"/>',
    "cloud-upload": '<path d="M12 13v8"/><path d="M5 16.75A7 7 0 1 1 15.71 9h1.79a4.5 4.5 0 0 1 1.5 8.742"/><path d="m9 16 3-3 3 3"/>',
    "download": '<path d="M12 15V3"/><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m7 10 5 5 5-5"/>',
    "file-spreadsheet": '<path d="M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"/><path d="M14 2v5a1 1 0 0 0 1 1h5"/><path d="M8 13h2"/><path d="M14 13h2"/><path d="M8 17h2"/><path d="M14 17h2"/>',
    "file-up": '<path d="M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"/><path d="M14 2v5a1 1 0 0 0 1 1h5"/><path d="M12 12v6"/><path d="m15 15-3-3-3 3"/>',
    "files": '<path d="M15 2h-4a2 2 0 0 0-2 2v11a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2V8"/><path d="M16.706 2.706A2.4 2.4 0 0 0 15 2v5a1 1 0 0 0 1 1h5a2.4 2.4 0 0 0-.706-1.706z"/><path d="M5 7a2 2 0 0 0-2 2v11a2 2 0 0 0 2 2h8a2 2 0 0 0 1.732-1"/>',
    "graduation-cap": '<path d="M21.42 10.922a1 1 0 0 0-.019-1.838L12.83 5.18a2 2 0 0 0-1.66 0L2.6 9.08a1 1 0 0 0 0 1.832l8.57 3.908a2 2 0 0 0 1.66 0z"/><path d="M22 10v6"/><path d="M6 12.5V16a6 3 0 0 0 12 0v-3.5"/>',
    "grid-2x2": '<path d="M12 3v18"/><path d="M3 12h18"/><rect x="3" y="3" width="18" height="18" rx="2"/>',
    "info": '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/>',
    "mail": '<path d="m22 7-8.991 5.727a2 2 0 0 1-2.009 0L2 7"/><rect x="2" y="4" width="20" height="16" rx="2"/>',
    "scan-line": '<path d="M3 7V5a2 2 0 0 1 2-2h2"/><path d="M17 3h2a2 2 0 0 1 2 2v2"/><path d="M21 17v2a2 2 0 0 1-2 2h-2"/><path d="M7 21H5a2 2 0 0 1-2-2v-2"/><path d="M7 12h10"/>',
    "scan-search": '<path d="M3 7V5a2 2 0 0 1 2-2h2"/><path d="M17 3h2a2 2 0 0 1 2 2v2"/><path d="M21 17v2a2 2 0 0 1-2 2h-2"/><path d="M7 21H5a2 2 0 0 1-2-2v-2"/><circle cx="12" cy="12" r="3"/><path d="m16 16-1.9-1.9"/>',
    "shield-check": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
    "shield-alert": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="M12 8v4"/><path d="M12 16h.01"/>',
    "table-2": '<path d="M3 9h18"/><path d="M9 3v18"/><rect x="3" y="3" width="18" height="18" rx="2"/>',
    "trophy": '<path d="M8 21h8"/><path d="M12 17v4"/><path d="M7 4h10v5a5 5 0 0 1-10 0z"/><path d="M17 6h4v2a4 4 0 0 1-4 4"/><path d="M7 6H3v2a4 4 0 0 0 4 4"/>',
    "trash": '<path d="M10 11v6"/><path d="M14 11v6"/><path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6"/><path d="M3 6h18"/><path d="M8 6V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/>',
}


def icon_svg(name, color="#304b8e", fill="none"):
    """Kode SVG sebuah ikon."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" '
        f'viewBox="0 0 24 24" fill="{fill}" stroke="{color}" stroke-width="1.85" '
        f'stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>'
    )


def svg_data_uri(svg):
    return f"data:image/svg+xml,{quote(svg)}"


def img(svg, size, css_class=""):
    """st.html membuang tag <svg>, jadi SVG ditampilkan sebagai gambar."""
    return f'<img class="{css_class}" src="{svg_data_uri(svg)}" width="{size}" alt="">'


def icon(name, size=24, css_class="", color="#304b8e", fill="none"):
    return img(icon_svg(name, color, fill), size, css_class)


def icon_url(name, color="black"):
    """Ikon sebagai url() untuk CSS (tombol Streamlit tidak bisa diisi SVG langsung)."""
    return f'url("{svg_data_uri(icon_svg(name, color))}")'


PAPER_PLANE = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="260" height="185" viewBox="0 0 260 185" fill="none">'
    '<path d="M-5 162 C54 172 126 118 96 94 C67 71 48 134 110 124 Q158 116 192 54" stroke="#83d7ea" '
    'stroke-width="1.85" stroke-dasharray="5 7" stroke-linecap="round" opacity=".65"/>'
    '<path d="M159 36L227 10L201 69L188 46Z" fill="#83d7ea"/>'
    '<path d="M188 46L227 10L181 43L179 61Z" fill="#4688bd"/>'
    '<path d="M179 61L188 46L193 55Z" fill="#bceaf4"/></svg>'
)

READY_ILLUSTRATION = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 108" width="160" height="108">'
    '<defs><linearGradient id="back" x2=".25" y2="1"><stop stop-color="#4688bd"/><stop offset="1" stop-color="#304b8e"/></linearGradient>'
    '<linearGradient id="front" x2=".2" y2="1"><stop stop-color="#83d7ea"/><stop offset="1" stop-color="#4688bd"/></linearGradient></defs>'
    '<ellipse cx="76" cy="95" rx="62" ry="6" fill="#c3e6ee"/><circle cx="74" cy="52" r="51" fill="#fff"/>'
    '<g fill="#4688bd"><path d="M17 24q0 7 7 7-7 0-7 7 0-7-7-7 7 0 7-7M126 10q0 8 8 8-8 0-8 8 0-8-8-8 8 0 8-8"/>'
    '<circle cx="13" cy="72" r="2.4"/><circle cx="143" cy="49" r="3"/></g>'
    '<path fill="url(#back)" d="M28 44L66 14Q72 9 78 14L116 44V90H28Z"/>'
    '<rect x="40" y="25" width="64" height="54" rx="5" fill="white" stroke="#83d7ea"/>'
    '<path stroke="#aedce6" stroke-linecap="round" stroke-width="4" d="M52 37h23M52 46h40M52 55h32"/>'
    '<path fill="#4688bd" d="M28 44L72 72L116 44V88Q116 95 109 95H35Q28 95 28 88Z"/>'
    '<path fill="url(#front)" d="M29 92L66 65Q72 61 78 65L115 92Q114 95 108 95H36Q31 95 29 92"/>'
    '<path stroke="#203965" stroke-linecap="round" stroke-width="10" d="M117 80l17 17"/>'
    '<circle cx="106" cy="69" r="21" fill="#f1fcff" fill-opacity=".92" stroke="#304b8e" stroke-width="6"/>'
    '<path d="M95 68q1-9 10-10" stroke="#83d7ea" stroke-linecap="round" fill="none" stroke-width="4"/></svg>'
)
