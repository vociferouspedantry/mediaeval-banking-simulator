from html import escape

# Translated constants (colors)
PARCHMENT = "#f5e6c8"
INK = "#2c1a0e"
BLOOD = "#8b1a1a"
GOLD = "#c9a227"
FADED = "#a08060"
DARK_PARCHMENT = "#e8d5a3"

# Translated data object
data = {
    "loans": [
        {"year": 1327, "lender": "Bardi", "amount": 25000, "purpose": "Scottish campaigns", "repaid": False},
        {"year": 1329, "lender": "Peruzzi", "amount": 30000, "purpose": "Gascon administration", "repaid": False},
        {"year": 1333, "lender": "Bardi", "amount": 40000, "purpose": "War preparations", "repaid": False},
        {"year": 1336, "lender": "Peruzzi", "amount": 55000, "purpose": "French war buildup", "repaid": False},
        {"year": 1337, "lender": "Bardi", "amount": 75000, "purpose": "Hundred Years War begins", "repaid": False},
        {"year": 1338, "lender": "Peruzzi", "amount": 80000, "purpose": "Flemish alliance payments", "repaid": False},
        {"year": 1339, "lender": "Bardi", "amount": 90000, "purpose": "Army wages & supplies", "repaid": False},
        {"year": 1340, "lender": "Peruzzi", "amount": 95000, "purpose": "Naval campaigns", "repaid": False},
        {"year": 1341, "lender": "Bardi", "amount": 100000, "purpose": "Crécy campaign buildup", "repaid": False},
        {"year": 1342, "lender": "Peruzzi", "amount": 50000, "purpose": "Brittany expedition", "repaid": True},
        {"year": 1343, "lender": "Bardi", "amount": 30000, "purpose": "Emergency funds", "repaid": False},
    ],
    "events": [
        {"year": 1294, "text": "Bardi & Peruzzi rise as dominant Florentine banking houses"},
        {"year": 1307, "text": "Edward II inherits Crown debts; Italian banks extend credit"},
        {"year": 1327, "text": "Edward III ascends; begins borrowing for Scottish wars"},
        {"year": 1337, "text": "Hundred Years War declared — borrowing accelerates dramatically"},
        {"year": 1340, "text": "Edward III's wool revenue seized; loans unsecured"},
        {"year": 1341, "text": "Edward III suspends debt payments; banks in crisis"},
        {"year": 1343, "text": "Peruzzi formally declares bankruptcy"},
        {"year": 1345, "text": "Bardi declares bankruptcy — European credit markets freeze"},
        {"year": 1346, "text": "English victory at Crécy — but Florentine bankers are ruined"},
        {"year": 1348, "text": "Black Death compounds the economic devastation across Europe"},
    ],
    "totalDebt": {
        "Bardi": 900000,
        "Peruzzi": 600000,
    },
    "consequence": [
        "Florence loses its dominant role in European finance",
        "Wool trade credit collapses across England and Flanders",
        "Smaller merchant banks wiped out in cascading defaults",
        "New banking model emerges — less exposure, more collateral",
        "Medici Bank rises 50 years later with stricter risk controls",
    ],
}

# Generate all years list
all_years = list(range(1294, 1348 + 1))

# Helper to format numbers with thousands separators similar to toLocaleString
def format_currency(value):
    return "{:,}".format(value)

# Translated component functions return HTML/SVG fragments as strings.
# QuillIcon -> quill_icon
def quill_icon():
    return (
        '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" '
        f'stroke="{GOLD}" strokeWidth="1.5">'
        '<path d="M20 4C16 4 8 8 4 20" strokeLinecap="round"/>'
        '<path d="M20 4C20 4 14 6 10 12" strokeLinecap="round"/>'
        '<path d="M4 20L6 16" strokeLinecap="round"/>'
        "</svg>"
    )

# Seal -> seal
def seal(house):
    # The color depends on house
    color = BLOOD if house == "Bardi" else GOLD
    text = "BARDI" if house == "Bardi" else "PERUZZI"
    return (
        '<svg width="48" height="48" viewBox="0 0 48 48">'
        f'<circle cx="24" cy="24" r="22" fill="{color}" opacity="0.15" stroke="{color}" strokeWidth="1.5"/>'
        f'<circle cx="24" cy="24" r="16" fill="none" stroke="{color}" strokeWidth="0.8" strokeDasharray="3 2"/>'
        f'<text x="24" y="20" textAnchor="middle" fill="{color}" fontSize="6" fontFamily="serif" fontWeight="bold">{escape(text)}</text>'
        '<text x="24" y="30" textAnchor="middle" fill="' + color + '" fontSize="5" fontFamily="serif">FLORENTIA</text>'
        '<text x="24" y="38" textAnchor="middle" fill="' + color + '" fontSize="8">✦</text>'
        "</svg>"
    )

