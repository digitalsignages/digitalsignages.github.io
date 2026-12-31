#!/usr/bin/env python3
"""
Static site generator for eellnet 2026 Commercial Digital Signage Catalog.
Generates SEO- and GEO-optimized standalone product pages from data/products.json.
"""
import html
import json
import os
import re
import urllib.parse
from datetime import date
from pathlib import Path
from guides_data import GUIDES

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "products.json"

# ---------- Site & Contact Configuration (edit here to update globally) ----------
SITE_URL = "https://digitalsignages.github.io"
BRAND = "eellnet"
LEGAL_NAME = "Shenzhen GZY Technology Co., Ltd"
CONTACT_EMAIL = "info@eellnet.com"
PHONE_DISPLAY = "+86 17757838687"
WHATSAPP_NUMBER = "8617757838687"  # digits only, country code included
COMPANY_WEBSITE = "https://www.eellnet.com/contactus"
COMPANY_HOME = "https://www.eellnet.com/"
ADDRESS = (
    "Room 704, Building 14, Jingfa Manufacturing Area, Gushu Community, "
    "Xixiang Street, Bao'an District, Shenzhen, Guangdong 518000, China"
)
TODAY = date.today().isoformat()

# ---------- Category Groups (Plan A) & Metadata (Plan C) ----------
CATEGORY_GROUPS = [
    ("Commercial Displays", [7, 6, 5, 1]),
    ("Smart Space & Meeting", [8, 11, 12]),
    ("Retail, Counter & POS", [9, 10, 3, 4]),
    ("Tablets & Monitors", [2, 13]),
    ("E-Paper & E Ink", [14, 15, 16, 17, 18]),
]

CAT_META = {
    1: {
        "short": "All-in-One PC",
        "slug": "android-commercial-all-in-one-pc",
        "desc": "Compact Android commercial all-in-one PCs powered by RK3576S with built-in battery options, engineered for embedded kiosks, smart lockers, and interactive counters.",
        "scenarios": [
            "Retail self-service kiosks and compact POS counters",
            "Smart locker and vending machine embedded control terminals",
            "Industrial equipment HMI and local monitoring panels",
            "Interactive brand info displays in showrooms and offices",
        ],
    },
    2: {
        "short": "Commercial Tablet",
        "slug": "android-commercial-tablet",
        "desc": "Enterprise-grade 10.95-inch Android 16 commercial tablets featuring MT8781 or RK3576S processors and 8000mAh batteries for mobile POS, check-in, and field fleets.",
        "scenarios": [
            "Mobile POS, tableside ordering, and retail clienteling",
            "Hospitality check-in, concierge, and digital registration",
            "Warehouse inspection, field service, and enterprise MDM fleets",
            "Interactive education, training rooms, and event check-in",
        ],
    },
    3: {
        "short": "Cash Register & Kiosk",
        "slug": "commercial-all-in-one-cash-register",
        "desc": "Multi-size portrait Android cash register and self-ordering kiosk terminals (15.6\" to 32\") running RK3576 and Android 14 for QSR, supermarkets, and retail chains.",
        "scenarios": [
            "Quick-service restaurant (QSR) self-ordering kiosks",
            "Supermarket and convenience store self-checkout terminals",
            "Café and beverage counter queue-calling and pickup screens",
            "Multi-size retail POS fleets needing unified Android firmware",
        ],
    },
    4: {
        "short": "Kitchen Digital Signage",
        "slug": "kitchen-digital-signage",
        "desc": "IP65 front-waterproof Android kitchen display systems (KDS) and commercial smart signage in 15.6\", 21.5\", and 23.8\" sizes built for restaurant back-of-house environments.",
        "scenarios": [
            "Commercial kitchen display systems (KDS) and order tracking",
            "Food-prep and high-humidity hospitality back-of-house stations",
            "Quick-service restaurant pass-through and dispatch screens",
            "Catering and bakery workflow status boards",
        ],
    },
    5: {
        "short": "Digital Signage",
        "slug": "commercial-digital-signage",
        "desc": "Commercial Android digital signage displays in 21.5\", 23.8\", and 32\" sizes with FHD/4K and built-in battery options for retail, lobbies, and exhibitions.",
        "scenarios": [
            "Retail store window promotions and in-aisle interactive catalogs",
            "Corporate lobby directories and digital welcome boards",
            "Museum, gallery, and showroom interactive information stands",
            "Hospital and transit waiting area announcements",
        ],
    },
    6: {
        "short": "Ultra-Narrow Bezel",
        "slug": "ultra-narrow-bezel-digital-signage",
        "desc": "Ultra-narrow bezel interactive Android digital signage (15.6\" to 32\", FHD and 4K options) offering borderless aesthetics for modern retail and luxury showrooms.",
        "scenarios": [
            "Modern retail stores seeking borderless, gallery-grade displays",
            "Luxury showroom product lookbooks and interactive endcaps",
            "Multi-screen signage walls with minimal visual distraction",
            "Corporate reception desks and sleek architectural installations",
        ],
    },
    7: {
        "short": "Interactive Signage",
        "slug": "interactive-digital-signage",
        "desc": "Full-range interactive Android digital signage from 8\" to 55\" powered by RK3568, RK3576S, and RK3588S2 for retail wayfinding, campuses, lobbies, and public kiosks.",
        "scenarios": [
            "Retail wayfinding, product discovery, and digital menus",
            "School, campus, and library interactive info kiosks",
            "Healthcare clinic check-in and waiting-room signage",
            "Smart office visitor management and bulletin boards",
        ],
    },
    8: {
        "short": "Meeting Room Signage",
        "slug": "meeting-room-digital-signage-led",
        "desc": "Meeting room booking and status displays (8\" to 32\") with integrated RGB LED light bars, PoE options, Wi-Fi 6, and Rockchip Android platforms for smart offices.",
        "scenarios": [
            "Corporate conference room door scheduling and availability lights",
            "Coworking space hot-desk and huddle-room booking panels",
            "University seminar rooms and lecture hall schedule boards",
            "Hotel banquet hall and business center event signage",
        ],
    },
    9: {
        "short": "L-Type Signage",
        "slug": "l-type-interactive-digital-signage",
        "desc": "Ergonomic L-type desktop interactive Android signage (8\" to 15.6\") built for hotel front desks, bank counters, tabletop ordering, and service rating kiosks.",
        "scenarios": [
            "Hotel front desks and concierge counters",
            "Bank, telecom, and service-desk customer rating terminals",
            "Restaurant tabletop digital menus and table ordering",
            "Retail counter promotional displays with ergonomic viewing angle",
        ],
    },
    10: {
        "short": "Desktop Signage",
        "slug": "desktop-interactive-digital-signage",
        "desc": "Sleek angled desktop interactive digital signage terminals (8\" to 15.6\") for reception desks, check-in tables, checkout counters, and event booths.",
        "scenarios": [
            "Reception desks and office service counters",
            "Hospitality check-in kiosks and guest feedback stands",
            "Retail checkout counters for loyalty and promotions",
            "Conference registration tables and trade-show booths",
        ],
    },
    11: {
        "short": "Smart Home Panel",
        "slug": "smart-home-control-panel",
        "desc": "Wall-mountable smart home central control panels in 10.1\" and 15.6\" sizes with RK3576S, Android 14, PoE, and RGB LED strips for residential and hotel automation.",
        "scenarios": [
            "Whole-home smart automation central wall control",
            "Luxury hotel guest-room lighting, HVAC, and scene panels",
            "Apartment and villa intercom and security dashboards",
            "Commercial building zone control interfaces",
        ],
    },
    12: {
        "short": "Medical Signage",
        "slug": "medical-interactive-digital-signage",
        "desc": "Purpose-built medical interactive digital signage in 10.1\", 13.3\", and 15.6\" sizes for hospital bedside terminals, clinic door displays, and nurse stations.",
        "scenarios": [
            "Hospital bedside patient info and nursing call terminals",
            "Outpatient clinic door displays and doctor schedules",
            "Nurse station dashboards and ward status boards",
            "Pharmacy and diagnostic waiting-area guidance screens",
        ],
    },
    13: {
        "short": "Touchscreen Monitor",
        "slug": "commercial-touchscreen-monitor",
        "desc": "Plug-and-play commercial FHD touchscreen monitors (15.6\", 21.5\", 23.8\") driven by Realtek RTD2555T for external Windows, Linux, and Android host systems.",
        "scenarios": [
            "Dual-screen POS systems paired with Windows or Linux hosts",
            "Industrial PC and automation cabinet touch displays",
            "Self-service kiosk enclosures powered by external mini-PCs",
            "Control room operator desks and lab instrumentation",
        ],
    },
    14: {
        "short": "E-Paper Signage",
        "slug": "e-paper-digital-signage",
        "desc": "Ultra-low-power E Ink Spectra 6, Kaleido Plus, OED Full Color, and monochrome outdoor e-paper digital signage (13.3\" to 32\") with Android, Wi-Fi/Bluetooth, optional 4G LTE/IP54, and DC/battery/solar power.",
        "scenarios": [
            "Retail shelf-edge posters, endcap promotions, and cable-free store signage",
            "Transit stops, campuses, and semi-outdoor boards with battery or solar power",
            "Museums, galleries, and corporate lobbies seeking print-like glare-free visuals",
            "Energy-saving public notices and wide-temperature outdoor displays",
        ],
    },
    15: {
        "short": "E-Paper Photo Frame",
        "slug": "e-paper-digital-photo-frame",
        "desc": "10\" E Ink E6 color e-paper digital photo frame (1600 × 1200, 200 PPI) delivering up to 12 months of battery life per charge with 2.4G Wi-Fi and BLE 4.0 in a metal housing.",
        "scenarios": [
            "Boutique retail art, menu, and decorative countertop showcases",
            "Hospitality suites, reception desks, and gallery gift shops",
            "Cordless home and office art displays with zero backlight glare",
            "Low-maintenance remote signage refreshed twice daily for up to a year",
        ],
    },
    16: {
        "short": "E-Paper Whiteboard",
        "slug": "e-paper-interactive-whiteboard",
        "desc": "Large-format 42\" monochrome E Ink interactive whiteboard (2160 × 2880) with Wacom 4096 electromagnetic pen input, Android 13, Wi-Fi 6, Bluetooth 5.0, and wide-temperature metal housing.",
        "scenarios": [
            "Executive conference rooms and paperless brainstorming hubs",
            "University lecture halls, seminar rooms, and training centers",
            "Architecture, engineering, and studio planning boards",
            "Low-power wide-temperature (-15 to 55 °C) collaborative displays",
        ],
    },
    17: {
        "short": "E-Paper Monitor",
        "slug": "e-paper-monitor",
        "desc": "Eye-friendly 13.3\" monochrome and 25.3\" color E Ink monitors featuring 2 GB + 16 GB configuration, metal enclosures, and optional IP54 protection for low-power commercial viewing.",
        "scenarios": [
            "Low-strain reading, coding, and extended office monitor setups",
            "Static dashboard, ticker, and status monitoring displays",
            "Medical, laboratory, and control room glare-free auxiliary screens",
            "Commercial installations requiring durable metal housing and optional IP54",
        ],
    },
    18: {
        "short": "E-Paper Notebook",
        "slug": "e-paper-notebook",
        "desc": "Slim monochrome e-paper notebooks (9.7\" to 10.3\") in the Kloudnote series with dual capacitive + electromagnetic pen input, Android 8.1/11, Type-C, Wi-Fi/Bluetooth, and multi-format document reading.",
        "scenarios": [
            "Digital note-taking, PDF annotation, and paperless executive meetings",
            "Field inspection, education, and enterprise document review workflows",
            "Lightweight e-reading across EPUB, PDF, MOBI, DOC, and PPT formats",
            "Long-battery mobile productivity with glare-free paper-like comfort",
        ],
    },
}

