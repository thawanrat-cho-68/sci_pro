import streamlit as st

def apply_custom_css():
    st.markdown("""
    <style>
    /* ปรับแต่งปุ่มอนุมัติ (สีเขียว ตัวหนังสือขาว) */
    div.stButton > button[key="staff_approve"] {
        background-color: #28a745 !important;
        color: white !important;
        border: none !important;
    }
    /* ปรับแต่งปุ่มแก้ไข (สีแดง ตัวหนังสือขาว) */
    div.stButton > button[key="staff_edit"] {
        background-color: #dc3545 !important;
        color: white !important;
        border: none !important;
    }
    /* เอฟเฟกต์เมื่อเอาเมาส์ไปวาง (Hover) */
    div.stButton > button[key="staff_approve"]:hover {
        background-color: #218838 !important;
        color: white !important;
    }
    div.stButton > button[key="staff_edit"]:hover {
        background-color: #c82333 !important;
        color: white !important;
    }
    </style>
""", unsafe_allow_html=True)
    st.markdown("""
    <style>
    /* 1. ซ่อนส่วนเกินระบบเหมือนเดิม */
    header[data-testid="stHeader"], [data-testid="stSidebar"], 
    button[data-testid="stSidebarCollapse"], [data-testid="stStatusWidget"] {
        display: none !important;
    }
    
    .stApp { background-color: #f8fafc !important; }
    .block-container { padding: 0 !important; max-width: 100% !important; }

    /* 2. แก้ไข Header ให้ชิดขอบ (Left-Right) */
    .custom-header {
        background-color: #0b1a71;
        height: 110px;
        width: 100%;
        display: flex;
        justify-content: space-between; /* ผลักข้อความไปซ้าย ผลักเมนูไปขวา */
        align-items: center;
        padding: 0 7%; /* เว้นระยะจากขอบซ้าย-ขวา 7% ให้ตรงกับขอบตาราง */
        color: white;
    }
    
    .header-text {
        text-align: left; /* จัดตัวหนังสือชิดซ้าย */
    }

    .header-menu-icon {
        font-size: 32px !important;
        cursor: pointer;
        /* ไม่ต้องใช้ position absolute แล้วเพื่อให้ flexbox จัดการเอง */
    }

    /* 3. ส่วนตารางกึ่งกลางหน้าจอ */
    .content-card {
        background-color: white;
        padding: 40px;
        border-radius: 20px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.05);
        width: 86%; /* ปรับความกว้างให้สัมพันธ์กับ Padding ของ Header */
        max-width: 1200px;
        margin: 30px auto;
    }
    
    table { width: 100%; border-collapse: collapse; }
    th { border-bottom: 2px solid #eee; padding: 15px; text-align: left; }
    td { border-bottom: 1px solid #f9f9f9; padding: 18px 15px; text-align: left; }

    .status-dot {
        height: 16px; width: 16px; border-radius: 50%;
        display: inline-block; margin-left: 10px; vertical-align: middle;
    }
    </style>
    """, unsafe_allow_html=True)