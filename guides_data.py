"""Engineering Field Guides integrated into eellnet 2026 Commercial Digital Signage Catalog."""

GUIDES = [
    {
        "slug": "commercial-display-nits",
        "tag": "Brightness & Optics",
        "title": "How Many Nits Do Commercial Digital Signage Displays Actually Need?",
        "short_desc": "Match 250–3,000+ nits to indoor, retail, window-facing, and outdoor lighting — plus why high-Tni panels and anti-glare haze matter just as much as raw brightness.",
        "image": "img/guides/nits-guide.png",
        "image_alt": "Commercial Display Brightness Nits Selection Chart by Environment",
        "reading_time": "4 min read",
        "related_products": [
            ("06-04-32-ultra-narrow-bezel-intelligent-digital-signage", '32" Ultra-Narrow Bezel Intelligent Digital Signage (FHD/4K)'),
            ("07-15-43-55-interactive-digital-signage", '43" / 55" Interactive Digital Signage (RK3568 / RK3576S)'),
            ("08-04-10-95-meeting-room-interactive-digital-signage-led", '10.95" Meeting Room Signage with RGB LED Light Bar'),
        ],
        "faqs": [
            (
                "How many nits are enough for indoor commercial digital signage?",
                "250 to 350 nits is sufficient for offices, reception counters, clinics, and controlled indoor lighting. Bright retail stores, QSR menu boards, and shopping mall concourses perform best at 450 to 700 nits with an anti-glare matte coating.",
            ),
            (
                "How many nits are needed for window-facing storefront displays?",
                "Window-facing displays placed behind storefront glass require 1,500 to 2,500 nits to overcome daytime street reflections, combined with a high-Tni (110°C) liquid crystal panel to prevent solar blackening.",
            ),
            (
                "Why shouldn't I buy a window-facing display based on nits alone?",
                "Standard 70°C LCD panels develop dark isotropic black spots behind sunlit glass regardless of brightness. Anti-glare haze, high-Tni (110°C) liquid crystal, active thermal dissipation, and ambient auto-dimming are equally critical.",
            ),
        ],
        "body_html": """
<p>Choosing display brightness (measured in <strong>nits</strong>, or candelas per square meter <code>cd/m²</code>) is one of the most frequent decisions in commercial digital signage rollouts—and one of the easiest ways to either ship unreadable screens or overspend by 40%+ on brightness you never use.</p>

<div class="guide-callout">
  <strong>Quick Answer:</strong> Use <strong>250–350 nits</strong> for controlled indoor counters/offices, <strong>450–700 nits</strong> for bright retail &amp; QSR menu boards, <strong>1,500–2,500 nits</strong> (with 110°C high-Tni panels) behind storefront glass, and <strong>3,000+ nits</strong> for direct-sunlight outdoor totems.
</div>

<h2>Brightness Reference Table by Environment</h2>
<div class="guide-table-wrap">
  <table class="guide-table">
    <thead><tr><th>Tier</th><th>Recommended Nits</th><th>Typical Environment</th><th>Key Hardware Requirements</th></tr></thead>
    <tbody>
      <tr><td><strong>1. Standard Indoor</strong></td><td>250 – 350 nits</td><td>Reception counters, clinics, offices, meeting rooms, desktop displays</td><td>IPS wide viewing angle, 10-point capacitive touch, optional PoE</td></tr>
      <tr><td><strong>2. Bright Indoor</strong></td><td>450 – 700 nits</td><td>Retail stores, QSR menu boards, shopping mall concourses, bright lobbies</td><td>Anti-glare matte haze (25%+), 16/7–24/7 duty cycle rating</td></tr>
      <tr><td><strong>3. Window-Facing</strong></td><td>1,500 – 2,500 nits</td><td>Storefront displays mounted directly behind exterior glass</td><td><strong>High-Tni (110°C) panel</strong>, high-airflow chassis, auto-brightness sensor</td></tr>
      <tr><td><strong>4. Full Outdoor</strong></td><td>3,000+ nits</td><td>Unshaded outdoor kiosks, drive-thru boards, transit hubs</td><td>IP65+ weatherproof enclosure, active cooling/heating, vandal glass</td></tr>
    </tbody>
  </table>
</div>

<h2>Why Nits Alone Are Not Enough</h2>
<ol>
  <li><strong>Anti-Glare Haze Beats Raw Brightness Indoors:</strong> A 500-nit glossy screen facing overhead LED spotlights acts like a mirror. A 350–450 nit commercial IPS display with anti-glare matte coating is often significantly easier to read while using less power.</li>
  <li><strong>High-Tni Liquid Crystal Prevents Window Blackening:</strong> Behind sunlit storefront glass, internal glass-surface temperatures easily exceed 70–85°C. Standard indoor LCD panels turn black (isotropic failure) even if their backlight is bright. Always specify <strong>110°C high-Tni</strong> panels for window-facing deployments.</li>
  <li><strong>Ambient Light Sensors Extend Backlight Life:</strong> Running a 2,500-nit screen at 100% brightness at night blinds pedestrians, wastes power, and shortens LED backlight lifespan. Automatic ambient dimming keeps readability balanced 24/7.</li>
</ol>
""",
    },
    {
        "slug": "consumer-tv-vs-commercial-display",
        "tag": "Hardware Selection",
        "title": "Consumer TV vs. Commercial Digital Signage Panel: When Is Each Worth It?",
        "short_desc": "Engineering breakdown of 16/7–24/7 duty cycles, portrait mounting thermal risks, power-cut auto-recovery, and total cost of ownership.",
        "image": "img/guides/tv-vs-commercial.png",
        "image_alt": "Consumer TV vs Commercial Digital Signage Comparison Table",
        "reading_time": "4 min read",
        "related_products": [
            ("05-03-32-digital-signage", '32" Commercial Digital Signage (FHD / 4K Optional)'),
            ("07-04-32-interactive-digital-signage", '32" Interactive Digital Signage (RK3576S / RK3588S2)'),
            ("04-01-15-6-21-5-23-8-kitchen-digital-signage", '15.6"–23.8" IP65 Waterproof Kitchen Digital Signage'),
        ],
        "faqs": [
            (
                "Can I use a regular consumer TV for digital signage?",
                "A consumer TV can work temporarily for a single low-budget indoor screen running under 8 hours a day in landscape mode. However, commercial use voids consumer TV warranties, and portrait mounting or 16/7–24/7 operation rapidly degrades backlights and power boards.",
            ),
            (
                "What happens to a consumer TV vs commercial signage screen after a power outage?",
                "Consumer TVs usually remain in standby or boot to a Smart TV ad home screen requiring someone with a remote to switch inputs. Commercial digital signage displays automatically power on, select the right input, and auto-launch the signage app.",
            ),
        ],
        "body_html": """
<p>Many small venues start by hanging an inexpensive retail TV on the wall. Sometimes that works for a short pilot—other times it turns into the most expensive "cheap" hardware decision a business makes once staff have to grab a remote every morning or replace yellowed panels within 12 months.</p>

<h2>When a Consumer TV Is Acceptable</h2>
<ul>
  <li>Single-location indoor lobby or waiting room running <strong>under 6–8 hours/day</strong>.</li>
  <li><strong>Landscape orientation only</strong>, away from bright overhead spotlights or windows.</li>
  <li>Staff are physically present and don't mind manually turning the TV on after power cuts or Smart TV firmware popups.</li>
</ul>

<h2>When Commercial Digital Signage Pays for Itself Immediately</h2>
<ul>
  <li><strong>16/7 or 24/7 Operation:</strong> Commercial displays use industrial-grade capacitors, stronger cooling paths, and higher-rated backlights built for continuous static menus and schedules.</li>
  <li><strong>Portrait (Vertical) Mounting:</strong> Consumer TVs vent heat out the top edge in landscape mode; rotating them 90° traps heat along one side, causing uneven yellowing (mura) and premature failure.</li>
  <li><strong>Boring Power-Cut Recovery:</strong> Commercial displays support hardware auto-power-on and auto-boot directly into your signage app or HDMI input with zero manual intervention.</li>
  <li><strong>Public Lockout &amp; Remote Control:</strong> Physical button lockout prevents customers from changing volume/inputs, while RS232, LAN, PoE, or Android MDM enables remote reboot and health checks.</li>
</ul>

<div class="guide-callout">
  <strong>Hidden Cost Check:</strong> One truck roll or technician visit to fix a frozen or powered-off retail TV often costs more than the entire price difference between a consumer TV and a purpose-built commercial display.
</div>
""",
    },
    {
        "slug": "vet-overseas-signage-factory",
        "tag": "B2B Sourcing",
        "title": "How to Vet an Overseas Digital Signage Manufacturer (6-Point Checklist)",
        "short_desc": "From 1-unit sample validation and LCD panel datasheets to 24–48h burn-in stress tests, verifiable CE/FCC reports, and firmware watchdog checks.",
        "image": "img/guides/vet-supplier.png",
        "image_alt": "6 Checks Before Ordering From an Overseas Digital Signage Factory",
        "reading_time": "5 min read",
        "related_products": [
            ("03-01-15-6-21-5-23-8-27-32-commercial-all-in-one-cash-register", '15.6"–32" Commercial All-in-One Cash Register & Kiosk'),
            ("09-01-15-6-l-type-interactive-digital-signage", '15.6" L-Type Interactive Digital Signage with Battery'),
            ("02-01-10-95-android-commercial-tablet", '10.95" Android Commercial Tablet with 8000mAh Battery'),
        ],
        "faqs": [
            (
                "How should I vet an overseas digital signage hardware supplier?",
                "Always order a 1-unit paid sample first, request the exact LCD panel datasheet (model, nits, Tni rating), verify 24–48 hour pre-shipment burn-in aging tests, inspect verifiable CE/FCC/RoHS test reports, test firmware auto-boot/watchdog behavior with your CMS, and confirm drop-tested export packaging.",
            ),
        ],
        "body_html": """
<p>Sourcing commercial displays, Android tablets, or interactive kiosks directly from Shenzhen manufacturers can cut hardware costs by 30–50% while unlocking OEM/ODM customization—provided you separate true engineering factories from trading middlemen.</p>

<h2>The 6-Point Factory Vetting Checklist</h2>
<ol>
  <li><strong>Insist on a 1-Unit Sample First:</strong> Reputable B2B manufacturers allow 1-unit paid sample orders. Run your exact CMS APK, test touch latency, measure real brightness with a lux meter, and check Wi-Fi/PoE stability for 72 hours.</li>
  <li><strong>Verify Exact LCD Panel Grade &amp; Model:</strong> Ask for the panel part number (e.g., BOE, LG, AUO), A-grade dead-pixel policy, viewing angles (IPS 178°/178°), and high-Tni (110°C) rating if the unit faces sunlight.</li>
  <li><strong>Confirm 24–48h Pre-Shipment Burn-In Stress Testing:</strong> Power boards and backlight drivers typically fail either in the first 48 hours or after years of use. Ask for aging-room photos or QC burn-in logs for your batch.</li>
  <li><strong>Check Verifiable CE / FCC / RoHS / LVD Reports:</strong> Ensure certificates cover the actual power adapter and wireless module inside your model—critical for smooth customs clearance in the US, UK, and EU.</li>
  <li><strong>Audit Firmware &amp; Watchdog Features:</strong> Confirm auto-power-on after outage, scheduled on/off timers, hidden navigation bar (kiosk mode), hardware watchdog auto-reboot, and root/silent-install permissions if your MDM requires them.</li>
  <li><strong>Inspect Export Packaging &amp; Spare Parts Support:</strong> Verify corner-protected EPE foam + reinforced carton/wooden crating for air or LCL freight, a clear 1-year warranty, and spare power/mainboard availability for multi-year rollouts.</li>
</ol>
""",
    },
    {
        "slug": "android-signage-os-and-true-4k",
        "tag": "Players & Firmware",
        "title": 'Android 9 vs. Android 14 & The "Fake 4K" Signage Player Trap',
        "short_desc": "Why newer Android builds sometimes break signage CMS apps, and how to verify true 4K UI/video output across RK3568, RK3576S, and RK3588S2 players.",
        "image": "img/guides/android-4k.png",
        "image_alt": "Android 9 vs Android 14 and True 4K Output on Signage Players",
        "reading_time": "4 min read",
        "related_products": [
            ("07-04-32-interactive-digital-signage", '32" Interactive Digital Signage (FHD / 4K, RK3588S2)'),
            ("06-04-32-ultra-narrow-bezel-intelligent-digital-signage", '32" Ultra-Narrow Bezel 4K Signage (RK3576S / RK3588S2)'),
            ("04-02-15-6-21-5-23-8-kitchen-digital-signage", '15.6"–23.8" Kitchen Digital Signage (RK3588S2)'),
        ],
        "faqs": [
            (
                "Why does Android 9 or 11 sometimes work better than Android 14 for digital signage?",
                "Android 13 and 14 enforce stricter scoped storage, overlay permissions, and background process limits that can break older signage CMS watchdogs and silent APK updates unless the firmware is customized by the hardware vendor.",
            ),
            (
                "How can I tell if an Android signage player delivers true 4K?",
                "Check both hardware video decoding and the native Android UI framebuffer resolution. Many budget boxes decode 4K video but upscale a 1080p UI framebuffer, making HTML5 dashboards and menu text blurry. High-end RK3588 / RK3588S2 hardware supports crisp native 4K UI and multi-zone playback.",
            ),
        ],
        "body_html": """
<p>In consumer smartphones, newer Android versions are almost always better. In commercial digital signage, chasing the highest Android version number without testing your CMS APK—or trusting a "4K Supported" sticker on a budget box—frequently leads to black screens, killed watchdogs, or blurry menus.</p>

<h2>Android 9/11 vs. Android 12–14: How to Choose</h2>
<div class="guide-table-wrap">
  <table class="guide-table">
    <thead><tr><th>Factor</th><th>Android 9 / 11 (Industrial Build)</th><th>Android 12 – 14+ (Modern Build)</th></tr></thead>
    <tbody>
      <tr><td><strong>Legacy CMS APKs</strong></td><td>Highest plug-and-play compatibility with older signage apps</td><td>May require CMS updates for scoped storage &amp; boot receivers</td></tr>
      <tr><td><strong>Modern Web / HTML5</strong></td><td>Older System WebView unless manually updated</td><td>Latest Chromium WebView for Grafana, PowerBI &amp; interactive web apps</td></tr>
      <tr><td><strong>Enterprise IT Security</strong></td><td>Best kept on isolated VLANs / offline LAN</td><td>Preferred for WPA3-Enterprise, TLS updates &amp; corporate security audits</td></tr>
    </tbody>
  </table>
</div>

<h2>Spotting the "Fake 4K" Trap</h2>
<ul>
  <li><strong>4K Video Decode ≠ 4K UI:</strong> Many budget media players decode 4K H.265 video in hardware while rendering the Android UI and browser layer at <code>1920×1080</code> upscaled. Menu prices and small dashboard text look noticeably soft on 32"–55" displays.</li>
  <li><strong>Match SoC to Workload:</strong> Entry <strong>RK3568</strong> works well for single-zone FHD signage and meeting room panels; modern multi-zone HTML5, 4K interactive kiosks, or split-screen dashboards perform best on <strong>RK3576S</strong> or flagship <strong>RK3588S2</strong> platforms.</li>
</ul>
""",
    },
    {
        "slug": "industry-deployment-spec-matrix",
        "tag": "Vertical Blueprints",
        "title": "Commercial Display Spec Matrix: Retail, QSR, Hotels & Healthcare",
        "short_desc": "Recommended screen sizes, nits tiers, PoE/touch features, and mounting rules for retail counters, QSR menu boards, hotel lobbies, and hospitals.",
        "image": "img/guides/industry-matrix.png",
        "image_alt": "Commercial Digital Signage Spec Matrix for Retail, QSR, Hotels and Healthcare",
        "reading_time": "4 min read",
        "related_products": [
            ("09-08-10-95-l-type-interactive-digital-signage", '10.95" L-Type Interactive Digital Signage (RK3576S)'),
            ("12-01-10-1-13-3-15-6-medical-interactive-digital-signage", '10.1"–15.6" Medical Interactive Digital Signage with PoE'),
            ("11-01-10-1-15-6-smart-home-control-panel", '10.1" / 15.6" Smart Control Panel with RGB LED Bar & PoE'),
        ],
        "faqs": [
            (
                "What size and brightness screens are best for hotel lobbies and check-in counters?",
                "10.95-inch L-shaped Android desktop tablets (280–300 nits, PoE) are ideal for reception check-in counters, paired with 27-inch to 43-inch wall-mounted displays (300–450 nits) for lobby directories and welcome screens.",
            ),
            (
                "What specs matter most for hospital and clinic digital signage?",
                "Hospitals prioritize fanless silent operation, Power over Ethernet (PoE) single-cable installation, matte low-glare IPS panels (250–400 nits), easy-to-sanitize glass bezels, and support for enterprise Wi-Fi (WPA3) or offline LAN playback.",
            ),
        ],
        "body_html": """
<p>Every commercial venue has distinct lighting, cabling, and durability constraints. Use this quick specification matrix to shortlist the right hardware before requesting factory quotes.</p>

<h2>Vertical Hardware Recommendations</h2>
<ul>
  <li><strong>Retail &amp; Brand Showrooms:</strong> Pair 10.95"–15.6" counter displays (L-type desktop signage) for product comparisons with 27"–55" wall-mounted interactive kiosks. Specify anti-glare glass and 10-point capacitive touch.</li>
  <li><strong>QSR &amp; Digital Menu Boards:</strong> Choose 450–700 nit 16/7–24/7 commercial displays, IP65 front-waterproof kitchen displays (KDS) for back-of-house stations, and portrait self-ordering terminals (15.6"–32").</li>
  <li><strong>Hotels &amp; Hospitality:</strong> Use sleek PoE-powered L-shaped desktop tablets for clean reception desks with zero visible power bricks, and meeting room panels with RGB LED status bars outside conference rooms.</li>
  <li><strong>Healthcare &amp; Clinics:</strong> Prioritize silent fanless enclosures, PoE room-scheduling tablets outside exam rooms, matte low-glare IPS panels, and LAN/offline playback support for strict clinical networks.</li>
</ul>
""",
    },
]