SPEC_GROUPS = [
    ("Display & Touch", {
        "Screen Size", "Panel Type", "Resolution", "Pixel Density", "Interactive Touch",
        "Brightness", "View Angle", "Contrast Ratio", "Aspect Ratio",
        "Touch IC", "XY Channel", "Camera",
    }),
    ("Platform & Connectivity", {
        "Model", "Series", "Chipset", "System Memory", "Flash Memory", "OS", "Communication",
        "Supported Formats",
    }),
    ("Interfaces, Audio & Features", {
        "Input/Output", "Interface", "Microphone", "Speaker",
        "LED Light bar", "LED light bar", "LED light strip",
        "G-sensor", "Light sensor", "Temperature and humidity sensor",
        "POE/RFID/NFC", "NFC", "NFC/RFID", "External devices",
    }),
    ("Power, Enclosure & Mounting", {
        "Power Input", "Battery", "Battery Life", "Color", "Material", "Process",
        "Waterproof rating", "Operating Temperature", "Storage Temperature", "VESA Mount",
        "Product Size (LxWxH)", "Weight",
    }),
]

# ---------- SVG Icons ----------
ICON_MAIL = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<rect x="3" y="5" width="18" height="14" rx="2"/>'
    '<path d="m3 7 9 6 9-6"/></svg>'
)
ICON_WA = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/></svg>'
)
ICON_GLOBE = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<circle cx="12" cy="12" r="9"/>'
    '<path d="M3.6 9h16.8M3.6 15h16.8"/>'
    '<path d="M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>'
)


def esc(val: str) -> str:
    return html.escape(str(val or ""), quote=True)


def clean_val(val: str) -> str:
    v = re.sub(r"\s+", " ", str(val or "")).strip()
    v = v.replace("*", "×")
    return v


def slugify(text: str) -> str:
    s = text.lower()
    s = s.replace('"', "").replace("'", "")
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def spec_map(p: dict) -> dict:
    m = {}
    for row in p.get("spec", []):
        k = row[0].strip()
        v = clean_val(row[2])
        if k and v:
            m[k] = v
    return m


def format_size_title(p: dict) -> str:
    sizes = p.get("sizes") or []
    if len(sizes) == 1:
        return f'{sizes[0]}"'
    if len(sizes) == 2:
        return f'{sizes[0]}" / {sizes[1]}"'
    if len(sizes) >= 3:
        return f'{sizes[0]}"–{sizes[-1]}"'
    return f'{p["size"]}"'


def build_product_slug(p: dict) -> str:
    size_part = slugify("-".join(p.get("sizes") or [p["size"]]))
    cat_slug = slugify(p["en"])
    # Special clean shortening for verbose category names
    cat_slug = cat_slug.replace("with-led-light-bar", "led")
    words = cat_slug.split("-")
    stopwords = {"with", "and", "for", "of", "in", "the", "a", "an", "to"}
    if len(words) > 7:
        words = words[:7]
    while words and words[-1] in stopwords:
        words.pop()
    return f"{p['id'].lower()}-{size_part}-{'-'.join(words)}"


def normalize_cat_name(en: str) -> str:
    if en == "Touchscreen monitor":
        return "Touchscreen Monitor"
    return en


def primary_chip(chip_str: str) -> str:
    if not chip_str:
        return ""
    chips = re.findall(r"(RK\d+[A-Z0-9]*|MT\d+[A-Z0-9]*|Realtek\s+RTD\d+[A-Z0-9]*)", chip_str)
    if chips:
        seen = []
        for c in chips:
            c = c.strip()
            if c not in seen:
                seen.append(c)
        return " / ".join(seen[:2])
    return chip_str.split(",")[0].strip()[:28]


def has_val(text: str, *keywords: str) -> bool:
    t = (text or "").lower()
    return any(k.lower() in t for k in keywords)


