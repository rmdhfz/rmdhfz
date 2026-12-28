"""Generate the profile README graphics (dark + light) into ./assets.

Edit the data below when the CV changes, then run:  python scripts/build_assets.py
Standard library only.
"""
import math
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
W = 1000
THEMES = {
    "dark": dict(ink="#F0F6FC", ink2="#C9D1D9", muted="#9198A1", rule="#30363D", panel="#151B23",
                 track="#21262D", accent="#58A6FF", soft="#132A45", g=["#58A6FF", "#D1D5DB", "#A1A7B0", "#7D848E", "#626973", "#4B525C"]),
    "light": dict(ink="#0D1117", ink2="#30363D", muted="#59636E", rule="#D1D9E0", panel="#F6F8FA",
                  track="#E6EAEF", accent="#1D5FD6", soft="#E3EEFF", g=["#1D5FD6", "#30363D", "#59636E", "#7D8590", "#9AA2AC", "#B4BBC4"]),
}
SANS = "Inter,-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"


def text(x, y, s, fill, size=13, weight=400, anchor="start", mono=False, extra=""):
    return (f'<text x="{x:g}" y="{y:g}" fill="{fill}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" font-family="{MONO if mono else SANS}" {extra}>{escape(s)}</text>')


def line(x1, y1, x2, y2, stroke, w=1, extra=""):
    return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{stroke}" stroke-width="{w}" {extra}/>'


def rect(x, y, w, h, fill, stroke="none", r=8, sw=1.2, extra=""):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def heading(t, title, note):
    return [text(0, 30, title, t["ink"], 25, 800, extra='letter-spacing="-0.4"'),
            text(W, 28, note, t["accent"], 12.5, 600, "end", True), line(0, 46, W, 46, t["rule"])]


def svg(h, title, body):
    css = ("@keyframes flow{to{stroke-dashoffset:-24}}@keyframes pulse{50%{opacity:.35}}"
           ".flow{stroke-dasharray:6 6;animation:flow 1.6s linear infinite}.pulse{animation:pulse 3.2s ease-in-out infinite}"
           "@media(prefers-reduced-motion:reduce){.flow,.pulse{animation:none}}")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img">'
            f'<title>{escape(title)}</title><style>{css}</style>\n' + "\n".join(body) + "\n</svg>\n")


# ------------------------------------------------------------------ hero
def hero(t):
    b = [f'<circle cx="5" cy="17" r="4.5" fill="{t["accent"]}" class="pulse"/>',
         text(18, 21, "BACKEND · INFRASTRUCTURE · SYSTEM SECURITY", t["muted"], 12.5, 600, mono=True),
         line(0, 38, 610, 38, t["rule"]),
         text(-2, 100, "Hafiz Ramadhan", t["ink"], 54, 800, extra='letter-spacing="-1.4"'),
         text(0, 134, "I build systems for internet providers, data centers,", t["ink2"], 18, 600),
         text(0, 158, "and ports, while leading a team of developers.", t["ink2"], 18, 600),
         text(0, 188, "IT Development Team Lead · INET · Bogor, Indonesia", t["muted"], 13, mono=True),
         line(0, 212, 610, 212, t["rule"])]
    for i, (n, l) in enumerate([("8+ yrs", "experience"), ("~50,000", "Dukodu customers"), ("6", "people on my team"), ("6", "certifications")]):
        x = [0, 142, 320, 480][i]
        b += [text(x, 252, n, t["accent"] if i == 0 else t["ink"], 27, 800), text(x, 274, l, t["muted"], 12.5, mono=True)]
        if i:
            b.append(line(x - 18, 228, x - 18, 278, t["rule"]))
    # One ACS server, six CPE vendors
    cx, cy, R = 815, 148, 106
    b += [f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{t["rule"]}"/>',
          f'<circle cx="{cx}" cy="{cy}" r="{R - 38}" fill="none" stroke="{t["rule"]}" stroke-dasharray="3 5"/>']
    for i, v in enumerate(["ZTE", "Huawei", "Nokia", "C-Data", "Optictimes", "Fiberhome"]):
        a = math.radians(-90 + 60 * i)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        b += [line(cx, cy, x, y, t["accent"], 1.8, 'class="flow"'), rect(x - 43, y - 15, 86, 30, t["panel"], t["rule"], 15),
              text(x, y + 4.5, v, t["ink"], 12.5, 600, "middle")]
    b += [f'<circle cx="{cx}" cy="{cy}" r="37" fill="{t["soft"]}" stroke="{t["accent"]}" stroke-width="2"/>',
          text(cx, cy + 1, "ACS", t["accent"], 18, 800, "middle"), text(cx, cy + 16, "TR-069", t["ink2"], 11, 600, "middle", True),
          text(cx, 294, "one server, six device vendors", t["muted"], 12, 400, "middle", True)]
    return svg(306, "Hafiz Ramadhan, IT Development Team Lead", b)


