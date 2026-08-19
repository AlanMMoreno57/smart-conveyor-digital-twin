# Smart Conveyor Digital Twin V5
# Banda sincronizada con motor
# Productos salen desde una máquina
# Velocidad ajustable
# Pistón y LED

import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import plotly.express as px
import random
import time
from datetime import datetime

st.set_page_config(page_title="Smart Conveyor Digital Twin V5", page_icon="🏭", layout="wide")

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

st.markdown("""
<style>
.stApp{
background:linear-gradient(180deg,#020b16,#041427,#081d36);
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:

    st.title("⚙️ CONTROL CENTER")

    st.session_state.running = st.toggle(
        "Motor Conveyor",
        value=st.session_state.running
    )

    speed = st.slider(
        "Speed",
        1,
        10,
        5
    )

    mode = st.radio(
        "Mode",
        ["Automatic","Manual"]
    )

    product_type = st.selectbox(
        "Product",
        [
            "📦 Box",
            "🍾 Bottle",
            "⚙️ Gear",
            "🥔 Potato"
        ]
    )

    generate = st.button("➕ Generate Product") if mode == "Manual" else False

icon = product_type.split()[0]

if (mode=="Automatic" and st.session_state.running and len(st.session_state.products)<5) or generate:

    st.session_state.products.append({
        "x":-3,
        "defective":random.choice([False,False,True]),
        "detected":False,
        "result":"",
        "confidence":0
    })

if st.session_state.running:
    for p in st.session_state.products:
        p["x"] += 1

CAMERA_POS = 4

for p in st.session_state.products[:]:

    if p["x"] == CAMERA_POS and not p["detected"]:

        p["detected"] = True

        result = "DEFECT" if p["defective"] else "GOOD"

        conf = random.randint(85,95) if p["defective"] else random.randint(92,99)

        p["result"] = result
        p["confidence"] = conf

        st.session_state.total += 1

        if result == "GOOD":
            st.session_state.good += 1
        else:
            st.session_state.bad += 1

        st.session_state.history.insert(0,{
            "product":product_type,
            "result":result,
            "confidence":f"{conf}%",
            "time":datetime.now().strftime("%H:%M:%S")
        })

    if p["x"] > 13:
        st.session_state.products.remove(p)

quality = round((st.session_state.good/max(st.session_state.total,1))*100,1)
availability = 98.5
oee = round((quality*availability)/100,1)

st.title("🏭 SMART CONVEYOR DIGITAL TWIN V5")

a,b,c,d,e,f = st.columns(6)

a.metric("Total", st.session_state.total)
b.metric("Good", st.session_state.good)
c.metric("Defect", st.session_state.bad)
d.metric("Quality", f"{quality}%")
e.metric("Availability", f"{availability}%")
f.metric("OEE", f"{oee}%")

belt_state = "running" if st.session_state.running else "paused"

piston_led = "#333"
piston_extension = 0

for p in st.session_state.products:
    if p["detected"] and p["result"] == "DEFECT" and p["x"] >= 7:
        piston_led = "red"
        piston_extension = 40

html = f"""
<style>

.belt{{

position:relative;
height:560px;

background:linear-gradient(
180deg,
#555,
#222
);

border-radius:20px;
overflow:hidden;

border:4px solid #777;
}}

.belt::before{{

content:"";

position:absolute;

width:200%;
height:100%;

background-image:
repeating-linear-gradient(
90deg,
transparent 0px,
transparent 30px,
rgba(255,255,255,.08) 35px,
transparent 40px
);

animation:beltMove .8s linear infinite;
animation-play-state:{belt_state};
}}

@keyframes beltMove{{

from{{transform:translateX(-80px);}}

to{{transform:translateX(0px);}}

}}

</style>

<div class='belt'>

<div style='
position:absolute;
left:10px;
top:180px;

width:120px;
height:160px;

background:#333;
border:3px solid #777;

border-radius:10px;

color:white;
font-size:60px;
text-align:center;
line-height:160px;
z-index:30;
'>

🏭

</div>

<div style='
position:absolute;
left:320px;
top:100px;

width:180px;
height:220px;

border:3px solid cyan;

color:white;

text-align:center;

padding-top:90px;
z-index:20;
'>

📷 AI CAMERA

</div>

<div style='
position:absolute;

left:835px;
top:150px;

width:25px;
height:25px;

border-radius:50%;

background:{piston_led};

box-shadow:0 0 20px {piston_led};
z-index:30;
'></div>

<div style='
position:absolute;

left:820px;
top:180px;

width:{60+piston_extension}px;
height:120px;

background:silver;

border:2px solid white;

border-radius:8px;
z-index:30;
'></div>

<div style='
position:absolute;
left:950px;
top:180px;

width:120px;
height:80px;

background:#0a6620;

border:2px solid lime;

color:white;

text-align:center;
line-height:80px;
font-weight:bold;
'>GOOD</div>

<div style='
position:absolute;
left:950px;
top:340px;

width:120px;
height:80px;

background:#7a1010;

border:2px solid red;

color:white;

text-align:center;
line-height:80px;
font-weight:bold;
'>DEFECT</div>
"""

for p in st.session_state.products:

    left = 100 + (p["x"] * 90)

    top_pos = 260

    if p["detected"] and p["result"] == "DEFECT" and p["x"] >= 7:

        offset = (p["x"] - 7) * 25

        top_pos = 260 + offset

    if not p["detected"]:
        color = "#666"

    elif p["result"] == "GOOD":
        color = "#00ff66"

    else:
        color = "#ff3333"

    html += f"""
    <div style='
    position:absolute;

    left:{left}px;
    top:{top_pos}px;

    width:70px;
    height:70px;

    background:{color};

    border-radius:10px;

    text-align:center;

    line-height:70px;

    font-size:32px;
    z-index:40;
    '>

    {icon}

    </div>
    """

    if p["detected"]:

        box_color = "lime" if p["result"] == "GOOD" else "red"

        html += f"""
        <div style='
        position:absolute;

        left:{left}px;
        top:{top_pos-5}px;

        width:80px;
        height:80px;

        border:3px solid {box_color};
        z-index:45;
        '>

        <div style='
        background:{box_color};
        color:white;
        text-align:center;
        font-size:12px;
        '>

        {p["result"]} {p["confidence"]}%

        </div>

        </div>
        """

html += "</div>"

components.html(html, height=580)

c1,c2 = st.columns(2)

with c1:
    fig = px.pie(
        names=["GOOD","DEFECT"],
        values=[max(st.session_state.good,1),max(st.session_state.bad,1)],
        hole=.6
    )
    fig.update_layout(template="plotly_dark")
    st.plotly_chart(fig, use_container_width=True)

with c2:
    st.subheader("AI History")
    st.dataframe(
        pd.DataFrame(st.session_state.history),
        use_container_width=True
    )

refresh = {
1:1.5,
2:1.2,
3:1.0,
4:0.8,
5:0.6,
6:0.5,
7:0.4,
8:0.3,
9:0.2,
10:0.1
}

if st.session_state.running:
    time.sleep(refresh[speed])
    st.rerun()