def build_product_copy(p: dict) -> dict:
    """Derive accurate, grounded title, summary, features, FAQ & SEO description from specs."""
    sm = spec_map(p)
    pid = p["id"]
    cat_name = normalize_cat_name(p["en"])
    size_title = format_size_title(p)
    res_raw = sm.get("Resolution", "")
    is_4k = "3840" in res_raw or "3480" in res_raw or "4k" in res_raw.lower()
    os_val = sm.get("OS", "")
    chip_val = sm.get("Chipset", "")
    chip_short = primary_chip(chip_val)
    ram = sm.get("System Memory", "")
    rom = sm.get("Flash Memory", "")
    bright = sm.get("Brightness", "")
    touch = sm.get("Interactive Touch", "")
    comm = sm.get("Communication", "")
    io_val = sm.get("Input/Output", "") or sm.get("Interface", "")
    cam = sm.get("Camera", "")
    mic = sm.get("Microphone", "")
    spk = sm.get("Speaker", "")
    def real_val(v: str) -> str:
        s = (v or "").strip()
        return "" if s.lower() in ("", "/", "-", "n/a", "na", "no", "none") else s

    led = real_val(sm.get("LED Light bar", "") or sm.get("LED light bar", "") or sm.get("LED light strip", ""))
    battery = real_val(sm.get("Battery", ""))
    water = real_val(sm.get("Waterproof rating", ""))
    vesa = real_val(sm.get("VESA Mount", ""))
    dim = real_val(sm.get("Product Size (LxWxH)", ""))
    color = real_val(sm.get("Color", ""))
    nfc = real_val(sm.get("POE/RFID/NFC", "") or sm.get("NFC", "") or sm.get("NFC/RFID", ""))
    ext_dev = real_val(sm.get("External devices", ""))

    has_poe = has_val(io_val + " " + nfc, "poe")
    has_wifi6 = has_val(comm, "ax", "wi-fi 6", "wifi 6")

    # E-Paper specialized branch (categories 14-18)
    if p.get("epaper") or p["cat"] in (14, 15, 16, 17, 18):
        panel_val = real_val(sm.get("Panel Type", ""))
        series_val = real_val(sm.get("Series", "") or p.get("series", ""))
        weight_val = real_val(sm.get("Weight", ""))
        op_temp = real_val(sm.get("Operating Temperature", ""))
        power_in = real_val(sm.get("Power Input", ""))
        ppi = real_val(sm.get("Pixel Density", ""))
        bat_life = real_val(sm.get("Battery Life", ""))
        formats = real_val(sm.get("Supported Formats", ""))
        res_clean = "" if "not disclosed" in res_raw.lower() else res_raw

        if p["cat"] == 14:
            base_name = f"{size_title} {panel_val} E-Paper Digital Signage" if panel_val else f"{size_title} E-Paper Digital Signage"
        elif p["cat"] == 15:
            base_name = f"{size_title} {panel_val} Digital Photo Frame"
        elif p["cat"] == 16:
            base_name = f"{size_title} {panel_val} Interactive Whiteboard"
        elif p["cat"] == 17:
            base_name = f"{size_title} {panel_val} Monitor"
        else:
            base_name = f"{size_title} {panel_val} Notebook"

        h1_title = f"{base_name} ({pid})"
        page_title = f"{h1_title} | {BRAND}"

        parts = [f"The {BRAND} {pid} is a {size_title} {cat_name.lower()}"]
        if panel_val:
            parts[0] += f" with a {panel_val} display"
        if res_clean:
            parts[0] += f" ({res_clean}{' / ' + ppi if ppi else ''})"
        if chip_val:
            parts.append(f"powered by {chip_val.split(',')[0].strip()}")
        if os_val:
            parts.append(f"running {os_val}")
        summary = ", ".join(parts) + "."

        extras = []
        if ram and rom:
            extras.append(f"{ram} RAM / {rom} storage")
        elif ram:
            extras.append(ram)
        if comm:
            extras.append(comm)
        if power_in:
            extras.append(f"{power_in} power")
        if bat_life:
            extras.append(f"{bat_life} battery life")
        elif battery:
            extras.append(f"battery ({battery.split('(')[0].strip()})")
        if water:
            extras.append(f"{water} protection")
        if weight_val:
            extras.append(f"{weight_val} weight")
        if extras:
            summary += " Key hardware highlights include " + ", ".join(extras[:5]) + "."

        meta_desc = summary
        if len(meta_desc) > 165:
            meta_desc = meta_desc[:162].rsplit(" ", 1)[0] + "..."

        f1_bits = [x for x in [
            f"{size_title} {panel_val} reflective panel" if panel_val else f"{size_title} e-paper panel",
            f"{res_clean} resolution" if res_clean else "",
            ppi,
            touch,
        ] if x]
        features = [
            (
                "Paper-Like Reflective Display",
                "Built with a " + ", ".join(f1_bits)
                + ". Delivers glare-free, print-like visibility with ultra-low power consumption under ambient lighting.",
            ),
        ]
        if p["cat"] == 15:
            features.append((
                "Ultra-Long Wireless Standby",
                f"Connects via {comm or 'wireless'} with {bat_life or 'long-life battery'} powered by {battery or 'internal Li-ion battery'}, ideal for cordless retail, gallery, and tabletop showcase placement.",
            ))
        elif p["cat"] == 17:
            features.append((
                "Compact Commercial Configuration",
                f"Configured with {ram or '2 GB + 16 GB'} in a durable {sm.get('Material', 'metal housing')} for dependable eye-friendly monitoring and static signage deployments.",
            ))
        else:
            p2_bits = [x for x in [
                f"{chip_val} processor" if chip_val else "",
                f"{ram} memory" if ram else "",
                f"{rom} storage" if rom else "",
                os_val,
            ] if x]
            features.append((
                "Android E-Paper Platform",
                "Equipped with " + ", ".join(p2_bits)
                + ". Supports flexible software deployment, remote content management, and commercial integration.",
            ))

        d3_bits = [x for x in [
            f"power input ({power_in})" if power_in else "",
            f"wireless ({comm})" if comm else "",
            f"operating temp {op_temp}" if op_temp else "",
            f"dimensions {dim}" if dim else "",
            f"weight {weight_val}" if weight_val else "",
            f"protection {water}" if water else "",
        ] if x]
        features.append((
            "Power, Enclosure & Field Readiness",
            "Engineered for practical rollout with " + ", ".join(d3_bits[:4])
            + (f" and {formats} document support." if formats else "."),
        ))

        faqs = [
            (
                f"What display panel and resolution does the {BRAND} {pid} feature?",
                f"Model {pid} uses a {size_title} {panel_val or 'E Ink'} display"
                + (f" with {res_clean} resolution" if res_clean else " (exact resolution is not disclosed in the source datasheet)")
                + (f" ({ppi})" if ppi else "") + ".",
            ),
        ]
        if p["cat"] == 14:
            faqs.append((
                f"What power options and environmental protection does the {pid} support?",
                f"It supports {power_in or 'DC IN / battery / solar'}, operates from {op_temp or '0–50 °C'}, and offers {water or 'IP54 (optional)'} inside a metal enclosure.",
            ))
        elif p["cat"] == 15:
            faqs.append((
                f"How long does the {pid} battery last?",
                f"Battery life is rated up to {bat_life} using a {battery}.",
            ))
        elif p["cat"] == 16:
            faqs.append((
                f"Does the {pid} support stylus writing and wireless connectivity?",
                f"Yes. It supports {touch} along with {comm} and operates across {op_temp}.",
            ))
        elif p["cat"] == 18:
            faqs.append((
                f"What document formats and touch inputs does the {pid} support?",
                f"It supports {touch} input and reads {formats} files, connecting via {io_val or 'Type-C'} and {comm}.",
            ))
        else:
            faqs.append((
                f"What enclosure and protection options are available for {pid}?",
                f"It ships in a {sm.get('Material', 'metal housing')} with {water or 'optional IP54'} protection.",
            ))
        faqs.append((
            f"Does {BRAND} support OEM/ODM customization for model {pid}?",
            f"Yes. {LEGAL_NAME} ({BRAND}) supports bulk OEM/ODM customization including logo branding, pre-installed software/OS imaging, optional 4G LTE/IP54 modules, and custom enclosures depending on volume. Contact {CONTACT_EMAIL} or WhatsApp {PHONE_DISPLAY}.",
        ))

        badges = []
        if "spectra 6" in panel_val.lower():
            badges.append("Spectra 6")
        elif "kaleido" in panel_val.lower():
            badges.append("Kaleido+")
        elif "oed" in panel_val.lower():
            badges.append("OED Color")
        elif "e6" in panel_val.lower():
            badges.append("E Ink E6")
        elif "e ink" in panel_val.lower():
            badges.append("E Ink")
        else:
            badges.append("E-Paper")
        if os_val:
            badges.append(os_val)
        elif ppi:
            badges.append(ppi)
        if has_val(power_in, "solar"):
            badges.append("Solar")
        elif has_val(touch, "wacom", "electromagnetic"):
            badges.append("EMR Pen")
        elif has_val(water, "ip54"):
            badges.append("IP54")
        elif bat_life:
            badges.append("12-Mo Bat")

        return {
            "h1": h1_title,
            "title": page_title,
            "base_name": base_name,
            "cat_name": cat_name,
            "size_title": size_title,
            "summary": summary,
            "meta_desc": meta_desc,
            "features": features,
            "faqs": faqs,
            "badges": badges[:3],
            "is_4k": False,
            "has_led": False,
            "has_poe": False,
            "has_water": bool(water),
            "has_battery": bool(battery or has_val(power_in, "battery")),
            "is_epaper": True,
            "chip_raw": chip_val,
            "chip_short": chip_short or panel_val,
            "res_raw": res_clean or res_raw,
            "os_val": os_val,
            "dim": dim,
            "color": color,
            "bright": "",
        }

    # Build distinctive product name (used for H1 and <title>)
    if p["cat"] == 8 and "With LED Light Bar" in cat_name:
        base_name = f"{size_title} Meeting Room Interactive Digital Signage with RGB LED Light Bar"
    elif is_4k:
        base_name = f"{size_title} {cat_name} (FHD / 4K Optional)"
    elif p["cat"] == 13:
        base_name = f"{size_title} Commercial Touchscreen Monitor"
    else:
        with_parts = []
        if led:
            with_parts.append("RGB LED Bar" if "rgb" in led.lower() else "LED Light Bar")
        if has_poe:
            with_parts.append("PoE")
        if water:
            ip_match = re.search(r"IP\d+", water, re.I)
            with_parts.append(f"{ip_match.group(0).upper()} Waterproof" if ip_match else "Waterproof")
        if battery:
            with_parts.append("Built-in Battery")
        suffix = f" with {' & '.join(with_parts[:2])}" if with_parts else ""
        base_name = f"{size_title} {cat_name}{suffix}"

    h1_title = f"{base_name} ({pid})"
    page_title = f"{h1_title} | {BRAND}"

    # Answer-First GEO summary (factual, high-density, strictly from specs)
    parts = [f"The {BRAND} {pid} is a {size_title} {cat_name.lower()}"]
    if res_raw:
        parts[0] += f" featuring a {res_raw.replace(',', ' / ')} display"
    if chip_short:
        parts.append(f"powered by {chip_short}")
    if os_val:
        parts.append(f"running {os_val.split(',')[0].strip()}")
    summary = ", ".join(parts) + "."

    extras = []
    if ram and rom:
        extras.append(f"{ram} RAM / {rom} storage")
    if has_poe:
        extras.append("RJ45 PoE support")
    if has_wifi6:
        extras.append("Wi-Fi 6")
    if led:
        extras.append(f"integrated {led}")
    if water:
        extras.append(f"waterproof rating {water}")
    if battery:
        extras.append(f"built-in battery ({battery})")
    if nfc and has_val(nfc, "nfc", "rfid"):
        extras.append("optional/integrated NFC/RFID")
    if cam and cam.lower() not in ("no", "none", "n/a", "-"):
        extras.append(f"{cam} camera")
    if extras:
        summary += " Key hardware highlights include " + ", ".join(extras[:5]) + "."

    meta_desc = summary
    if len(meta_desc) > 165:
        meta_desc = meta_desc[:162].rsplit(" ", 1)[0] + "..."

    # 3 tailored feature cards grounded in real specs
    features = []
    disp_detail = []
    if res_raw:
        disp_detail.append(f"{res_raw} resolution")
    if bright:
        disp_detail.append(f"{bright} brightness")
    if touch:
        disp_detail.append(touch)
    features.append((
        "Display & Touch Clarity",
        f"Built with a {size_title} {sm.get('Panel Type', 'LCD panel')} offering "
        + ", ".join(disp_detail[:3])
        + ". Designed for responsive commercial interaction and clear readability.",
    ))

    if p["cat"] == 13:
        features.append((
            "Plug-and-Play Controller",
            f"Driven by {chip_val or 'commercial display controller'} for dependable external host "
            f"connectivity. Ideal as a secondary POS screen, kiosk monitor, or industrial HMI paired "
            f"with Windows, Linux, or Android hosts.",
        ))
    else:
        plat_bits = []
        if chip_val:
            plat_bits.append(f"{chip_val} processor")
        if ram and rom:
            plat_bits.append(f"{ram} memory and {rom} flash storage")
        if os_val:
            plat_bits.append(f"{os_val}")
        features.append((
            "Commercial Android Platform",
            "Equipped with " + ", ".join(plat_bits)
            + ". Built for reliable continuous operation, custom APK deployment, and streamlined fleet management.",
        ))

    conn_bits = []
    if led:
        conn_bits.append(f"LED indicator ({led})")
    if has_poe:
        conn_bits.append("PoE single-cable power/data")
    if has_wifi6:
        conn_bits.append("Wi-Fi 6 wireless")
    elif comm:
        conn_bits.append(comm)
    if mic and mic.lower() not in ("no", "none", "n/a", "-"):
        conn_bits.append("integrated microphone")
    if spk and spk.lower() not in ("no", "none", "n/a", "-"):
        conn_bits.append(f"speakers ({spk})")
    if water:
        conn_bits.append(f"{water} protection")
    if battery:
        conn_bits.append(f"battery ({battery})")
    if ext_dev:
        conn_bits.append(ext_dev)
    if vesa:
        conn_bits.append(f"VESA mount ({vesa})")

    if conn_bits:
        features.append((
            "Deployment & Connectivity",
            "Designed for practical commercial rollout with " + ", ".join(conn_bits[:4]) + "."
            + (f" Enclosure size: {dim}." if dim else ""),
        ))
    else:
        features.append((
            "Commercial Enclosure & I/O",
            f"Complete commercial I/O ({io_val or 'standard ports'})"
            + (f" housed in a {color} enclosure" if color else "")
            + (f" measuring {dim}." if dim else "."),
        ))

    # Tailored FAQs
    faqs = []
    if p["cat"] == 13:
        faqs.append((
            f"Does the {BRAND} {pid} include a built-in Android system?",
            f"No. Model {pid} is a dedicated touchscreen monitor powered by {chip_short or 'a display driver board'}, designed to connect to an external host such as a Windows PC, Linux box, or mini-PC.",
        ))
    else:
        faqs.append((
            f"What processor and operating system power the {BRAND} {pid}?",
            f"It is configured with {chip_val or 'a Rockchip commercial chipset'} running {os_val or 'Android'}, with {ram or 'configurable RAM'} and {rom or 'configurable storage'}.",
        ))

    if has_poe:
        faqs.append((
            f"Does the {pid} support Power over Ethernet (PoE)?",
            f"Yes. Model {pid} lists PoE support in its specifications ({io_val or nfc}), enabling cleaner single-cable installation for commercial spaces.",
        ))
    elif vesa:
        faqs.append((
            f"How can the {pid} be mounted?",
            f"It supports VESA mounting ({vesa}) and standard commercial deployment options. Contact {BRAND} for custom brackets or kiosk enclosures.",
        ))
    elif water:
        faqs.append((
            f"What is the environmental protection rating of the {pid}?",
            f"The specification sheet lists a waterproof rating of {water}, making it suitable for commercial kitchen and hospitality environments.",
        ))
    else:
        faqs.append((
            f"What screen sizes and colors are available for {pid}?",
            f"Available screen size option(s): {size_title} ({res_raw or 'see spec table'})."
            + (f" Standard finish: {color}." if color else ""),
        ))

    faqs.append((
        f"Does {BRAND} support OEM/ODM customization for model {pid}?",
        f"Yes. {LEGAL_NAME} ({BRAND}) supports bulk OEM/ODM customization including logo branding, housing color, pre-installed APK/OS imaging, and optional modules depending on project volume. Contact {CONTACT_EMAIL} or WhatsApp {PHONE_DISPLAY} for a quote.",
    ))

    # Build key badge chip list for cards
    badges = []
    if chip_short:
        badges.append(chip_short.split("/")[0].strip())
    if os_val:
        os_short = os_val.split(",")[0].split("(")[0].strip()
        if len(os_short) <= 14:
            badges.append(os_short)
    if is_4k:
        badges.append("4K")
    if led:
        badges.append("RGB LED" if "rgb" in led.lower() else "LED Bar")
    if has_poe:
        badges.append("PoE")
    if water:
        ip_m = re.search(r"IP\d+", water, re.I)
        badges.append(ip_m.group(0).upper() if ip_m else "Waterproof")
    if battery:
        badges.append("Battery")

    return {
        "h1": h1_title,
        "title": page_title,
        "base_name": base_name,
        "cat_name": cat_name,
        "size_title": size_title,
        "summary": summary,
        "meta_desc": meta_desc,
        "features": features,
        "faqs": faqs,
        "badges": badges[:3],
        "is_4k": is_4k,
        "has_led": bool(led),
        "has_poe": has_poe,
        "has_water": bool(water),
        "has_battery": bool(battery),
        "chip_raw": chip_val,
        "chip_short": chip_short,
        "res_raw": res_raw,
        "os_val": os_val,
        "dim": dim,
        "color": color,
        "bright": bright,
    }


