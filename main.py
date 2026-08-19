import streamlit as st
import streamlit.components.v1 as components
import random
import time
from datetime import datetime

# =====================================
# CONFIG
# =====================================

st.set_page_config(
    page_title="Industrial AI Conveyor",
    page_icon="🏭",
    layout="wide"
)

# =====================================
# SESSION STATES
# =====================================

if "running" not in st.session_state:
    st.session_state.running = False

if "products" not in st.session_state:
    st.session_state.products = []

if "total" not in st.session_state:
    st.session_state.total = 0

if "good" not in st.session_state:
    st.session_state.good = 0

if "bad" not in st.session_state:
    st.session_state.bad = 0

if "history" not in st.session_state:
    st.session_state.history = []

# =====================================
# TOP PANEL VARIABLES
# =====================================

current_time = datetime.now().strftime("%H:%M:%S")

temperature = round(random.uniform(30, 40), 1)

pressure = round(random.uniform(4.5, 6.0), 1)

speed = round(random.uniform(0.8, 1.5), 1)

system_status = "🟢 SYSTEM ONLINE"

if not st.session_state.running:
    system_status = "🔴 SYSTEM OFFLINE"

# =====================================
# TOP PANEL
# =====================================

top_panel = f"""

<div style="
    background: linear-gradient(90deg,#111,#1c1f26);
    padding:18px;
    border-radius:18px;
    border:2px solid #00d9ff;
    margin-bottom:20px;
    box-shadow:0px 0px 20px rgba(0,200,255,0.2);

    display:flex;
    justify-content:space-between;
    align-items:center;

    color:white;
    font-weight:bold;
    font-size:18px;
">

    <div>🏭 INDUSTRIAL AI CONVEYOR</div>

    <div>{system_status}</div>

    <div>⏰ {current_time}</div>

    <div>🌡 {temperature} °C</div>

    <div>🛢 {pressure} BAR</div>

    <div>⚡ {speed} m/s</div>

</div>

"""

components.html(
    top_panel,
    height=90
)

# =====================================
# SIDEBAR
# =====================================

with st.sidebar:

    st.subheader("⚙️ CONTROL PANEL")

    motor = st.toggle("Conveyor Motor")

    st.session_state.running = motor

    st.divider()

    st.subheader("📦 PRODUCT TYPE")

    product_type = st.selectbox(
        "Select Product",
        [
            "📦 Box",
            "🍾 Bottle",
            "⚙️ Gear",
            "🥔 Potato"
        ]
    )

# =====================================
# PRODUCT ICON
# =====================================

product_icon = "📦"

if product_type == "🍾 Bottle":
    product_icon = "🍾"

elif product_type == "⚙️ Gear":
    product_icon = "⚙️"

elif product_type == "🥔 Potato":
    product_icon = "🥔"

# =====================================
# PRODUCT GENERATION
# =====================================

if st.session_state.running:

    if len(st.session_state.products) < 5:

        defective = random.choice([True, False, False])

        st.session_state.products.append({

            "x": 0,

            "defective": defective
        })

    for p in st.session_state.products:

        p["x"] += 1

    st.session_state.products = [

        p for p in st.session_state.products
        if p["x"] < 11
    ]

# =====================================
# DETECTION
# =====================================

led_color = "#00bfff"

sensor_color = "#222"

panel_color = "#0077aa"

panel_text = "🔵 PISTON DESACTIVADO"

for p in st.session_state.products:

    # SENSOR

    if p["x"] == 3:

        sensor_color = "#00ff66"

    # AI DETECTION

    if p["x"] == 5:

        if "checked" not in p:

            p["checked"] = True

            # =====================================
            # AI RESULT
            # =====================================

            confidence_value = random.randint(92, 99)

            result_value = "GOOD"

            if p["defective"]:

                confidence_value = random.randint(85, 95)

                result_value = "DEFECT"

            # =====================================
            # SAVE HISTORY
            # =====================================

            st.session_state.history.insert(0, {

                "product": product_type,

                "result": result_value,

                "confidence": f"{confidence_value}%",

                "time": datetime.now().strftime("%H:%M:%S")
            })

            # LIMIT HISTORY

            st.session_state.history = st.session_state.history[:10]

            st.session_state.total += 1

            if p["defective"]:

                st.session_state.bad += 1

                p["color"] = "red"

                led_color = "red"

                panel_color = "#aa0000"

                panel_text = "🔴 PISTON ACTIVADO"

            else:

                st.session_state.good += 1

                p["color"] = "#00cfff"

# =====================================
# CONVEYOR VARIABLES
# =====================================

status_color = "lime"

if not st.session_state.running:
    status_color = "red"

animation_state = "running"

if not st.session_state.running:
    animation_state = "paused"

# =====================================
# HTML
# =====================================

