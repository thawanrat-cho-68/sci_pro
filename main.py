import streamlit as st
from styles import apply_custom_css
from components.navigation import render_header_only, render_nav_buttons
from views import student_view, staff_view

# 1. ตั้งค่าพื้นฐาน (คงเดิม)
st.set_page_config(page_title="ระบบกิจกรรม", layout="wide", initial_sidebar_state="collapsed")

# 2. จัดการ Session State (คงเดิม)
if 'documents' not in st.session_state:
    st.session_state.documents = [] # ต้องมีบรรทัดนี้เพื่อจองพื้นที่เก็บข้อมูล
    st.session_state.documents = [
        {"id": 1, "name": "ค่ายอาสา", "type": "โครงการ", "date": "01/01/2026", "status": "อนุมัติ"},
        {"id": 2, "name": "กีฬาสี", "type": "กิจกรรม", "date": "01/01/2026", "status": "แก้ไข"},
    ]
if 'page' not in st.session_state: st.session_state.page = "ผลตรวจเอกสาร"

# 3. ส่วนแสดงผล Header และตัวเลือกสิทธิ์
apply_custom_css()
render_header_only() # แถบสีน้ำเงินชื่อคณะอยู่ที่เดิมเสมอ

# เพิ่มช่องเลือกสิทธิ์ (Role Selection) 
# วางไว้ใน Column เพื่อไม่ให้รบกวนดีไซน์หลัก

_, col_role = st.columns([8, 2])
with col_role:
    selected_role = st.selectbox(
        "สิทธิ์การใช้งาน", 
        ["นักศึกษาสโมสร", "เจ้าหน้าที่"], 
        key="role", 
        label_visibility="collapsed"
    )

# 2. เช็กว่าบทบาทปัจจุบัน (selected_role) ต่างจากบทบาทล่าสุดที่บันทึกไว้หรือไม่
if "last_role" not in st.session_state:
    st.session_state.last_role = selected_role

if selected_role != st.session_state.last_role:
    # ถ้ามีการเปลี่ยนบทบาท ให้บังคับหน้ากลับไปที่ "ผลตรวจเอกสาร" เสมอ
    st.session_state.page = "ผลตรวจเอกสาร"
    st.session_state.last_role = selected_role # อัปเดตบทบาทล่าสุด
    st.rerun()
# ถ้าเป็นเจ้าหน้าที่ ให้แสดงปุ่มเมนูเพิ่มเติมใต้ Selectbox
# ... (ข้อ 1-3 ของคุณคงเดิม) ...

# 4. ส่วนควบคุมการแสดงผลตามบทบาทและหน้าเพจ
# ใช้สิทธิ์จาก st.session_state.role ที่เลือกจาก selectbox ด้านบน

if st.session_state.page == "ผลตรวจเอกสาร":
    if st.session_state.role == "นักศึกษาสโมสร":
        # เรียกแค่นี้พอ! ห้ามสั่ง render_dashboard ซ้ำข้างนอกเด็ดขาด
        student_view.render_student_page()
    else:
        render_nav_buttons()
        staff_view.render_staff_dashboard()
elif st.session_state.page == "จัดการเอกสาร":
    if st.session_state.role == "นักศึกษาสโมสร":
        # หน้าฟอร์มกรอกข้อมูล/แก้ไข ของสโมสร
        student_view.render_form()
    else:
        # กรณีเจ้าหน้าที่หลุดเข้ามาหน้านี้ (แสดงเมนูก่อนเสมอ)
        render_nav_buttons()
        student_view.render_form()