def quote_links(model_label: str = "eellnet Digital Signage") -> dict:
    subj = urllib.parse.quote(f"Quote Inquiry: {model_label}")
    body = urllib.parse.quote(
        f"Hello eellnet team,\n\nI would like to request a quotation and lead time for: {model_label}.\n"
        f"Estimated quantity: \nTarget market/country: \n\nThank you."
    )
    wa_text = urllib.parse.quote(
        f"Hi eellnet, I am interested in {model_label} ({SITE_URL}). Could you please share pricing and specs?"
    )
    return {
        "email": f"mailto:{CONTACT_EMAIL}?subject={subj}&body={body}",
        "whatsapp": f"https://wa.me/{WHATSAPP_NUMBER}?text={wa_text}",
        "website": COMPANY_WEBSITE,
    }


def render_quote_buttons(model_label: str, size_cls: str = "") -> str:
    links = quote_links(model_label)
    cls_extra = f" {size_cls}" if size_cls else ""
    return (
        f'<a class="btn btn-primary{cls_extra}" href="{esc(links["email"])}">{ICON_MAIL}<span>Email Quote</span></a>'
        f'<a class="btn btn-wa{cls_extra}" href="{esc(links["whatsapp"])}" target="_blank" rel="noopener">{ICON_WA}<span>WhatsApp</span></a>'
        f'<a class="btn btn-outline{cls_extra}" href="{esc(links["website"])}" target="_blank" rel="noopener">{ICON_GLOBE}<span>Official Website</span></a>'
    )


def render_header(prefix: str, active: str = "") -> str:
    wa_top = quote_links("eellnet 2026 Digital Signage")["whatsapp"]
    return f"""<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="{prefix}index.html">
      <span class="brand-mark">EL</span>
      <span>{BRAND}<span class="brand-sub">Commercial Digital Signage</span></span>
    </a>
    <nav class="site-nav" aria-label="Primary navigation">
      <a href="{prefix}index.html" class="{'active' if active == 'home' else ''}">Home</a>
      <a href="{prefix}products/index.html" class="{'active' if active == 'products' else ''}">All Products</a>
      <a href="{prefix}guides/index.html" class="{'active' if active == 'guides' else ''}">Guides</a>
      <a href="{prefix}catalogue-book.html">Flipbook Catalogue</a>
      <a href="{esc(COMPANY_WEBSITE)}" target="_blank" rel="noopener">Contact</a>
    </nav>
    <div class="header-cta">
      <a class="btn btn-wa btn-sm" href="{esc(wa_top)}" target="_blank" rel="noopener">{ICON_WA}<span>WhatsApp</span></a>
      <a class="btn btn-primary btn-sm" href="mailto:{CONTACT_EMAIL}">{ICON_MAIL}<span>Get Quote</span></a>
    </div>
    <button type="button" class="nav-toggle" aria-expanded="false" aria-label="Toggle navigation">Menu</button>
  </div>
</header>"""


def render_cta_band(model_label: str) -> str:
    links = quote_links(model_label)
    return f"""<section class="cta-band">
  <div class="container cta-inner">
    <div>
      <h2>Need Pricing, Samples, or OEM/ODM Customization?</h2>
      <p>Reach the {BRAND} ({LEGAL_NAME}) sales engineering team directly by email, WhatsApp, or through our official website.</p>
    </div>
    <div class="cta-actions">
      <a class="btn btn-primary" href="{esc(links['email'])}">{ICON_MAIL}<span>{CONTACT_EMAIL}</span></a>
      <a class="btn btn-wa" href="{esc(links['whatsapp'])}" target="_blank" rel="noopener">{ICON_WA}<span>WhatsApp {PHONE_DISPLAY}</span></a>
      <a class="btn btn-ghost-light" href="{esc(links['website'])}" target="_blank" rel="noopener">{ICON_GLOBE}<span>www.eellnet.com</span></a>
    </div>
  </div>
</section>"""


def render_footer(prefix: str, cats: list) -> str:
    cat_by_no = {c["no"]: c for c in cats}
    total_models = sum(c["n"] for c in cats)
    groups_html = ""
    for idx, (gtitle, gnos) in enumerate(CATEGORY_GROUPS):
        items = "\n".join(
            f'<li><a class="footer-cat-link" href="{prefix}category/{CAT_META[no]["slug"]}/">'
            f'<span>{esc(CAT_META[no]["short"])}</span><span class="cnt">{cat_by_no[no]["n"]}</span></a></li>'
            for no in gnos
            if no in cat_by_no
        )
        all_link = (
            f'<a class="footer-all-link" href="{prefix}products/index.html">View All {total_models} Products &rarr;</a>'
            if idx == len(CATEGORY_GROUPS) - 1
            else ""
        )
        groups_html += f'<div class="footer-col"><h4>{esc(gtitle)}</h4><ul>{items}</ul>{all_link}</div>'
    wa_link = quote_links("eellnet Digital Signage")["whatsapp"]
    return f"""<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-col">
        <a class="brand" href="{prefix}index.html" style="margin-bottom:10px">
          <span class="brand-mark">EL</span>
          <span>{BRAND}<span class="brand-sub">{LEGAL_NAME}</span></span>
        </a>
        <p style="margin:8px 0 0;line-height:1.6">Manufacturer of commercial Android digital signage, meeting room displays, L-type kiosks, POS terminals, and touchscreen monitors.</p>
      </div>
      <div class="footer-groups">
        {groups_html}
      </div>
      <div class="footer-col">
        <h4>Direct Contact</h4>
        <ul>
          <li><a href="mailto:{CONTACT_EMAIL}">Email: {CONTACT_EMAIL}</a></li>
          <li><a href="{esc(wa_link)}" target="_blank" rel="noopener">WhatsApp: {PHONE_DISPLAY}</a></li>
          <li><a href="{esc(COMPANY_WEBSITE)}" target="_blank" rel="noopener">Website: eellnet.com/contactus</a></li>
          <li><a href="{prefix}guides/index.html">Engineering Field Guides</a></li>
          <li><a href="{prefix}catalogue-book.html">2026 Flipbook Catalogue</a></li>
          <li><a href="{prefix}llms.txt">AI Index (llms.txt)</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; {TODAY[:4]} {LEGAL_NAME} ({BRAND}). All rights reserved.</span>
      <span>{ADDRESS}</span>
    </div>
  </div>
</footer>"""


def html_shell(
    title: str,
    description: str,
    canonical: str,
    prefix: str,
    body_html: str,
    og_image: str = "",
    og_type: str = "website",
    json_ld_blocks: list | None = None,
) -> str:
    og_img_tag = f'\n<meta property="og:image" content="{esc(og_image)}">' if og_image else ""
    tw_img_tag = f'\n<meta name="twitter:image" content="{esc(og_image)}">' if og_image else ""
    ld_html = ""
    for block in (json_ld_blocks or []):
        ld_html += f'\n<script type="application/ld+json">\n{json.dumps(block, ensure_ascii=False, indent=2)}\n</script>'

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{esc(canonical)}">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:type" content="{esc(og_type)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{esc(canonical)}">{og_img_tag}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">{tw_img_tag}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="{prefix}assets/styles.css?v=3">{ld_html}
</head>
<body>
{body_html}
<script src="{prefix}assets/app.js?v=2" defer></script>
</body>
</html>
"""


def group_specs(spec_rows: list) -> list:
    remaining = [(r[0].strip(), clean_val(r[2])) for r in spec_rows if r[0].strip() and clean_val(r[2])]
    used = set()
    grouped = []
    for gname, gkeys in SPEC_GROUPS:
        rows = []
        for idx, (k, v) in enumerate(remaining):
            if k in gkeys and idx not in used:
                rows.append((k, v))
                used.add(idx)
        if rows:
            grouped.append((gname, rows))
    leftovers = [(k, v) for idx, (k, v) in enumerate(remaining) if idx not in used]
    if leftovers:
        grouped.append(("Additional Specifications", leftovers))
    return grouped


def render_sidebar(prefix: str, cats: list, active_cat_no: int | None, total_count: int) -> str:
    cat_by_no = {c["no"]: c for c in cats}
    all_active = " active" if active_cat_no is None else ""
    groups_html = ""
    for gtitle, gnos in CATEGORY_GROUPS:
        items = ""
        for no in gnos:
            c = cat_by_no.get(no)
            if not c:
                continue
            cls = " active" if active_cat_no == no else ""
            slug = CAT_META[no]["slug"]
            items += (
                f'<li><a class="sidebar-cat-link{cls}" href="{prefix}category/{slug}/">'
                f'<span>{esc(CAT_META[no]["short"])}</span><span class="cnt">{c["n"]}</span></a></li>'
            )
        groups_html += f'<div class="cat-group-block"><div class="cat-group-label">{esc(gtitle)}</div><ul class="sidebar-cat-list">{items}</ul></div>'

    return f"""<div class="sidebar-backdrop" id="sidebar-backdrop"></div>