# TimelineBar -> timeline_bar
def timeline_bar(loans, selected_year, on_select_year_placeholder=None):
    """
    Since we cannot implement React interactivity in plain Python, this function
    will produce an HTML representation of the timeline bar. The on_select_year_placeholder
    parameter is accepted to preserve the original function signature semantics.
    """
    min_year = 1294
    max_year = 1348
    bar_width = 100 / (max_year - min_year)
    # Start building HTML
    html = []
    html.append('<div style="width: 100%; padding: 0 0 8px 0">')
    html.append(
        f'<div style="font-size: 11px; color: {FADED}; font-family: serif; margin-bottom: 6px; letter-spacing: 0.1em;">'
        f'ANNO DOMINI {min_year} — {max_year}'
        '</div>'
    )
    html.append(
        f'<div style="position: relative; height: 48px; background: {DARK_PARCHMENT}; border-radius: 2px; border: 1px solid {FADED}40; overflow: hidden;">'
    )
    # Loan bars
    for i, loan in enumerate(loans):
        left = ((loan["year"] - min_year) / (max_year - min_year)) * 100
        height = min(46, (loan["amount"] / 100000) * 44)
        bg = f'{BLOOD}cc' if loan["lender"] == "Bardi" else f'{GOLD}cc'
        opacity = "1" if selected_year == loan["year"] else "0.7"
        title = f'{loan["year"]}: {loan["lender"]} — £{format_currency(loan["amount"])}'
        html.append(
            f'<div title="{escape(title)}" style="position: absolute; bottom: 0; left: {left}%; '
            f'width: {bar_width * 1.2}%; height: {height}px; background: {bg}; cursor: pointer; transition: opacity 0.2s; opacity: {opacity};"></div>'
        )
    # Key event markers
    for yr in [1337, 1341, 1343, 1345]:
        left = ((yr - min_year) / (max_year - min_year)) * 100
        html.append(
            f'<div style="position: absolute; top: 0; left: {left}%; width: 1px; height: 100%; background: {INK}; opacity: 0.3;"></div>'
        )
    # Year cursor
    if selected_year:
        left = ((selected_year - min_year) / (max_year - min_year)) * 100
        html.append(
            f'<div style="position: absolute; top: 0; left: {left}%; width: 2px; height: 100%; background: {INK};"></div>'
        )
    html.append('</div>')
    # Year labels
    html.append('<div style="display: flex; justify-content: space-between; margin-top: 4px;">')
    for yr in [1294, 1310, 1320, 1330, 1337, 1343, 1348]:
        html.append(f'<span style="font-size: 9px; color: {FADED}; font-family: serif">{yr}</span>')
    html.append('</div>')
    html.append('</div>')
    return "".join(html)

