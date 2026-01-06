import json
import streamlit as st

st.set_page_config(layout="wide")
st.title("Switch365 – Rack & Port Görselleştirme")

with open("sample_topology.json", "r", encoding="utf-8") as f:
    data = json.load(f)

VLAN_COLORS = {
    10: "#e74c3c",
    20: "#3498db",
    30: "#2ecc71"
}

def port_color(vlan):
    return VLAN_COLORS.get(vlan, "#7f8c8d")

if "selected" not in st.session_state:
    st.session_state.selected = None

for chassis in data["chassis"]:
    st.subheader(f"{chassis['name']} – {chassis['location']}")

    for slot in chassis["slots"]:
        st.markdown(f"### {slot['module_name']}")

        ports = slot["ports"]
        rows = [ports[i:i+24] for i in range(0, len(ports), 24)]

        for row in rows:
            cols = st.columns(len(row))
            for i, port in enumerate(row):
                color = port_color(port["vlan_id"])
                with cols[i]:
                    if st.button(
                        f"{port['port_no']}",
                        key=f"{chassis['id']}-{slot['id']}-{port['port_no']}"
                    ):
                        st.session_state.selected = port

                    st.markdown(
                        f"""
                        <div style="
                            height:10px;
                            background:{color};
                            border-radius:4px;
                            margin-top:2px;"></div>
                        """,
                        unsafe_allow_html=True
                    )

if st.session_state.selected:
    p = st.session_state.selected
    st.sidebar.header("Port Detayları")
    st.sidebar.write("Port:", p["port_no"])
    st.sidebar.write("VLAN:", p["vlan_id"])
    st.sidebar.write("Cihaz:", p["endpoint"]["device_name"])
    st.sidebar.write("IP:", p["endpoint"]["ip"])
