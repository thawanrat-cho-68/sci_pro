import streamlit as st

# ฟังก์ชันที่ 1: วาดแค่แถบสีน้ำเงินกับชื่อคณะ
def render_header_only():
    st.markdown("""
        <div class="custom-header">
            <div class="header-text">
                <div style='font-size: 26px; font-weight: 700;'>คณะวิทยาศาสตร์</div>
                <div style='font-size: 18px; font-weight: 300; opacity: 0.9;'>Faculty of Science</div>
            </div>
            <div class="header-menu-icon">☰</div>
        </div>
    """, unsafe_allow_html=True)

# ฟังก์ชันที่ 2: วาดเฉพาะปุ่มเมนูเจ้าหน้าที่
def render_nav_buttons():
    cols = st.columns([1.5, 1.5, 3, 1, 2])
    with cols[0]:
        if st.button("ผลตรวจเอกสาร"): st.session_state.page = "ผลตรวจเอกสาร"; st.rerun()
   
def render_nav_buttons():
    cols = st.columns([1.5, 1.5, 3, 1, 2])
    with cols[0]:
        # เพิ่ม key="nav_dashboard"
        if st.button("ผลตรวจเอกสาร", key="nav_dashboard"): 
            st.session_state.page = "ผลตรวจเอกสาร"
            st.rerun()
    