# LoanLedger -> loan_ledger
def loan_ledger(loans, selected_year):
    html = []
    html.append('<div style="font-family: serif;">')
    html.append(
        '<div style="display: grid; grid-template-columns: 60px 80px 100px 1fr 60px; gap: 4px 8px; '
        f'border-bottom: 1px solid {FADED}60; padding-bottom: 6px; margin-bottom: 8px; font-size: 10px; color: {FADED}; letter-spacing: 0.08em; text-transform: uppercase;">'
        '<span>Anno</span><span>Casa</span><span>Librae (£)</span><span>Purpose</span><span>Status</span>'
        '</div>'
    )
    html.append('<div style="max-height: 220px; overflow-y: auto;">')
    for i, loan in enumerate(loans):
        color = INK if selected_year == loan["year"] else f'{INK}bb'
        background = f'{GOLD}22' if selected_year == loan["year"] else "transparent"
        lender_color = BLOOD if loan["lender"] == "Bardi" else "#7a6010"
        status_color = "#3a6b35" if loan["repaid"] else BLOOD
        status_text = "PAID" if loan["repaid"] else "DEFAULT"
        html.append(
            '<div style="display: grid; grid-template-columns: 60px 80px 100px 1fr 60px; gap: 4px 8px; padding: 5px 0; '
            f'border-bottom: 1px solid {FADED}25; font-size: 12px; color: {color}; background: {background}; transition: all 0.2s;">'
            f'<span style="font-style: italic">{loan["year"]}</span>'
            f'<span style="color: {lender_color}; font-weight: bold">{escape(loan["lender"])}</span>'
            f'<span>£{format_currency(loan["amount"])}</span>'
            f'<span style="font-size: 11px; color: {FADED}">{escape(loan["purpose"])}</span>'
            f'<span style="font-size: 10px; color: {status_color}; font-weight: bold;">{status_text}</span>'
            '</div>'
        )
    html.append('</div>')
    # Total defaulted debt panel
    total_defaulted = data["totalDebt"]["Bardi"] + data["totalDebt"]["Peruzzi"]
    html.append(
        '<div style="margin-top: 10px; padding: 8px; background: ' + f'{BLOOD}15' +
        '; border: 1px solid ' + f'{BLOOD}40' +
        '; border-radius: 2px; display: flex; justify-content: space-between; font-size: 12px;">'
        f'<span style="color: {FADED}">Total Defaulted Debt:</span>'
        f'<span style="color: {BLOOD}; font-weight: bold">£{format_currency(total_defaulted)} (~€1.5 billion today)</span>'
        '</div>'
    )
    html.append('</div>')
    return "".join(html)

# DebtFlowDiagram -> debt_flow_diagram
def debt_flow_diagram():
    nodes = [
        {"id": "edward", "label": "Edward III", "sub": "King of England", "x": 50, "y": 30, "color": "#2c4a7a"},
        {"id": "bardi", "label": "Casa Bardi", "sub": "Florence", "x": 15, "y": 70, "color": BLOOD},
        {"id": "peruzzi", "label": "Casa Peruzzi", "sub": "Florence", "x": 85, "y": 70, "color": "#8a6e0a"},
        {"id": "wool", "label": "Wool Revenue", "sub": "England", "x": 50, "y": 70, "color": "#3a6b35"},
        {"id": "depositors", "label": "Depositors", "sub": "All Europe", "x": 50, "y": 95, "color": FADED},
    ]
    flows = [
        {"from": "bardi", "to": "edward", "label": "Loans", "color": GOLD},
        {"from": "peruzzi", "to": "edward", "label": "Loans", "color": GOLD},
        {"from": "edward", "to": "wool", "label": "Collateral", "color": "#3a6b35"},
        {"from": "wool", "to": "bardi", "label": "Revenue pledge", "color": "#3a6b35"},
        {"from": "depositors", "to": "bardi", "label": "Deposits", "color": FADED},
        {"from": "depositors", "to": "peruzzi", "label": "Deposits", "color": FADED},
    ]
    html = []
    html.append(f'<svg viewBox="0 0 200 110" style="width: 100%; max-height: 200px; font-family: serif;">')
    # Draw flows as lines
    for i, flow in enumerate(flows):
        from_node = next((n for n in nodes if n["id"] == flow["from"]), None)
        to_node = next((n for n in nodes if n["id"] == flow["to"]), None)
        if not from_node or not to_node:
            continue
        stroke_dasharray = "2 1" if flow["label"] == "Collateral" else "none"
        html.append(
            f'<g>'
            f'<line x1="{from_node["x"]}" y1="{from_node["y"]}" x2="{to_node["x"]}" y2="{to_node["y"]}" '
            f'stroke="{flow["color"]}" strokeWidth="0.8" strokeOpacity="0.6" strokeDasharray="{stroke_dasharray}" />'
            f'<text x="{(from_node["x"] + to_node["x"]) / 2 + 2}" y="{(from_node["y"] + to_node["y"]) / 2}" '
            f'font-size="3.5" fill="{flow["color"]}" textAnchor="middle" opacity="0.9">{escape(flow["label"])}</text>'
            f'</g>'
        )
    # Draw nodes
    for node in nodes:
        html.append(
            f'<g>'
            f'<circle cx="{node["x"]}" cy="{node["y"]}" r="8" fill="{node["color"]}" fillOpacity="0.15" stroke="{node["color"]}" strokeWidth="0.8"/>'
            f'<text x="{node["x"]}" y="{node["y"] - 1}" textAnchor="middle" fontSize="4.5" fill="{node["color"]}" fontWeight="bold">{escape(node["label"])}</text>'
            f'<text x="{node["x"]}" y="{node["y"] + 4}" textAnchor="middle" fontSize="3" fill="{node["color"]}" opacity="0.7">{escape(node["sub"])}</text>'
            f'</g>'
        )
    html.append(
        f'<text x="100" y="55" textAnchor="middle" fontSize="5" fill="{BLOOD}" opacity="0.8" fontWeight="bold">✕ DEFAULT 1341</text>'
    )
    html.append('</svg>')
    return "".join(html)