<aside class="filter-sidebar" id="filter-sidebar" aria-label="Product filters">
  <div class="sidebar-head">
    <strong>Browse &amp; Filter</strong>
    <button type="button" class="sidebar-close" id="sidebar-close">Done</button>
  </div>
  <div class="filter-group" style="padding-top:4px">
    <input id="catalog-search" class="filter-input" type="search" placeholder="Search model, chip, size..." aria-label="Search products">
  </div>
  <div class="filter-group">
    <div class="filter-group-title">Categories</div>
    <ul class="sidebar-cat-list" style="margin-bottom:10px">
      <li><a class="sidebar-cat-link{all_active}" href="{prefix}products/index.html"><span>All Products</span><span class="cnt">{total_count}</span></a></li>
    </ul>
    {groups_html}
  </div>
  <div class="filter-group">
    <div class="filter-group-title">Screen Size</div>
    <div class="facet-list">
      <label class="facet-item"><input type="checkbox" data-filter="size" value="small" data-label='8"–10.95"'> Compact (8&quot; – 10.95&quot;)</label>
      <label class="facet-item"><input type="checkbox" data-filter="size" value="medium" data-label='13.3"–21.5"'> Mid-Size (13.3&quot; – 21.5&quot;)</label>
      <label class="facet-item"><input type="checkbox" data-filter="size" value="large" data-label='23.8"–55"'> Large (23.8&quot; – 55&quot;)</label>
    </div>
  </div>
  <div class="filter-group">
    <div class="filter-group-title">Key Features</div>
    <div class="facet-list">
      <label class="facet-item"><input type="checkbox" data-filter="feat" value="led" data-label="RGB LED Bar"> RGB LED Light Bar</label>
      <label class="facet-item"><input type="checkbox" data-filter="feat" value="poe" data-label="PoE"> PoE Support</label>
      <label class="facet-item"><input type="checkbox" data-filter="feat" value="4k" data-label="4K Optional"> 4K Optional</label>
      <label class="facet-item"><input type="checkbox" data-filter="feat" value="ip65" data-label="IP65 / IP54"> IP65 / IP54 Protection</label>
      <label class="facet-item"><input type="checkbox" data-filter="feat" value="battery" data-label="Battery"> Built-in Battery</label>
      <label class="facet-item"><input type="checkbox" data-filter="feat" value="epaper" data-label="E-Paper / E Ink"> E-Paper / E Ink</label>
    </div>
  </div>
  <div class="filter-group">
    <div class="filter-group-title">Platform / Chipset</div>
    <div class="facet-list">
      <label class="facet-item"><input type="checkbox" data-filter="chip" value="rk3568" data-label="RK3568"> RK3568</label>
      <label class="facet-item"><input type="checkbox" data-filter="chip" value="rk3576" data-label="RK3576 / RK3576S"> RK3576 / RK3576S</label>
      <label class="facet-item"><input type="checkbox" data-filter="chip" value="rk3588" data-label="RK3588 / RK3588S2"> RK3588 / RK3588S2</label>
      <label class="facet-item"><input type="checkbox" data-filter="chip" value="mt8781" data-label="MT8781"> MT8781</label>
      <label class="facet-item"><input type="checkbox" data-filter="chip" value="rtd2555t" data-label="RTD2555T"> RTD2555T (Monitor)</label>
    </div>
  </div>
</aside>"""


def render_product_card(p: dict, copy: dict, slug: str, prefix: str) -> str:
    sizes_csv = ",".join(str(s) for s in (p.get("sizes") or [p["size"]]))
    feats = []
    if copy["has_led"]:
        feats.append("led")
    if copy["has_poe"]:
        feats.append("poe")
    if copy["is_4k"]:
        feats.append("4k")
    if copy["has_water"]:
        feats.append("ip65")
    if copy["has_battery"]:
        feats.append("battery")
    if copy.get("is_epaper") or p.get("epaper"):
        feats.append("epaper")
    chips = []
    clow = (copy["chip_raw"] or "").lower()
    if "rk3568" in clow:
        chips.append("rk3568")
    if "rk3576" in clow:
        chips.append("rk3576")
    if "rk3588" in clow:
        chips.append("rk3588")
    if "mt8781" in clow:
        chips.append("mt8781")
    if "rtd2555" in clow:
        chips.append("rtd2555t")

    search_blob = " ".join([
        p["id"], copy["h1"], copy["cat_name"], copy["chip_short"],
        copy["res_raw"], copy["os_val"], copy["size_title"],
        " ".join(feats), " ".join(chips),
    ])
    badge_right = ""
    if copy["has_led"]:
        badge_right = '<span class="badge badge-feat">LED Bar</span>'
    elif copy["is_4k"]:
        badge_right = '<span class="badge badge-feat">4K</span>'
    elif p.get("new"):
        badge_right = '<span class="badge badge-new">NEW</span>'

    chips_html = "".join(f'<span class="chip">{esc(b)}</span>' for b in copy["badges"])
    return f"""<a class="product-card" href="{prefix}products/{slug}/" data-cat="{p['cat']}" data-sizes="{esc(sizes_csv)}" data-feats="{esc(','.join(feats))}" data-chips="{esc(','.join(chips))}" data-search="{esc(search_blob)}">
  <div class="product-thumb">
    <span class="badge badge-id">{esc(p['id'])}</span>{badge_right}
    <img src="{prefix}img/{esc(p['main'])}" alt="{esc(copy['h1'])}" loading="lazy">
  </div>
  <div class="product-body">
    <div class="product-cat">{esc(CAT_META[p['cat']]['short'])}</div>
    <h3>{esc(copy['base_name'])}</h3>
    <div class="chip-row">{chips_html}</div>
    <div class="product-foot">
      <span class="size-tag">{esc(copy['size_title'])}</span>
      <span>View Details &rarr;</span>
    </div>
  </div>