html = f"""

<style>

body {{
    background:#0b0f1a;
}}

.conveyor {{

    position:relative;

    width:100%;

    height:420px;

    background:linear-gradient(
        180deg,
        #444,
        #222
    );

    border-radius:25px;

    overflow:hidden;

    border:5px solid #666;

    box-shadow:
        inset 0px 0px 30px #000;
}}

.conveyor::before {{

    content:"";

    position:absolute;

    width:200%;
    height:100%;

    background-image:
    repeating-linear-gradient(
        90deg,
        transparent 0px,
        transparent 35px,
        rgba(255,255,255,0.08) 40px,
        transparent 45px
    );

    animation:move 2s linear infinite;

    animation-play-state:{animation_state};
}}

@keyframes move {{

    from {{
        transform:translateX(-80px);
    }}

    to {{
        transform:translateX(0px);
    }}
}}

.product {{

    position:absolute;

    width:70px;
    height:70px;

    border-radius:12px;

    text-align:center;

    line-height:70px;

    font-size:32px;

    color:white;

    top:220px;
}}

.camera {{

    position:absolute;

    left:420px;
    top:150px;

    width:120px;
    height:140px;

    border:3px dashed cyan;

    border-radius:15px;

    text-align:center;

    padding-top:50px;

    color:white;

    background:rgba(0,255,255,0.05);
}}

.led {{

    position:absolute;

    left:560px;
    top:195px;

    width:35px;
    height:35px;

    border-radius:50%;

    background:{led_color};

    box-shadow:0px 0px 25px {led_color};
}}

.sensor-body {{

    position:absolute;

    left:250px;
    top:215px;

    width:45px;
    height:90px;

    background:#1a1a1a;

    border-radius:10px;

    border:3px solid #666;
}}

.sensor-led {{

    position:absolute;

    top:18px;
    left:8px;

    width:20px;
    height:20px;

    border-radius:50%;

    background:{sensor_color};

    box-shadow:0px 0px 20px {sensor_color};
}}

.status {{

    position:absolute;

    top:15px;
    right:15px;

    width:25px;
    height:25px;

    border-radius:50%;

    background:{status_color};

    box-shadow:0px 0px 20px {status_color};
}}

.panel {{

    position:absolute;

    top:15px;
    left:50%;

    transform:translateX(-50%);

    width:320px;
    height:50px;

    border-radius:12px;

    background:{panel_color};

    text-align:center;

    line-height:50px;

    font-weight:bold;

    color:white;
}}

</style>

<div class="conveyor">

<div class="status"></div>

<div class="panel">
    {panel_text}
</div>

<!-- INDUSTRIAL ZONES -->

<div style="
    position:absolute;
    top:80px;
    left:0px;
    width:100%;
    display:flex;
    justify-content:space-around;
    z-index:5;
">

    <div style="
        width:22%;
        text-align:center;
        padding:10px;
        border:2px solid #00ffaa;
        border-radius:10px;
        background:rgba(0,255,170,0.08);
        color:#00ffaa;
        font-weight:bold;
    ">
        📥 FEEDING
    </div>

    <div style="
        width:22%;
        text-align:center;
        padding:10px;
        border:2px solid #00ccff;
        border-radius:10px;
        background:rgba(0,200,255,0.08);
        color:#00ccff;
        font-weight:bold;
    ">
        🤖 AI INSPECTION
    </div>

    <div style="
        width:22%;
        text-align:center;
        padding:10px;
        border:2px solid orange;
        border-radius:10px;
        background:rgba(255,165,0,0.08);
        color:orange;
        font-weight:bold;
    ">
        ⚙️ SORTING
    </div>

    <div style="
        width:22%;
        text-align:center;
        padding:10px;
        border:2px solid #ff44aa;
        border-radius:10px;
        background:rgba(255,68,170,0.08);
        color:#ff44aa;
        font-weight:bold;
    ">
        📦 OUTPUT
    </div>

</div>

<!-- SENSOR -->

<div class="sensor-body">
    <div class="sensor-led"></div>
</div>

<!-- CAMERA -->

<div class="camera">
    📷 AI CAMERA
</div>

<!-- AI LED -->

<div class="led"></div>

"""

# =====================================
# PRODUCTS
# =====================================

for p in st.session_state.products:

    color = p.get("color", "#00cfff")

    left_pos = p["x"] * 90

    confidence = random.randint(92, 99)

    label = "GOOD"

    label_color = "#00ff99"

    if p.get("defective"):

        label = "DEFECT"

        label_color = "red"

        confidence = random.randint(85, 95)

    html += f"""

    <div class="product"
         style="
            left:{left_pos}px;
            background:{color};
            box-shadow:0px 0px 20px {color};
         ">

         {product_icon}

    </div>

    """

    # =================================
    # AI BOUNDING BOX
    # =================================

    if 4 <= p["x"] <= 6:

        html += f"""

        <div style="
            position:absolute;

            left:{left_pos - 5}px;
            top:215px;

            width:80px;
            height:80px;

            border:3px solid {label_color};

            border-radius:10px;

            box-shadow:
                0px 0px 20px {label_color};

            z-index:20;
        ">

            <div style="
                background:{label_color};

                color:white;

                padding:2px;

                font-size:12px;

                font-weight:bold;

                text-align:center;
            ">

                {label} {confidence}%

            </div>

        </div>

        """

html += "</div>"

# =====================================
# LAYOUT
# =====================================

col1, col2 = st.columns([4,1])

with col1:

    components.html(
        html,
        height=440
    )

with col2:

    st.subheader("📊 PRODUCTION")

    st.metric("Total", st.session_state.total)

    st.metric("Good", st.session_state.good)

    st.metric("Defects", st.session_state.bad)

    st.divider()

    st.subheader(" AI HISTORY")

    for item in st.session_state.history:

        result_color = "#00ff99"

        if item["result"] == "DEFECT":
            result_color = "red"

        st.markdown(f"""
        <div style="
            background:#111;
            padding:10px;
            border-radius:10px;
            margin-bottom:10px;
            border-left:5px solid {result_color};
        ">

        <div style="font-size:18px;">
            {item["product"]}
        </div>

        <div style="
            color:{result_color};
            font-weight:bold;
        ">
            {item["result"]}
        </div>

        <div>
            🎯 {item["confidence"]}
        </div>

        <div style="
            color:gray;
            font-size:12px;
        ">
            ⏰ {item["time"]}
        </div>

        </div>
        """, unsafe_allow_html=True)

# =====================================
# REFRESH
# =====================================

if st.session_state.running:

    time.sleep(0.4)

    st.rerun()