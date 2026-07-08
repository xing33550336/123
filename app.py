import random
import time
from datetime import datetime

import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="NOVA // 星舰控制台",
    page_icon="🛸",
    layout="wide",
    initial_sidebar_state="expanded",
)

NEON = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;900&family=Share+Tech+Mono&display=swap');

.stApp {
    background:
        radial-gradient(circle at 20% 20%, rgba(0,255,255,0.08), transparent 40%),
        radial-gradient(circle at 80% 0%, rgba(255,0,200,0.10), transparent 45%),
        linear-gradient(160deg, #03040f 0%, #070b1f 55%, #01020a 100%);
    color: #cdfaff;
    font-family: 'Share Tech Mono', monospace;
}
h1, h2, h3 {
    font-family: 'Orbitron', sans-serif !important;
    letter-spacing: 2px;
    color: #66f6ff !important;
    text-shadow: 0 0 12px rgba(0,240,255,0.7), 0 0 30px rgba(0,150,255,0.35);
}
.hero {
    border: 1px solid rgba(0,240,255,0.35);
    border-radius: 18px;
    padding: 28px 34px;
    background: linear-gradient(135deg, rgba(0,60,90,0.35), rgba(40,0,70,0.25));
    box-shadow: 0 0 40px rgba(0,200,255,0.15), inset 0 0 30px rgba(0,150,255,0.08);
    margin-bottom: 18px;
}
.hero .tag {
    color:#ff5cf4; letter-spacing:6px; font-size:0.8rem; text-transform:uppercase;
}
.panel {
    border:1px solid rgba(0,240,255,0.20);
    border-radius:14px; padding:16px 20px;
    background:rgba(4,12,28,0.55);
    box-shadow:inset 0 0 20px rgba(0,120,200,0.10);
}
div[data-testid="stMetricValue"] { color:#7dffcf; text-shadow:0 0 10px rgba(0,255,180,0.6); }
div[data-testid="stMetric"] {
    border:1px solid rgba(0,240,255,0.25); border-radius:12px;
    padding:10px 14px; background:rgba(0,20,40,0.4);
}
section[data-testid="stSidebar"] {
    background:linear-gradient(180deg,#04061a,#02030c);
    border-right:1px solid rgba(0,240,255,0.25);
}
.stButton>button {
    font-family:'Orbitron',sans-serif; letter-spacing:2px;
    color:#03121a; background:linear-gradient(90deg,#00f0ff,#7b5cff);
    border:none; border-radius:10px; font-weight:700;
    box-shadow:0 0 18px rgba(0,240,255,0.5);
}
.stButton>button:hover { box-shadow:0 0 28px rgba(0,240,255,0.9); color:#000; }
.stProgress > div > div > div { background:linear-gradient(90deg,#00f0ff,#ff5cf4); }
</style>
"""
st.markdown(NEON, unsafe_allow_html=True)


def boot_sequence():
    with st.status("初始化 NOVA 核心...", expanded=True) as status:
        steps = [
            "校准量子陀螺仪...",
            "同步曲速反应堆...",
            "加载星图数据库...",
            "建立超光速通讯链路...",
            "生命维持系统在线...",
        ]
        bar = st.progress(0)
        for i, s in enumerate(steps):
            st.write(f"» {s}")
            time.sleep(0.35)
            bar.progress((i + 1) / len(steps))
        status.update(label="NOVA 核心已就绪 ✅", state="complete", expanded=False)


with st.sidebar:
    st.markdown("## ⚙ 舰桥控制")
    ship = st.selectbox("星舰型号", ["NOVA-7 曲速巡洋舰", "Aegis 泰坦级", "Nyx 侦察艇"])
    warp = st.slider("曲速因子", 1.0, 9.9, 6.5, 0.1)
    shields = st.slider("护盾功率 %", 0, 100, 78)
    life_support = st.toggle("生命维持", value=True)
    ai_mode = st.radio("AI 人格", ["守护者", "探索者", "战术者"], horizontal=True)
    st.divider()
    if st.button("🚀 引擎点火 / 系统自检", use_container_width=True):
        boot_sequence()

st.markdown(
    f"""
<div class="hero">
  <div class="tag">STARSHIP OPERATIONS CONSOLE</div>
  <h1>🛸 NOVA 星舰控制台</h1>
  <p>舰船：<b>{ship}</b> &nbsp;·&nbsp; 星历 {datetime.now():%Y.%m.%d %H:%M:%S} &nbsp;·&nbsp; AI 模式：<b>{ai_mode}</b></p>
</div>
""",
    unsafe_allow_html=True,
)

c1, c2, c3, c4 = st.columns(4)
c1.metric("曲速因子", f"{warp:.1f}", f"{warp - 6.5:+.1f}")
c2.metric("护盾完整度", f"{shields}%", f"{shields - 78:+d}%")
c3.metric("反物质储量", f"{random.randint(60, 99)}%", f"{random.randint(-3, 4):+d}%")
c4.metric("船员生命体征", "在线" if life_support else "警告", "稳定" if life_support else "-")

tab1, tab2, tab3 = st.tabs(["📡 传感器阵列", "🌌 星图导航", "🤖 AI 通讯"])

with tab1:
    st.subheader("深空传感器读数")
    t = np.linspace(0, 6 * np.pi, 400)
    df = pd.DataFrame(
        {
            "引力波": np.sin(t) * warp + np.random.randn(400) * 0.3,
            "中微子流": np.cos(t * 0.7) * (shields / 20),
            "曲速尾迹": np.sin(t * 1.3) * np.cos(t * 0.4) * 3,
        }
    )
    st.line_chart(df, height=320)
    st.caption("实时子空间波动监测 · 数据每次刷新重新采样")

with tab2:
    st.subheader("附近星域坐标")
    center = [random.uniform(-30, 30), random.uniform(100, 140)]
    stars = pd.DataFrame(
        np.random.randn(300, 2) / [12, 12] + center,
        columns=["lat", "lon"],
    )
    st.map(stars, zoom=3)
    st.caption("★ 每个光点代表一个已探测天体")

with tab3:
    st.subheader(f"NOVA·AI [{ai_mode}]")
    if "log" not in st.session_state:
        st.session_state.log = [
            ("assistant", "你好，舰长。NOVA 在线，等待指令。")
        ]
    for role, msg in st.session_state.log:
        with st.chat_message(role, avatar="🧑‍🚀" if role == "user" else "🛰"):
            st.write(msg)

    replies = {
        "守护者": "舰长，护盾与生命维持为最高优先级，我建议降低曲速以保全船员。",
        "探索者": "前方 3.2 光年处检测到未知信号源，是否设定新航向？",
        "战术者": "武器系统已预热，锁定潜在威胁，等待您的开火授权。",
    }
    if prompt := st.chat_input("向 NOVA 下达指令..."):
        st.session_state.log.append(("user", prompt))
        st.session_state.log.append(("assistant", replies[ai_mode]))
        st.rerun()

st.divider()
st.caption("NOVA Console · 由 Streamlit 驱动 · 依赖使用 uv 管理")