</a>"""


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    cats = data["cats"]
    products = data["products"]

    # Prepare enriched product records
    enriched = []
    seen_slugs = set()
    for p in products:
        slug = build_product_slug(p)
        if slug in seen_slugs:
            slug = f"{slug}-{p['id'].lower()}"
        seen_slugs.add(slug)
        copy = build_product_copy(p)
        enriched.append((p, copy, slug))

    # Ensure output directories
    (ROOT / "products").mkdir(parents=True, exist_ok=True)

    # ---------- 1. Generate 55 Standalone Product Pages ----------
    sitemap_urls = [
        (f"{SITE_URL}/", "1.0", "weekly"),
        (f"{SITE_URL}/products/", "0.95", "weekly"),
        (f"{SITE_URL}/catalogue-book.html", "0.5", "monthly"),
    ]
    llms_lines = [
        f"# {BRAND} — 2026 Commercial Digital Signage Product Catalog",
        "",
        f"> Official product catalog of {LEGAL_NAME} ({BRAND}), a Shenzhen manufacturer of commercial Android digital signage, meeting room displays with LED light bars, L-type kiosks, POS terminals, smart home control panels, medical displays, and touchscreen monitors.",
        "",
        "## Official Links & Contact",
        f"- Catalog Home: {SITE_URL}/",
        f"- All Products List: {SITE_URL}/products/",
        f"- 2026 Flipbook Catalogue: {SITE_URL}/catalogue-book.html",
        f"- Official Website: {COMPANY_HOME}",
        f"- Contact Page: {COMPANY_WEBSITE}",
        f"- Email: {CONTACT_EMAIL}",
        f"- WhatsApp: https://wa.me/{WHATSAPP_NUMBER} ({PHONE_DISPLAY})",
        f"- Address: {ADDRESS}",
        "",
        f"## Product Index ({len(enriched)} Models Across {len(cats)} Categories)",
    ]
    llms_full_lines = list(llms_lines) + [""]

    for c in cats:
        llms_lines.append("")
        cslug = CAT_META[c["no"]]["slug"]
        llms_lines.append(
            f"### {c['no']:02d}. {normalize_cat_name(c['en'])} ({c['n']} models) — "
            f"{SITE_URL}/category/{cslug}/"
        )
        for p, copy, slug in enriched:
            if p["cat"] != c["no"]:
                continue
            url = f"{SITE_URL}/products/{slug}/"
            llms_lines.append(
                f"- [{p['id']}: {copy['base_name']}]({url}) — "
                f"{copy['size_title']} | {copy['res_raw']} | {copy['chip_short']} | {copy['os_val'] or 'Monitor'}"
            )

    for p, copy, slug in enriched:
        out_dir = ROOT / "products" / slug
        out_dir.mkdir(parents=True, exist_ok=True)
        prefix = "../../"
        canonical = f"{SITE_URL}/products/{slug}/"
        sitemap_urls.append((canonical, "0.85", "monthly"))

        # Images: main + accessory product angles + scene media
        gallery = [{"src": p["main"], "alt": f"{copy['h1']} front view", "scene": False}]
        for idx, acc in enumerate(p.get("acc", []), start=1):
            gallery.append({"src": acc, "alt": f"{copy['h1']} detail view {idx}", "scene": False})
        scene_items = []
        for idx, m in enumerate(p.get("media", []), start=1):
            is_scene = m.get("fit") == "cover"
            label = f"{copy['h1']} application scene {idx}" if is_scene else f"{copy['h1']} product view {idx}"
            gallery.append({"src": m["src"], "alt": label, "scene": is_scene})
            if is_scene:
                scene_items.append((m["src"], label))

        thumbs_html = ""
        if gallery:
            thumbs_html = '<div class="pd-thumbs">' + "".join(
                f'<button type="button" class="pd-thumb{" active" if i == 0 else ""}{" scene" if g["scene"] else ""}" '
                f'data-src="{prefix}img/{esc(g["src"])}" data-alt="{esc(g["alt"])}" data-scene="{"1" if g["scene"] else "0"}" '
                f'aria-label="View image {i + 1}">'
                f'<img src="{prefix}img/{esc(g["src"])}" alt="{esc(g["alt"])}" loading="lazy"></button>'
                for i, g in enumerate(gallery)
            ) + "</div>"

        # Key 4 highlight boxes
        key_boxes_html = "".join(
            f'<div class="key-box"><div class="key-k">{esc(k)}</div><div class="key-v">{esc(v)}</div></div>'
            for k, v in (p.get("keys") or [])[:4]
        )

        # Feature cards
        features_html = "".join(
            f'<div class="feature-card"><div class="feature-num">HIGHLIGHT 0{i + 1}</div><h3>{esc(ft)}</h3><p>{esc(fd)}</p></div>'
            for i, (ft, fd) in enumerate(copy["features"])
        )

        # Grouped spec table
        grouped = group_specs(p.get("spec", []))
        spec_rows_html = ""
        for gname, rows in grouped:
            spec_rows_html += f'<tr><th class="group" colspan="2">{esc(gname)}</th></tr>'
            for k, v in rows:
                spec_rows_html += f'<tr><td class="k">{esc(k)}</td><td class="v">{esc(v)}</td></tr>'

        # Scenarios & FAQs
        scenarios = CAT_META[p["cat"]]["scenarios"]
        scenarios_html = "".join(
            f'<li><span class="scenario-dot" aria-hidden="true"></span><span>{esc(s)}</span></li>'
            for s in scenarios
        )
        faqs_html = "".join(
            f'<div class="faq-item"><h3 class="faq-q">{esc(q)}</h3><p class="faq-a">{esc(a)}</p></div>'
            for q, a in copy["faqs"]
        )

        # Scene gallery block if available
        scene_section = ""
        if scene_items:
            figs = "".join(
                f'<figure class="scene-fig"><img src="{prefix}img/{esc(src)}" alt="{esc(alt)}" loading="lazy">'
                f'<figcaption>{esc(alt)}</figcaption></figure>'
                for src, alt in scene_items
            )
            scene_section = f"""
  <section class="pd-section card card-pad">
    <h2>Application Gallery</h2>
    <p class="card-sub">Real-world deployment views for {esc(copy['h1'])}.</p>
    <div class="scene-grid">{figs}</div>
  </section>"""

        # Related products (same category first, then adjacent)
        same_cat = [(rp, rc, rs) for rp, rc, rs in enriched if rp["cat"] == p["cat"] and rp["id"] != p["id"]]
        other_cat = [(rp, rc, rs) for rp, rc, rs in enriched if rp["cat"] != p["cat"]]
        related = (same_cat + other_cat)[:4]
        related_html = "".join(render_product_card(rp, rc, rs, prefix) for rp, rc, rs in related)

        # JSON-LD structured data (Product + BreadcrumbList + FAQPage)
        additional_props = []
        for k, v in [(r[0].strip(), clean_val(r[2])) for r in p.get("spec", [])]:
            if k in {"Screen Size", "Panel Type", "Resolution", "Pixel Density", "Chipset", "System Memory", "Flash Memory", "OS", "Brightness", "Interactive Touch", "Communication", "Product Size (LxWxH)", "Weight", "LED Light bar", "Waterproof rating", "Operating Temperature", "Power Input", "Battery", "Battery Life", "VESA Mount"}:
                additional_props.append({"@type": "PropertyValue", "name": k, "value": v})

        product_ld = {
            "@context": "https://schema.org",
            "@type": "Product",
            "name": copy["h1"],
            "sku": p["id"],
            "mpn": p["id"],
            "brand": {"@type": "Brand", "name": BRAND},
            "manufacturer": {"@type": "Organization", "name": LEGAL_NAME, "url": COMPANY_HOME},
            "category": copy["cat_name"],
            "image": [f"{SITE_URL}/img/{g['src']}" for g in gallery[:4]],
            "description": copy["summary"],
            "url": canonical,
            "additionalProperty": additional_props,
            "offers": {
                "@type": "Offer",
                "url": canonical,
                "availability": "https://schema.org/InStock",
                "seller": {"@type": "Organization", "name": BRAND},
            },
        }
        breadcrumb_ld = {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE_URL}/"},
                {"@type": "ListItem", "position": 2, "name": "Products", "item": f"{SITE_URL}/products/"},
                {"@type": "ListItem", "position": 3, "name": copy["cat_name"], "item": f"{SITE_URL}/category/{CAT_META[p['cat']]['slug']}/"},
                {"@type": "ListItem", "position": 4, "name": copy["h1"], "item": canonical},
            ],
        }
        faq_ld = {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a},
                }
                for q, a in copy["faqs"]
            ],
        }

        body = f"""{render_header(prefix, 'products')}
<main class="container">
  <nav class="breadcrumb" aria-label="Breadcrumb">
    <a href="{prefix}index.html">Home</a>
    <span class="sep">/</span>
    <a href="{prefix}products/index.html">Products</a>
    <span class="sep">/</span>
    <a href="{prefix}category/{CAT_META[p['cat']]['slug']}/">{esc(copy['cat_name'])}</a>
    <span class="sep">/</span>
    <span class="curr">{esc(p['id'])}</span>
  </nav>

  <section class="pd-hero">
    <div class="pd-gallery">
      <div class="pd-stage" id="pd-stage">
        <img id="pd-main-img" src="{prefix}img/{esc(gallery[0]['src'])}" alt="{esc(gallery[0]['alt'])}">
      </div>
      {thumbs_html}
    </div>
    <div class="pd-info">
      <div class="pd-tags">
        <span class="tag-model">MODEL {esc(p['id'])}</span>
        <span class="tag-cat">{esc(copy['cat_name'])}</span>
      </div>
      <h1>{esc(copy['h1'])}</h1>
      <div class="geo-summary">
        <strong>Product Overview</strong>
        <p>{esc(copy['summary'])}</p>
      </div>
      <div class="key-grid">
        {key_boxes_html}
      </div>
      <div class="quote-box">
        <div class="quote-label">Request a Quote / OEM Customization</div>
        <div class="quote-btns">
          {render_quote_buttons(copy['h1'])}
        </div>
        <p class="quote-note">Direct factory response from {BRAND} ({LEGAL_NAME}) &middot; Catalogue Ref. p.{p['cp']}</p>
      </div>
    </div>
  </section>

  <section class="pd-section">
    <div class="feature-grid">
      {features_html}
    </div>
  </section>

  <section class="pd-section card">
    <div class="card-pad" style="padding-bottom:8px">
      <h2>Full Technical Specifications</h2>
      <p class="card-sub">Verified hardware parameters for {BRAND} model {esc(p['id'])} from the 2026 product specification sheet.</p>
    </div>
    <div class="spec-wrap">
      <table class="spec-table">
        <tbody>{spec_rows_html}</tbody>
      </table>
    </div>
  </section>
  {scene_section}
  <section class="pd-section two-col">
    <div class="card card-pad">
      <h2>Typical Applications</h2>
      <p class="card-sub">Recommended commercial environments for this model.</p>
      <ul class="scenario-list">{scenarios_html}</ul>
    </div>
    <div class="card card-pad">
      <h2>Frequently Asked Questions</h2>
      <p class="card-sub">Quick technical &amp; sourcing answers for buyers and integrators.</p>
      <div>{faqs_html}</div>
    </div>
  </section>

  <section class="pd-section">
    <div class="section-head">
      <div>
        <h2>Related Products</h2>
        <p>Explore similar screen sizes and commercial platforms in the {BRAND} lineup.</p>
      </div>
      <a class="btn btn-outline btn-sm" href="{prefix}products/index.html">View All {len(enriched)} Products &rarr;</a>
    </div>
    <div class="product-grid">{related_html}</div>
  </section>
</main>
{render_cta_band(copy['h1'])}
{render_footer(prefix, cats)}"""

        page_html = html_shell(
            title=copy["title"],
            description=copy["meta_desc"],
            canonical=canonical,
            prefix=prefix,
            body_html=body,
            og_image=f"{SITE_URL}/img/{p['main']}",
            og_type="product",
            json_ld_blocks=[product_ld, breadcrumb_ld, faq_ld],
        )
        (out_dir / "index.html").write_text(page_html, encoding="utf-8")

        # Append to llms-full.txt
        llms_full_lines.append(f"## {p['id']} — {copy['base_name']}")
        llms_full_lines.append(f"- URL: {canonical}")
        llms_full_lines.append(f"- Category: {copy['cat_name']}")
        llms_full_lines.append(f"- Summary: {copy['summary']}")
        for row in p.get("spec", []):
            val = clean_val(row[2])
            if val:
                llms_full_lines.append(f"- {row[0].strip()}: {val}")
        llms_full_lines.append("")

    # ---------- 2. Generate /products/index.html (Plan A Sidebar) ----------
    all_cards_html = "\n".join(render_product_card(p, copy, slug, "../") for p, copy, slug in enriched)
    catalog_sidebar = render_sidebar("../", cats, None, len(enriched))

    catalog_ld = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": f"Commercial Digital Signage & E-Paper Products | {BRAND}",
        "url": f"{SITE_URL}/products/",
        "description": f"Browse all {len(enriched)} {BRAND} commercial digital signage and e-paper models across {len(cats)} categories including meeting room displays, L-type kiosks, POS terminals, touchscreen monitors, and E Ink displays.",
        "mainEntity": {
            "@type": "ItemList",
            "numberOfItems": len(enriched),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": idx + 1,
                    "url": f"{SITE_URL}/products/{slug}/",
                    "name": copy["h1"],
                }
                for idx, (p, copy, slug) in enumerate(enriched)
            ],
        },
    }

    catalog_body = f"""{render_header("../", "products")}
<section class="page-hero">
  <div class="container">
    <h1>{BRAND} 2026 Product Catalog</h1>
    <p>Filter all {len(enriched)} commercial Android digital signage and E Ink e-paper models by category group, screen size, hardware features, or platform. Click any product for its standalone SEO-indexed specification page.</p>
  </div>