# ------------------------------------------------------------------ career
ROLES = [(2018 + 8 / 12, "Software Engineer", "Sep 2018", ["Internal systems,", "payment gateways"]),
         (2021 + 3 / 12, "Senior Software Eng.", "Apr 2021", ["Built and launched", "Dukodu (FTTH)"]),
         (2022 + 2 / 12, "Lead Software Eng.", "Mar 2022", ["Coding standards,", "CI/CD pipelines"]),
         (2023 + 1 / 12, "IT Supervisor", "Feb 2023", ["Servers, networks,", "mentoring"]),
         (2025 + 7 / 12, "IT Dev. Manager", "Aug 2025", ["Scaling, database", "replication, WAF"]),
         (2026 + 7 / 12, "IT Dev. Team Lead", "Aug 2026", ["ACS, NestJS APIs,", "GCP, ArgoCD"])]


def career(t):
    b = heading(t, "CAREER CHRONICLE", "2018 → NOW")
    pts = [(78 + i * 169, 256 - i * 27) for i in range(6)]
    d = f"M0 {pts[0][1] + 8} L{pts[0][0]} {pts[0][1]}"
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        m = (x1 + x2) / 2
        d += f" C{m:g} {y1} {m:g} {y2} {x2} {y2}"
    for k in range(4, 0, -1):
        b.append(f'<path d="{d}" transform="translate(0 {k * 8})" fill="none" stroke="{t["g"][k + 1]}" stroke-width="2" opacity="{.75 - k * .12:.2f}"/>')
    b.append(f'<path d="{d}" fill="none" stroke="{t["accent"]}" stroke-width="4"/>')
    for i, ((x, y), (_, role, date, notes)) in enumerate(zip(pts, ROLES)):
        last = i == 5
        b += [f'<circle cx="{x}" cy="{y}" r="{9 if last else 7}" fill="{t["accent"] if last else t["panel"]}" stroke="{t["accent"]}" stroke-width="2.5"/>',
              text(x, y - 42, role, t["accent"] if last else t["ink"], 14, 700, "middle"),
              text(x, y - 23, date, t["muted"], 12, 400, "middle", True)]
        b += [text(x, y + 62 + 17 * k, n, t["ink2"], 12.5, 400, "middle") for k, n in enumerate(notes)]
    # employer bars
    y = 368
    b += [rect(0, y, 826, 28, t["track"], r=6), text(14, y + 19, "PT Trans Hybrid Communication · 2018–2026 · 4 promotions", t["ink2"], 12.5, 600),
          rect(834, y, 166, 28, t["soft"], t["accent"], 6), text(917, y + 19, "INET · 2026–now", t["accent"], 12.5, 700, "middle"),
          text(0, 420, "Moved to INET after it acquired Trans Hybrid. Also: IT Security Specialist at Tokocrypto (Jan–Jun 2022).", t["muted"], 12.5)]
    return svg(432, "Career from Software Engineer in 2018 to IT Development Team Lead in 2026", b)


# ------------------------------------------------------------------ periodic table of the stack
GROUPS = [("BACKEND", [("Go", "Go"), ("Ns", "NestJS"), ("Ph", "PHP"), ("Lv", "Laravel"), ("Ci", "CodeIgniter"), ("Js", "JavaScript")]),
          ("DATABASE", [("Pg", "PostgreSQL"), ("My", "MySQL"), ("Mg", "MongoDB"), ("Cs", "Cloud SQL")]),
          ("CLOUD & DEVOPS", [("Gc", "Google Cloud"), ("K8", "Kubernetes"), ("Dk", "Docker"), ("Ar", "ArgoCD"), ("Ga", "GH Actions"), ("Px", "Proxmox")]),
          ("SECURITY", [("Wf", "WAF"), ("Wz", "Wazuh"), ("Bs", "Burp Suite"), ("Nm", "Nmap"), ("Sq", "SQLMap"), ("Ms", "Metasploit")]),
          ("INTEGRATION", [("Tr", "TR-069"), ("In", "INAPORTNET"), ("Mt", "Midtrans"), ("Xe", "Xendit"), ("Sp", "SAP"), ("Od", "Odoo")])]