# EventScroll -> event_scroll
def event_scroll(events, selected_year):
    html = []
    html.append('<div style="position: relative; padding-left: 20px;">')
    html.append(
        f'<div style="position: absolute; left: 8px; top: 0; bottom: 0; width: 1px; '
        f'background: linear-gradient(to bottom, {GOLD}, {BLOOD}, {INK}20)"></div>'
    )
    for i, event in enumerate(events):
        is_active = (selected_year == event["year"]) or (selected_year is None)
        is_past = (selected_year is not None) and (event["year"] <= selected_year)
        opacity = 1 if is_past or selected_year is None else 0.35
        marker_bg = BLOOD if event["year"] >= 1341 else (GOLD if event["year"] >= 1337 else DARK_PARCHMENT)
        marker_border = BLOOD if event["year"] >= 1341 else GOLD
        html.append(
            f'<div style="display: flex; gap: 10px; margin-bottom: 10px; opacity: {opacity}; transition: opacity 0.3s;">'
            f'<div style="position: absolute; left: 4px; width: 9px; height: 9px; border-radius: 50%; '
            f'background: {marker_bg}; border: 1px solid {marker_border}; margin-top: 2px; z-index: 1;"></div>'
            f'<div style="padding-left: 10px;">'
            f'<span style="font-size: 10px; font-weight: bold; color: {FADED}; font-family: serif; letter-spacing: 0.05em;">{event["year"]}</span>'
            f'<p style="margin: 2px 0 0 0; font-size: 12px; color: {"{0}".format(BLOOD) if event["year"] >= 1341 else INK}; font-family: serif; line-height: 1.4;">{escape(event["text"])}</p>'
            f'</div>'
            f'</div>'
        )
    html.append('</div>')
    return "".join(html)

# ConsequencePanel -> consequence_panel
def consequence_panel():
    html = []
    html.append(
        f'<div style="background: {INK}08; border: 1px solid {INK}20; border-left: 3px solid {BLOOD}; '
        'padding: 14px; border-radius: 2px;">'
    )
    html.append(
        f'<div style="font-size: 11px; color: {BLOOD}; font-family: serif; letter-spacing: 0.1em; margin-bottom: 10px; text-transform: uppercase;">'
        '✦ Consequentiæ — The Aftermath'
        '</div>'
    )
    for i, c in enumerate(data["consequence"]):
        html.append(
            f'<div style="display: flex; gap: 8px; margin-bottom: 7px;">'
            f'<span style="color: {GOLD}; font-size: 14px; line-height: 1.3;">›</span>'
            f'<span style="font-size: 12px; color: {INK}; font-family: serif; line-height: 1.5;">{escape(c)}</span>'
            '</div>'
        )
    html.append('</div>')
    return "".join(html)

# DebtPieChart -> debt_pie_chart
def debt_pie_chart():
    total = data["totalDebt"]["Bardi"] + data["totalDebt"]["Peruzzi"]
    bardi_pct = data["totalDebt"]["Bardi"] / total
    r = 45
    cx = 60
    cy = 60
    angle = bardi_pct * 2 * 3.141592653589793
    x1 = cx + r * 0  # sin(0) = 0
    y1 = cy - r * 1  # cos(0) = 1
    import math
    x1 = cx + r * math.sin(0)
    y1 = cy - r * math.cos(0)
    x2 = cx + r * math.sin(angle)
    y2 = cy - r * math.cos(angle)
    large_arc = 1 if bardi_pct > 0.5 else 0
    html = []
    html.append(f'<svg viewBox="0 0 120 120" style="width: 120px; height: 120px;">')
    # Bardi slice
    html.append(
        f'<path d="M {cx} {cy} L {x1} {y1} A {r} {r} 0 {large_arc} 1 {x2} {y2} Z" '
        f'fill="{BLOOD}" fillOpacity="0.7" stroke="{PARCHMENT}" strokeWidth="1" />'
    )
    # Peruzzi slice
    html.append(
        f'<path d="M {cx} {cy} L {x2} {y2} A {r} {r} 0 {1 - large_arc} 1 {x1} {y1} Z" '
        f'fill="{GOLD}" fillOpacity="0.7" stroke="{PARCHMENT}" strokeWidth="1" />'
    )
    html.append(f'<text x="{cx - 18}" y="{cy - 10}" fontSize="7" fill="{PARCHMENT}" fontFamily="serif" fontWeight="bold">Bardi</text>')
    html.append(f'<text x="{cx - 18}" y="{cy}" fontSize="6" fill="{PARCHMENT}" fontFamily="serif">60%</text>')
    html.append(f'<text x="{cx + 8}" y="{cy + 20}" fontSize="7" fill="{INK}" fontFamily="serif" fontWeight="bold">Peruzzi</text>')
    html.append(f'<text x="{cx + 8}" y="{cy + 29}" fontSize="6" fill="{INK}" fontFamily="serif">40%</text>')
    html.append('</svg>')
    return "".join(html)