</section>
<main class="container section" style="padding-top:28px">
  <div class="catalog-layout">
    {catalog_sidebar}
    <div style="min-width:0">
      <div class="catalog-toolbar">
        <button type="button" class="mobile-filter-btn" id="mobile-filter-open">Filters &amp; Categories</button>
        <div class="results-bar">
          <span id="catalog-count">Showing {len(enriched)} of {len(enriched)} products</span>
        </div>
      </div>
      <div class="active-chips" id="active-chips"></div>
      <div class="product-grid" id="catalog-grid">
        {all_cards_html}
        <div class="empty-state" id="catalog-empty" style="display:none">
          No matching products found. Try clearing a filter or selecting &ldquo;All Products&rdquo; in the sidebar.
        </div>
      </div>
    </div>
  </div>
</main>
{render_cta_band("eellnet 2026 Digital Signage Lineup")}
{render_footer("../", cats)}"""

    catalog_html = html_shell(
        title=f"All Digital Signage & E-Paper Products ({len(enriched)} Models) | {BRAND}",
        description=f"Browse {len(enriched)} {BRAND} commercial digital signage and E Ink e-paper models across {len(cats)} categories: meeting room displays, interactive signage, L-type kiosks, POS terminals, e-paper signage, whiteboards, monitors, and notebooks.",
        canonical=f"{SITE_URL}/products/",
        prefix="../",
        body_html=catalog_body,
        og_image=f"{SITE_URL}/img/{products[0]['main']}",
        json_ld_blocks=[catalog_ld],
    )
    (ROOT / "products" / "index.html").write_text(catalog_html, encoding="utf-8")

    # ---------- 2b. Generate 13 Standalone Category Landing Pages (Plan C) ----------
    (ROOT / "category").mkdir(parents=True, exist_ok=True)
    for c in cats:
        cno = c["no"]
        cmeta = CAT_META[cno]
        cslug = cmeta["slug"]
        cname = normalize_cat_name(c["en"])
        c_dir = ROOT / "category" / cslug
        c_dir.mkdir(parents=True, exist_ok=True)
        c_prefix = "../../"
        c_canonical = f"{SITE_URL}/category/{cslug}/"
        sitemap_urls.append((c_canonical, "0.9", "weekly"))

        c_items = [(p, copy, slug) for p, copy, slug in enriched if p["cat"] == cno]
        c_cards = "\n".join(render_product_card(p, copy, slug, c_prefix) for p, copy, slug in c_items)
        c_sidebar = render_sidebar(c_prefix, cats, cno, len(enriched))

        all_sizes = sorted(
            {float(s) for p, _, _ in c_items for s in (p.get("sizes") or []) if re.match(r"^\d+(\.\d+)?$", str(s))}
        )
        size_range = (
            f'{str(all_sizes[0]).rstrip("0").rstrip(".")}"'
            if len(all_sizes) == 1
            else (
                f'{str(all_sizes[0]).rstrip("0").rstrip(".")}"–{str(all_sizes[-1]).rstrip("0").rstrip(".")}"'
                if all_sizes
                else ""
            )
        )
        chips_in_cat = sorted({
            cp for _, copy, _ in c_items
            for cp in copy["chip_short"].split("/")
            if cp.strip()
        })
        meta_tags = [f'<span class="chip">{len(c_items)} model{"s" if len(c_items) > 1 else ""}</span>']
        if size_range:
            meta_tags.append(f'<span class="chip">Sizes: {esc(size_range)}</span>')
        if chips_in_cat:
            meta_tags.append(f'<span class="chip">{" / ".join(esc(x.strip()) for x in chips_in_cat[:3])}</span>')

        c_scenarios_html = "".join(
            f'<li><span class="scenario-dot" aria-hidden="true"></span><span>{esc(s)}</span></li>'
            for s in cmeta["scenarios"]
        )

        c_ld = {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "name": f"{cname} | {BRAND}",
            "url": c_canonical,
            "description": cmeta["desc"],
            "mainEntity": {
                "@type": "ItemList",
                "numberOfItems": len(c_items),
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": idx + 1,
                        "url": f"{SITE_URL}/products/{slug}/",
                        "name": copy["h1"],
                    }
                    for idx, (p, copy, slug) in enumerate(c_items)
                ],
            },
        }
        c_bc_ld = {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE_URL}/"},
                {"@type": "ListItem", "position": 2, "name": "Products", "item": f"{SITE_URL}/products/"},
                {"@type": "ListItem", "position": 3, "name": cname, "item": c_canonical},
            ],
        }

        c_body = f"""{render_header(c_prefix, "products")}
<section class="page-hero">
  <div class="container">
    <nav class="breadcrumb" style="padding:0 0 10px" aria-label="Breadcrumb">
      <a href="{c_prefix}index.html">Home</a>
      <span class="sep">/</span>
      <a href="{c_prefix}products/index.html">Products</a>
      <span class="sep">/</span>
      <span class="curr">{esc(cname)}</span>
    </nav>
    <h1>{esc(cname)}</h1>
    <div class="cat-intro-box">{esc(cmeta["desc"])}</div>
    <div class="cat-intro-meta">{"".join(meta_tags)}</div>
  </div>
</section>
<main class="container section" style="padding-top:28px">
  <div class="catalog-layout">
    {c_sidebar}
    <div style="min-width:0">
      <div class="catalog-toolbar">
        <button type="button" class="mobile-filter-btn" id="mobile-filter-open">Filters &amp; Categories</button>
        <div class="results-bar">
          <span id="catalog-count">Showing {len(c_items)} of {len(c_items)} products</span>
        </div>
      </div>
      <div class="active-chips" id="active-chips"></div>
      <div class="product-grid" id="catalog-grid">
        {c_cards}
        <div class="empty-state" id="catalog-empty" style="display:none">
          No models in this category match the selected filters. Try clearing a filter or switching categories in the sidebar.
        </div>
      </div>
      <section class="pd-section card card-pad">
        <h2>Typical Applications for {esc(cmeta["short"])}</h2>
        <p class="card-sub">Common commercial deployments supported by the {BRAND} {esc(cname)} series.</p>
        <ul class="scenario-list">{c_scenarios_html}</ul>
      </section>
    </div>
  </div>
</main>
{render_cta_band(f"{BRAND} {cname}")}
{render_footer(c_prefix, cats)}"""

        c_html = html_shell(
            title=f"{cname} ({len(c_items)} Model{'s' if len(c_items) != 1 else ''}, {size_range}) | {BRAND}",
            description=cmeta["desc"],
            canonical=c_canonical,
            prefix=c_prefix,
            body_html=c_body,
            og_image=f"{SITE_URL}/img/{c_items[0][0]['main']}",
            json_ld_blocks=[c_ld, c_bc_ld],
        )
        (c_dir / "index.html").write_text(c_html, encoding="utf-8")

    # ---------- 3. Generate Root /index.html ----------
    cat_cards_html = ""
    for c in cats:
        cat_prods = [p for p in products if p["cat"] == c["no"]]
        rep = cat_prods[0]
        all_sizes = sorted(
            {float(s) for p in cat_prods for s in (p.get("sizes") or []) if re.match(r"^\d+(\.\d+)?$", str(s))}
        )
        size_range = (
            f'{str(all_sizes[0]).rstrip("0").rstrip(".")}"'
            if len(all_sizes) == 1
            else (
                f'{str(all_sizes[0]).rstrip("0").rstrip(".")}"–{str(all_sizes[-1]).rstrip("0").rstrip(".")}"'
                if all_sizes
                else ""
            )
        )
        cname = normalize_cat_name(c["en"])
        cslug = CAT_META[c["no"]]["slug"]
        cat_cards_html += f"""<a class="cat-card" href="category/{cslug}/">
  <div class="cat-thumb">
    <img src="img/{esc(rep['main'])}" alt="{esc(cname)} by {BRAND}" loading="lazy">
  </div>
  <div class="cat-body">
    <div class="cat-meta"><span>CATEGORY {c['no']:02d}</span><span>{c['n']} model{'s' if c['n'] > 1 else ''}</span></div>
    <h3>{esc(cname)}</h3>
    <div class="cat-sizes">Sizes: {esc(size_range)}</div>
  </div>
</a>"""

    featured_ids = ["08-04", "03-01", "07-04", "09-01", "02-01", "04-01", "11-01", "12-01"]
    featured_html = "".join(
        render_product_card(p, copy, slug, "")
        for fid in featured_ids
        for p, copy, slug in enriched
        if p["id"] == fid
    )

    org_ld = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": BRAND,
        "legalName": LEGAL_NAME,
        "url": f"{SITE_URL}/",
        "email": CONTACT_EMAIL,
        "telephone": PHONE_DISPLAY,
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Room 704, Building 14, Jingfa Manufacturing Area, Gushu Community, Xixiang Street, Bao'an District",
            "addressLocality": "Shenzhen",
            "addressRegion": "Guangdong",
            "postalCode": "518000",
            "addressCountry": "CN",
        },
        "sameAs": [COMPANY_HOME],
    }
    website_ld = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": f"{BRAND} Commercial Digital Signage Catalog",
        "url": f"{SITE_URL}/",
        "potentialAction": {
            "@type": "SearchAction",
            "target": f"{SITE_URL}/products/?q={{search_term_string}}",
            "query-input": "required name=search_term_string",
        },
    }

    home_links = quote_links("eellnet 2026 Commercial Digital Signage")
    home_body = f"""{render_header("", "home")}
<section class="hero">
  <div class="container hero-grid">
    <div>
      <span class="eyebrow">2026 Commercial Display Lineup &middot; {LEGAL_NAME}</span>
      <h1>Commercial Interactive Digital Signage Built for OEM &amp; Global Rollout</h1>
      <p>Discover {len(enriched)} production-ready Android displays, meeting room scheduling panels with RGB LED bars, L-type desktop kiosks, POS terminals, touchscreen monitors, and E Ink e-paper displays — each with its own dedicated specification page.</p>
      <div class="hero-actions">
        <a class="btn btn-primary" style="background:#fff;color:var(--blue)" href="products/index.html">Browse All {len(enriched)} Products &rarr;</a>
        <a class="btn btn-wa" href="{esc(home_links['whatsapp'])}" target="_blank" rel="noopener">{ICON_WA}<span>WhatsApp Quote</span></a>
        <a class="btn btn-ghost-light" href="catalogue-book.html">Open Flipbook Catalogue</a>
      </div>
    </div>
    <div class="hero-stats">
      <div class="stat-card"><div class="stat-num">{len(enriched)}</div><div class="stat-label">Standalone Product Pages</div></div>
      <div class="stat-card"><div class="stat-num">{len(cats)}</div><div class="stat-label">Commercial Categories</div></div>
      <div class="stat-card"><div class="stat-num">8&quot;–55&quot;</div><div class="stat-label">LCD &amp; E Ink Size Range</div></div>
      <div class="stat-card"><div class="stat-num">Android</div><div class="stat-label">Rockchip &amp; E Ink Platforms</div></div>
    </div>
  </div>