def periodic(t):
    core = {"Go", "Ns", "Pg", "Gc", "Ar", "Tr", "Od"}
    b = heading(t, "PERIODIC TABLE OF THE STACK", "28 TOOLS · 5 GROUPS")
    gw, n = 188, 0
    for g, (name, items) in enumerate(GROUPS):
        x0 = g * 203
        b += [text(x0 + gw / 2, 74, name, t["ink2"], 12.5, 700, "middle", True), line(x0, 84, x0 + gw, 84, t["g"][g], 2.5)]
        for i, (sym, full) in enumerate(items):
            n += 1
            x, y = x0 + (i % 2) * 97, 96 + (i // 2) * 92
            hot = sym in core
            b += [rect(x, y, 91, 84, t["soft"] if hot else t["panel"], t["accent"] if hot else t["rule"], 8),
                  text(x + 9, y + 18, f"{n:02d}", t["muted"], 11, mono=True),
                  text(x + 9, y + 50, sym, t["accent"] if hot else t["ink"], 29, 800),
                  text(x + 9, y + 71, full, t["ink2"], 12, 500)]
    b.append(text(0, 392, "Highlighted: what I use in my current role at INET.", t["muted"], 12.5))
    return svg(402, "Periodic table of technologies used by Hafiz Ramadhan", b)


# ------------------------------------------------------------------ impact ledger (sankey)
def impact(t):
    b = heading(t, "IMPACT LEDGER", "INDUSTRY → SYSTEM → RESULT")
    left = [("Internet providers", "Trans Hybrid · INET"), ("Ports", "Adhi Guna Putera · Satya Amerta"), ("Data centers", "Sinergi Inti Data Indonesia")]
    mid = [("Dukodu", "FTTH operations"), ("Auto Config. Server", "TR-069 · in development"), ("Port Management", "INAPORTNET"), ("SIDI DCMS", "in development")]
    right = [("Nearly 50,000 customers", "plans, devices, and invoices in one portal"), ("6 vendors, 1 server", "modems and routers managed centrally"),
             ("2 port companies", "validated data sent to INAPORTNET"), ("1 audit trail", "visits, goods, racks, and NOC approval")]
    ry = [100 + i * 74 for i in range(4)]
    ly = [ry[0] + 37, ry[2], ry[3]]
    for li, mi in [(0, 0), (0, 1), (1, 2), (2, 3)]:
        y1 = ly[li] + ((-13 if mi == 0 else 13) if li == 0 else 0)
        hot = mi == 0
        col, op = (t["accent"], .38) if hot else (t["g"][2], .24)
        b.append(f'<path d="M268 {y1} C330 {y1} 340 {ry[mi]} 402 {ry[mi]}" fill="none" stroke="{col}" stroke-width="26" opacity="{op}"/>')
        b.append(f'<path d="M598 {ry[mi]} H704" fill="none" stroke="{col}" stroke-width="26" opacity="{op}"/>')
    for i, (a, s) in enumerate(left):
        h = 54 if i == 0 else 30
        b += [rect(260, ly[i] - h / 2, 8, h, t["accent"] if i == 0 else t["g"][2], r=2),
              text(246, ly[i] - 2, a, t["ink"], 16, 700, "end"), text(246, ly[i] + 17, s, t["muted"], 12.5, 400, "end")]
    for i, (a, s) in enumerate(mid):
        b += [rect(402, ry[i] - 27, 196, 54, t["soft"] if i == 0 else t["panel"], t["accent"] if i == 0 else t["rule"], 8),
              text(500, ry[i] - 2, a, t["ink"], 15, 700, "middle"), text(500, ry[i] + 16, s, t["muted"], 12, 400, "middle")]
    for i, (a, s) in enumerate(right):
        b += [rect(704, ry[i] - 15, 8, 30, t["accent"] if i == 0 else t["g"][2], r=2),
              text(726, ry[i] - 2, a, t["accent"] if i == 0 else t["ink"], 17, 800), text(726, ry[i] + 17, s, t["muted"], 12.5)]
    return svg(362, "Industries served, systems built, and results", b)


# ------------------------------------------------------------------ credentials
def credentials(t):
    b = heading(t, "EXPERIENCE & CREDENTIALS", "YEARS PER ROLE")
    span = [("Software Engineer", 31), ("IT Supervisor", 30), ("IT Dev. Manager", 12), ("Senior Software Eng.", 11), ("Lead Software Eng.", 11)]
    cx, cy = 205, 210
    for i, (n, m) in enumerate(span):
        r = 126 - i * 19
        a = math.radians(-90 + 270 * m / 36)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        big = 1 if m / 36 * 270 > 180 else 0
        c = t["g"][i]
        b += [f'<path d="M{cx} {cy - r} A{r} {r} 0 1 1 {cx - r} {cy}" fill="none" stroke="{t["track"]}" stroke-width="12"/>',
              f'<path d="M{cx} {cy - r} A{r} {r} 0 {big} 1 {x:.1f} {y:.1f}" fill="none" stroke="{c}" stroke-width="12" stroke-linecap="round"/>',
              text(cx - 14, cy - r + 4.5, f"{n}  {m / 12:.1f}", t["ink"] if i == 0 else t["ink2"], 12, 600, "end")]
    b += [text(cx, 366, "years at Trans Hybrid, full arc = 3 years", t["muted"], 12, 400, "middle", True), line(368, 70, 368, 370, t["rule"])]
    x = 396
    b.append(text(x, 82, "CERTIFICATIONS", t["muted"], 12.5, 700, mono=True))
    for i, (a, s) in enumerate([("Certified Ethical Hacker (CEH)", "EC-Council"), ("Software Developer", "BNSP, Indonesia"), ("Red Team Analyst (CRTA)", "CyberWarFare Labs"),
                                ("AppSec Practitioner (CAP)", "The SecOps Group"), ("Network Security Pract. (CNSP)", "The SecOps Group"), ("APIsec Practitioner (ACP)", "APIsec University")]):
        y = 112 + i * 45
        b += [f'<circle cx="{x + 5}" cy="{y - 5}" r="4.5" fill="{t["accent"] if i < 2 else t["g"][2]}"/>',
              text(x + 20, y, a, t["ink"], 15, 700), text(x + 20, y + 18, s, t["muted"], 12.5)]
    x = 712
    b.append(text(x, 82, "EDUCATION", t["muted"], 12.5, 700, mono=True))
    b += [text(x, 112, "B.Sc. Informatics Engineering", t["ink"], 15, 700), text(x, 130, "Universitas Pamulang · 2019–2023 · GPA 3.52", t["muted"], 12.5),
          text(x, 160, "Software Engineering (vocational)", t["ink"], 15, 700), text(x, 178, "SMK Negeri 1 Ciomas · 2015–2018", t["muted"], 12.5),
          line(x, 200, W, 200, t["rule"]), text(x, 228, "REGISTERED COPYRIGHTS", t["muted"], 12.5, 700, mono=True),
          text(x, 256, "ERP for Fiber to the Home", t["ink"], 15, 700), text(x, 274, "EC00202183387", t["muted"], 12.5, mono=True),
          text(x, 304, "Smart Processing Audio Learning", t["ink"], 15, 700), text(x, 322, "EC00202187008", t["muted"], 12.5, mono=True)]
    return svg(380, "Years per role, certifications, education, and copyrights", b)


# ------------------------------------------------------------------ provisioning pipeline
def pipeline(t):
    b = heading(t, "FTTH AUTO PROVISIONING", "HOW DUKODU REACHES A CUSTOMER'S HOME")
    st = [("User", "staff or customer"), ("WAF", "filters access"), ("Dukodu", "sends configuration"), ("OLT", "central device"), ("ONT", "customer's home")]
    xs = [90 + i * 205 for i in range(5)]
    for a, c in zip(xs, xs[1:]):
        b += [line(a + 36, 112, c - 44, 112, t["accent"], 2, 'class="flow"'), f'<path d="M{c - 46} 106 L{c - 36} 112 L{c - 46} 118" fill="none" stroke="{t["accent"]}" stroke-width="2"/>']
    for i, (x, (a, s)) in enumerate(zip(xs, st)):
        hot = i == 2
        b += [f'<circle cx="{x}" cy="112" r="32" fill="{t["soft"] if hot else t["panel"]}" stroke="{t["accent"] if hot else t["g"][3]}" stroke-width="{2.4 if hot else 1.4}"/>',
              text(x, 118, f"0{i + 1}", t["accent"] if hot else t["ink2"], 16, 700, "middle", True),
              text(x, 170, a, t["accent"] if hot else t["ink"], 16, 700, "middle"), text(x, 189, s, t["muted"], 12.5, 400, "middle")]
    b += [f'<path d="M{xs[2]} 200 V224" stroke="{t["g"][3]}" stroke-dasharray="4 4"/>',
          rect(300, 224, 400, 36, t["panel"], t["rule"], 8), text(500, 247, "MySQL master → replica   ·   Midtrans   ·   Qontak", t["ink2"], 13, 600, "middle")]
    return svg(272, "Dukodu auto provisioning flow from user to customer device", b)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, fn in dict(hero=hero, career=career, stack=periodic, impact=impact, credentials=credentials, pipeline=pipeline).items():
        for mode, theme in THEMES.items():
            (OUT / f"{name}-{mode}.svg").write_text(fn(theme), encoding="utf-8", newline="\n")