# The main App component -> app
class App:
    """
    A Python representation of the React App component. This class provides a render()
    method that returns an HTML string which mirrors the structure and content of
    the original React JSX. Interactivity (stateful clicks) is not implemented because
    this is a static translation; however the structure and all content are preserved.
    """

    def __init__(self):
        self.selected_year = None
        self.active_tab = "ledger"
        # activeLoan and activeEvent are derived properties
        # tabs list preserved
        self.tabs = ["ledger", "timeline", "flow", "aftermath"]

    def active_loan(self):
        return next((l for l in data["loans"] if l["year"] == self.selected_year), None) if self.selected_year else None

    def active_event(self):
        return next((e for e in data["events"] if e["year"] == self.selected_year), None) if self.selected_year else None

    def render(self):
        # Build the entire HTML page as a string
        html = []
        html.append(
            '<div style="min-height: 100vh; background: ' + PARCHMENT + '; '
            'background-image: '
            f'radial-gradient(ellipse at 20% 0%, {DARK_PARCHMENT}80 0%, transparent 60%), '
            f'radial-gradient(ellipse at 80% 100%, {DARK_PARCHMENT}60 0%, transparent 50%); '
            f'font-family: serif; color: {INK}; padding: 24px 16px; position: relative; overflow: hidden;">'
        )
        # Decorative corner flourishes
        positions = ["0,0", "0,100%", "100%,0", "100%,100%"]
        for i, pos in enumerate(positions):
            left_or_right = "left" if pos.split(",")[0] == "0" else "right"
            top_or_bottom = "top" if pos.split(",")[1] == "0" else "bottom"
            html.append(
                f'<div style="position: fixed; {left_or_right}: 12px; {top_or_bottom}: 12px; font-size: 28px; color: {GOLD}40; '
                f'transform: rotate({i * 90}deg); user-select: none; pointer-events: none;">❧</div>'
            )
        # Header
        html.append('<div style="text-align: center; margin-bottom: 28px; position: relative;">')
        html.append(
            '<div style="font-size: 10px; letter-spacing: 0.25em; color: ' + FADED + '; text-transform: uppercase; margin-bottom: 8px">'
            'Chronicæ Oeconomicæ · Anno Domini MCCXCIV–MCCCXLVIII'
            '</div>'
        )
        html.append(
            '<h1 style="font-size: clamp(20px, 4vw, 32px); margin: 0 0 6px 0; color: ' + INK + '; font-weight: bold; line-height: 1.2; letter-spacing: -0.01em;">'
            'The Great Default of the Trecento'
            '</h1>'
        )
        html.append(
            f'<div style="font-size: 13px; color: {FADED}; font-style: italic; margin-bottom: 16px;">'
            "How Edward III's wars bankrupted the mightiest banks of medieval Europe"
            '</div>'
        )
        html.append('<div style="display: flex; justify-content: center; gap: 20px;">')
        # Bardi seal and text
        html.append('<div style="display: flex; align-items: center; gap: 6px;">')
        html.append(seal("Bardi"))
        html.append(
            '<div>'
            f'<div style="font-size: 13px; font-weight: bold; color: {BLOOD}">Casa Bardi</div>'
            f'<div style="font-size: 10px; color: {FADED}">Est. ~1250 · Bankrupt 1345</div>'
            '</div>'
        )
        html.append('</div>')
        # divider
        html.append(f'<div style="width: 1px; background: {FADED}40"></div>')
        # Peruzzi seal and text
        html.append('<div style="display: flex; align-items: center; gap: 6px;">')
        html.append(seal("Peruzzi"))
        html.append(
            '<div>'
            f'<div style="font-size: 13px; font-weight: bold; color: #7a6010">Casa Peruzzi</div>'
            f'<div style="font-size: 10px; color: {FADED}">Est. ~1275 · Bankrupt 1343</div>'
            '</div>'
        )
        html.append('</div>')
        html.append('</div>')  # end header container

        # Tab Navigation
        html.append(
            f'<div style="display: flex; gap: 2px; margin-bottom: 16px; border-bottom: 1px solid {FADED}40; overflow-x: auto;">'
        )
        for tab in self.tabs:
            is_active = self.active_tab == tab
            background = DARK_PARCHMENT if is_active else "transparent"
            border_bottom = f'2px solid {BLOOD}' if is_active else '2px solid transparent'
            color = INK if is_active else FADED
            label = ("⚖ Liber Rationum" if tab == "ledger" else
                     "📜 Chronologia" if tab == "timeline" else
                     "⚜ Fluxus Pecuniæ" if tab == "flow" else
                     "✝ Consequentiæ")
            html.append(
                f'<button onclick="" style="padding: 8px 16px; background: {background}; border: none; border-bottom: {border_bottom}; '
                'cursor: pointer; font-size: 11px; font-family: serif; letter-spacing: 0.1em; text-transform: uppercase; '
                f'color: {color}; white-space: nowrap; transition: all 0.2s;">{label}</button>'
            )
        html.append('</div>')

        # Content container
        html.append('<div style="max-width: 860px; margin: 0 auto;">')

        # Ledger tab content
        if self.active_tab == "ledger":
            html.append('<div>')
            html.append(timeline_bar(data["loans"], self.selected_year))
            html.append('<div style="height: 12px;"></div>')
            html.append(
                f'<div style="background: {DARK_PARCHMENT}; border: 1px solid {FADED}50; border-radius: 3px; padding: 16px; box-shadow: inset 0 0 30px {PARCHMENT}80;">'
            )
            html.append(
                '<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">'
                f'<div style="font-size: 12px; color: {FADED}; letter-spacing: 0.08em; text-transform: uppercase;">⚖ Registrum Debitorum — Register of Debts</div>'
                '<div style="display: flex; gap: 12px; font-size: 10px;">'
                f'<span style="color: {BLOOD}">■ Bardi</span>'
                f'<span style="color: {GOLD}">■ Peruzzi</span>'
                '</div>'
                '</div>'
            )
            html.append(loan_ledger(data["loans"], self.selected_year))
            html.append('</div>')
            active_loan_obj = self.active_loan()
            active_event_obj = self.active_event()
            if active_loan_obj:
                lender_color = BLOOD if active_loan_obj["lender"] == "Bardi" else "#7a6010"
                repaid_span = (f'<span style="color: #3a6b35">Debt was repaid.</span>' if active_loan_obj["repaid"]
                               else f'<span style="color: {BLOOD}">This debt was never repaid.</span>')
                event_text = f' <span style="color: {FADED}"> · {escape(active_event_obj["text"])}</span>' if active_event_obj else ""
                html.append(
                    f'<div style="margin-top: 12px; padding: 12px 16px; background: {GOLD}15; border: 1px solid {GOLD}60; border-radius: 2px; font-size: 12px; line-height: 1.6;">'
                    f'<strong style="color: {INK}">{active_loan_obj["year"]}</strong>'
                    f'<span style="color: {FADED}"> — </span>'
                    f'<span style="color: {lender_color}">{escape(active_loan_obj["lender"])}</span>'
                    f' advanced £{format_currency(active_loan_obj["amount"])} for '
                    f'<em>{escape(active_loan_obj["purpose"])}</em>. '
                    f'{repaid_span}{event_text}'
                    '</div>'
                )
            html.append('</div>')  # end ledger div

        # Timeline tab content
        if self.active_tab == "timeline":
            html.append('<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 16px;">')
            html.append(
                f'<div style="background: {DARK_PARCHMENT}; border: 1px solid {FADED}50; border-radius: 3px; padding: 16px;">'
            )
            html.append(
                f'<div style="font-size: 11px; color: {FADED}; letter-spacing: 0.1em; text-transform: uppercase; margin-bottom: 14px;">📜 Chronologia Eventuum</div>'
            )
            html.append(event_scroll(data["events"], self.selected_year))
            html.append('</div>')
            # Right column
            html.append('<div style="display: flex; flex-direction: column; gap: 12px;">')
            html.append(
                f'<div style="background: {DARK_PARCHMENT}; border: 1px solid {FADED}50; border-radius: 3px; padding: 16px;">'
            )
            html.append(
                f'<div style="font-size: 11px; color: {FADED}; letter-spacing: 0.1em; text-transform: uppercase; margin-bottom: 10px;">Proportio Debitorum</div>'
            )
            html.append('<div style="display: flex; align-items: center; gap: 12px;">')
            html.append(debt_pie_chart())
            html.append(
                '<div style="font-size: 12px;">'
                '<div style="margin-bottom: 8px;">'
                f'<div style="color: {BLOOD}; font-weight: bold">Bardi: £900,000</div>'
                f'<div style="color: {FADED}; font-size: 11px">~60% of defaults</div>'
                '</div>'
                '<div>'
                '<div style="color: #7a6010; font-weight: bold">Peruzzi: £600,000</div>'
                f'<div style="color: {FADED}; font-size: 11px">~40% of defaults</div>'
                '</div>'
                '<div style="margin-top: 10px; padding-top: 10px; border-top: 1px solid ' + f'{FADED}40' + '">'
                f'<div style="color: {INK}; font-weight: bold">Total: £1,500,000</div>'
                f'<div style="color: {FADED}; font-size: 11px">≈ €1.5 billion today</div>'
                '</div>'
                '</div>'
            )
            html.append('</div>')  # end inner container
            html.append('</div>')  # end right column container
            # Quote box
            html.append(
                f'<div style="background: {BLOOD}10; border: 1px solid {BLOOD}30; border-radius: 3px; padding: 14px; font-size: 12px; font-style: italic; line-height: 1.7; color: {INK};">'
            )
            html.append(
                f'<div style="color: {BLOOD}; font-weight: bold; font-style: normal; margin-bottom: 6px; font-size: 11px; letter-spacing: 0.05em;">✦ VILLANI\'S LAMENT, c. 1348</div>'
            )
            html.append('''"The Bardi and Peruzzi companies collapsed... their fall brought ruin to many merchants and to all of Florence."''')
            html.append(f'<div style="margin-top: 6px; color: {FADED}; font-size: 11px; font-style: normal;">— Giovanni Villani, <em>Nuova Cronica</em></div>')
            html.append('</div>')
            html.append('</div>')  # end timeline grid

        # Flow tab content
        if self.active_tab == "flow":
            html.append('<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 16px;">')
            html.append(
                f'<div style="background: {DARK_PARCHMENT}; border: 1px solid {FADED}50; border-radius: 3px; padding: 16px;">'
            )
            html.append(
                f'<div style="font-size: 11px; color: {FADED}; letter-spacing: 0.1em; text-transform: uppercase; margin-bottom: 12px;">⚜ Fluxus Pecuniæ — Money Flows</div>'
            )
            html.append(debt_flow_diagram())
            html.append(
                f'<div style="font-size: 11px; color: {FADED}; line-height: 1.6; margin-top: 8px;">'
                'The banks served as financial intermediaries — pooling deposits from across Europe to fund Edward III\'s campaigns, pledged against English wool revenues that never fully materialized.'
                '</div>'
            )
            html.append('</div>')
            # Right column cards
            html.append('<div style="display: flex; flex-direction: column; gap: 10px;">')
            cards = [
                {"icon": "🐑", "title": "The Wool Collateral Trap", "text": "Edward pledged wool customs revenues as security. But war disrupted trade — and when revenues fell, banks had no recourse against a sovereign."},
                {"icon": "⚔️", "title": "Crécy's Bitter Irony", "text": "England won its greatest medieval battle in 1346, but the Florentine bankers who financed it were already bankrupt. Victory was bought on credit that was never repaid."},
                {"icon": "🏦", "title": "Depositor Contagion", "text": "When Peruzzi fell in 1343, panic spread. Depositors across Tuscany, Naples, and Avignon rushed to withdraw — accelerating Bardi's collapse two years later."},
                {"icon": "🌿", "title": "The Medici Lesson", "text": "50 years later, the Medici Bank rose with strict rules: no single sovereign exposure over 30% of capital, branch autonomy, and rapid information flows."},
            ]
            for card in cards:
                html.append(
                    f'<div style="background: {DARK_PARCHMENT}; border: 1px solid {FADED}40; border-radius: 3px; padding: 12px 14px; display: flex; gap: 10px;">'
                    f'<span style="font-size: 18px; line-height: 1.3;">{card["icon"]}</span>'
                    f'<div>'
                    f'<div style="font-size: 12px; font-weight: bold; color: {INK}; margin-bottom: 3px;">{escape(card["title"])}</div>'
                    f'<div style="font-size: 11px; color: {FADED}; line-height: 1.5;">{escape(card["text"])}</div>'
                    '</div>'
                    '</div>'
                )
            html.append('</div>')  # end right column
            html.append('</div>')  # end flow grid

        # Aftermath tab content
        if self.active_tab == "aftermath":
            html.append('<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 16px;">')
            # Left column
            html.append(
                f'<div style="background: {DARK_PARCHMENT}; border: 1px solid {FADED}50; border-radius: 3px; padding: 16px;">'
            )
            html.append(consequence_panel())
            html.append(
                f'<div style="margin-top: 14px; padding: 12px; background: {GOLD}15; border: 1px solid {GOLD}40; border-radius: 2px;">'
            )
            html.append(
                f'<div style="font-size: 11px; color: #7a6010; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 8px;">✦ The Modern Parallel</div>'
            )
            html.append(
                f'<div style="font-size: 12px; color: {INK}; line-height: 1.7;">'
                'Like the 2008 sovereign debt crisis, the Bardi–Peruzzi collapse shows how concentrated exposure to state borrowers — with moral hazard on both sides — can transmit a single default into a systemic credit freeze lasting decades.'
                '</div>'
            )
            html.append('</div>')
            html.append('</div>')
            # Right column
            html.append(
                f'<div style="background: {DARK_PARCHMENT}; border: 1px solid {FADED}50; border-radius: 3px; padding: 16px;">'
            )
            html.append(f'<div style="font-size: 11px; color: {FADED}; letter-spacing: 0.1em; text-transform: uppercase; margin-bottom: 12px;">Timeline of Ruin</div>')
            timeline_items = [
                {"year": "1341", "event": "Edward III suspends payments", "severity": 3},
                {"year": "1342", "event": "Peruzzi seeks royal clemency", "severity": 4},
                {"year": "1343", "event": "Peruzzi declares bankruptcy", "severity": 5},
                {"year": "1344", "event": "Credit freeze spreads to Naples & Avignon", "severity": 5},
                {"year": "1345", "event": "Bardi declares bankruptcy", "severity": 5},
                {"year": "1346", "event": "England wins Crécy. Banks are already gone.", "severity": 5},
                {"year": "1348", "event": "Black Death ends any hope of recovery", "severity": 5},
            ]
            for item in timeline_items:
                html.append(
                    f'<div style="display: flex; gap: 10px; margin-bottom: 10px; align-items: flex-start;">'
                    f'<div style="min-width: 38px; font-size: 10px; font-weight: bold; color: {BLOOD}; padding-top: 1px;">{item["year"]}</div>'
                    f'<div style="flex: 1;">'
                    f'<div style="font-size: 12px; color: {INK}; margin-bottom: 3px;">{escape(item["event"])}</div>'
                    f'<div style="display: flex; gap: 2px;">'
                )
                for s in [1, 2, 3, 4, 5]:
                    bar_bg = BLOOD if s <= item["severity"] else f'{BLOOD}25'
                    html.append(f'<div style="width: 14px; height: 4px; border-radius: 1px; background: {bar_bg};"></div>')
                html.append('</div></div></div>')
            html.append('</div>')  # end right column
            html.append('</div>')  # end aftermath grid

        html.append('</div>')  # end content container

        # Footer
        html.append(
            f'<div style="text-align: center; margin-top: 32px; padding-top: 16px; border-top: 1px solid {FADED}30; font-size: 10px; color: {FADED}; letter-spacing: 0.1em;">'
        )
        html.append(quill_icon())
        html.append('<div style="margin-top: 6px;">Sources: Giovanni Villani · Nuova Cronica · E. Hunt, The Medieval Super-Companies · N.J. Pounds, The Medieval Economy</div>')
        html.append('</div>')  # footer
        html.append('</div>')  # outermost
        return "".join(html)

# Provide a simple function to get rendered HTML for external use
def render_app():
    app = App()
    return app.render()

# If used as a script, print the rendered HTML to stdout
if __name__ == "__main__":
    print(render_app())