</section>

<main class="container">
  <section class="section">
    <div class="section-head">
      <div>
        <h2>Browse by Product Category</h2>
        <p>Select any category to filter the full {BRAND} 2026 catalog.</p>
      </div>
      <a class="btn btn-outline btn-sm" href="products/index.html">Open Full Catalog &rarr;</a>
    </div>
    <div class="cat-grid">{cat_cards_html}</div>
  </section>

  <section class="section" style="padding-top:12px">
    <div class="section-head">
      <div>
        <h2>Featured Models</h2>
        <p>High-demand commercial displays across meeting rooms, retail, hospitality, smart home, and healthcare.</p>
      </div>
      <a class="btn btn-outline btn-sm" href="products/index.html">See All {len(enriched)} Models &rarr;</a>
    </div>
    <div class="product-grid">{featured_html}</div>
  </section>

  <section class="section" style="padding-top:12px">
    <div class="section-head">
      <div>
        <h2>Engineering Field Guides</h2>
        <p>Practical B2B hardware selection guides on brightness (nits), commercial vs. consumer panels, Android 4K players, and factory vetting.</p>
      </div>
      <a class="btn btn-outline btn-sm" href="guides/index.html">View All {len(GUIDES)} Guides &rarr;</a>
    </div>
    <div class="guide-grid">{"".join(f'''<article class="guide-card">
      <a href="guides/{g['slug']}/"><img src="{g['image']}" alt="{esc(g['image_alt'])}" loading="lazy"></a>
      <div class="guide-card-body">
        <span class="guide-tag">{esc(g['tag'])}</span>
        <h3><a href="guides/{g['slug']}/">{esc(g['title'])}</a></h3>
        <p>{esc(g['short_desc'])}</p>
      </div>
    </article>''' for g in GUIDES[:3])}</div>
  </section>

  <section class="section" style="padding-top:12px">
    <div class="feature-grid">
      <div class="feature-card">
        <div class="feature-num">OEM / ODM</div>
        <h3>Factory-Direct Customization</h3>
        <p>Shenzhen GZY Technology supports custom logo silk-screening, enclosure colors, preloaded APK/OS images, PoE, NFC/RFID, and camera configurations for volume projects.</p>
      </div>
      <div class="feature-card">
        <div class="feature-num">HARDWARE</div>
        <h3>Modern Rockchip Platforms</h3>
        <p>Standardized across RK3568, RK3576S, RK3588S2, and MT8781 platforms running Android 11 to Android 16, simplifying multi-size software deployment.</p>
      </div>
      <div class="feature-card">
        <div class="feature-num">SUPPORT</div>
        <h3>Direct Quote &amp; Global Shipping</h3>
        <p>Contact {BRAND} directly via Email ({CONTACT_EMAIL}), WhatsApp ({PHONE_DISPLAY}), or our official website for pricing, sample requests, and lead times.</p>
      </div>
    </div>
  </section>
</main>
{render_cta_band("eellnet 2026 Digital Signage Catalog")}
{render_footer("", cats)}"""

    home_html = html_shell(
        title=f"{BRAND} Commercial Digital Signage & E-Paper | {len(enriched)} Displays & Kiosks",
        description=f"{BRAND} ({LEGAL_NAME}) 2026 catalog: {len(enriched)} commercial Android digital signage and E Ink e-paper models across {len(cats)} categories with dedicated specs.",
        canonical=f"{SITE_URL}/",
        prefix="",
        body_html=home_body,
        og_image=f"{SITE_URL}/img/08-04-p1.jpg",
        json_ld_blocks=[org_ld, website_ld],
    )
    (ROOT / "index.html").write_text(home_html, encoding="utf-8")

    # ---------- 3.5. Generate Engineering Field Guides (/guides/ and /guides/<slug>/) ----------
    guides_dir = ROOT / "guides"
    guides_dir.mkdir(parents=True, exist_ok=True)

    guide_cards_all = "".join(
        f"""<article class="guide-card">
      <a href="{g['slug']}/"><img src="../{g['image']}" alt="{esc(g['image_alt'])}" loading="lazy"></a>
      <div class="guide-card-body">
        <span class="guide-tag">{esc(g['tag'])}</span>
        <h3><a href="{g['slug']}/">{esc(g['title'])}</a></h3>
        <p>{esc(g['short_desc'])}</p>
      </div>
    </article>"""
        for g in GUIDES
    )
    guides_index_body = f"""{render_header("../", "guides")}
<main class="container">
  <section class="section">
    <div class="section-head">
      <div>
        <span class="eyebrow" style="color:var(--blue);font-size:12px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase">B2B Hardware Knowledge Base</span>
        <h1 style="margin:6px 0 8px">Digital Signage Engineering Field Guides</h1>
        <p>Vendor-practical hardware guides answering real commercial display, brightness, Android player, and overseas sourcing questions.</p>
      </div>
    </div>
    <div class="guide-grid">{guide_cards_all}</div>
  </section>
</main>
{render_cta_band("eellnet Digital Signage Engineering Guides")}
{render_footer("../", cats)}"""

    (guides_dir / "index.html").write_text(
        html_shell(
            title=f"Digital Signage Engineering Field Guides | {BRAND}",
            description="Practical B2B commercial digital signage hardware guides: nits brightness, consumer TV vs commercial displays, Android 4K players, factory vetting, and vertical specs.",
            canonical=f"{SITE_URL}/guides/",
            prefix="../",
            body_html=guides_index_body,
            og_image=f"{SITE_URL}/img/guides/nits-guide.png",
        ),
        encoding="utf-8",
    )
    sitemap_urls.append((f"{SITE_URL}/guides/", "0.85", "weekly"))
    llms_lines.append("")
    llms_lines.append(f"## Engineering Field Guides ({len(GUIDES)} Guides) — {SITE_URL}/guides/")

    enriched_by_slug = {slug: (p, copy, slug) for p, copy, slug in enriched}
    for g in GUIDES:
        gdir = guides_dir / g["slug"]
        gdir.mkdir(parents=True, exist_ok=True)
        gurl = f"{SITE_URL}/guides/{g['slug']}/"
        sitemap_urls.append((gurl, "0.80", "monthly"))
        llms_lines.append(f"- [{g['title']}]({gurl}) — {g['short_desc']}")

        faq_html = "".join(
            f'<div class="guide-faq"><h3>{esc(q)}</h3><p>{esc(a)}</p></div>'
            for q, a in g["faqs"]
        )
        related_cards = []
        for pslug, plabel in g["related_products"]:
            item = enriched_by_slug.get(pslug)
            if item:
                rp, rcopy, rslug = item
                related_cards.append(render_product_card(rp, rcopy, rslug, "../../"))
            else:
                related_cards.append(f'<a href="../../products/{pslug}/">{esc(plabel)} &rarr;</a>')
        related_html = "".join(related_cards)
        faq_ld = {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in g["faqs"]
            ],
        }
        article_ld = {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": g["title"],
            "description": g["short_desc"],
            "image": f"{SITE_URL}/{g['image']}",
            "dateModified": TODAY,
            "author": {"@type": "Organization", "name": f"{BRAND} ({LEGAL_NAME})"},
            "publisher": {"@type": "Organization", "name": BRAND, "url": f"{SITE_URL}/"},
        }
        gbody = f"""{render_header("../../", "guides")}
<main class="container">
  <article class="guide-article">
    <div class="guide-meta"><a href="../index.html">&larr; All Engineering Guides</a><span>&middot;</span><span>{esc(g['tag'])}</span><span>&middot;</span><span>{esc(g['reading_time'])}</span><span>&middot;</span><span>Updated {TODAY}</span></div>
    <h1>{esc(g['title'])}</h1>
    <figure class="guide-hero-fig"><img src="../../{g['image']}" alt="{esc(g['image_alt'])}"></figure>
    {g['body_html']}
    <h2>Recommended {BRAND} Hardware Models</h2>
    <div class="guide-product-grid">{related_html}</div>
    <h2>Frequently Asked Questions</h2>
    {faq_html}
  </article>
</main>
{render_cta_band(g['title'])}
{render_footer("../../", cats)}"""

        (gdir / "index.html").write_text(
            html_shell(
                title=f"{g['title']} | {BRAND}",
                description=g["short_desc"],
                canonical=gurl,
                prefix="../../",
                body_html=gbody,
                og_image=f"{SITE_URL}/{g['image']}",
                og_type="article",
                json_ld_blocks=[article_ld, faq_ld],
            ),
            encoding="utf-8",
        )

    # ---------- 4. Generate sitemap.xml, robots.txt, llms.txt, llms-full.txt ----------
    sitemap_entries = "\n".join(
        f"  <url>\n    <loc>{esc(u)}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <changefreq>{freq}</changefreq>\n    <priority>{prio}</priority>\n  </url>"
        for u, prio, freq in sitemap_urls
    )
    sitemap_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{sitemap_entries}\n"
        "</urlset>\n"
    )
    (ROOT / "sitemap.xml").write_text(sitemap_xml, encoding="utf-8")

    robots_txt = (
        "User-agent: *\n"
        "Allow: /\n\n"
        "User-agent: GPTBot\nAllow: /\n\n"
        "User-agent: OAI-SearchBot\nAllow: /\n\n"
        "User-agent: PerplexityBot\nAllow: /\n\n"
        "User-agent: ClaudeBot\nAllow: /\n\n"
        f"Sitemap: {SITE_URL}/sitemap.xml\n"
    )
    (ROOT / "robots.txt").write_text(robots_txt, encoding="utf-8")

    (ROOT / "llms.txt").write_text("\n".join(llms_lines) + "\n", encoding="utf-8")
    (ROOT / "llms-full.txt").write_text("\n".join(llms_full_lines) + "\n", encoding="utf-8")

    print(f"Generated successfully: 1 home + 1 catalog + {len(enriched)} product pages + sitemap.xml + robots.txt + llms.txt + llms-full.txt")


if __name__ == "__main__":
    main()
