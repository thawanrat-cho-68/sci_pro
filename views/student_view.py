from pydoc import doc

import streamlit as st

# ฟังก์ชันหลักที่ระบบเรียกหาในไฟล์ main.py
def render_student_page():
    st.title("📊 สรุปภาพรวมโครงการ") # หัวข้อหน้า
    render_dashboard() 
def render_dashboard():
    # 1. ล้างค่าใหม่ทั้งหมด (ป้องกันเศษขยะจากโค้ดเก่า)
    rows_content = "" 

    # 2. สร้างแถวตาราง (ห้ามมี st.button หรือ st.columns อยู่ในลูปนี้เด็ดขาด)
    for doc in st.session_state.documents:
        # กำหนดสีจุดสถานะ
            dot_color = "#4ade80" if doc['status'] == "อนุมัติ" else "#ef4444" if doc['status'] == "แก้ไข" else "#fbbf24"
        
        # จัดการข้อความหมายเหตุ (ถ้ามี)
            reason_text = ""
            if doc['status'] == "แก้ไข" and doc.get('comment'):
                reason_text = f"<br><small style='color: #ef4444;'>หมายเหตุ: {doc['comment']}</small>"
        
        # ประกอบร่าง HTML (เช็ก Tag <tr> <td> ให้เปิด-ปิดครบ)
            if rows_content:
        # ต้องมี <table> และ <tbody> ครอบ rows_content เสมอ
                full_html = f"""
        <table>
            <thead>
                <tr>
                    <th>ชื่อโครงการ</th>
                    <th>ประเภท</th>
                    <th>วันที่ส่ง</th>
                    <th>สถานะ</th>
                </tr>
            </thead>
            <tbody>
                {rows_content}
            </tbody>
        </table>
        """
                st.markdown(full_html, unsafe_allow_html=True)
    else:
        st.info("📌 ยังไม่มีข้อมูลโครงการในระบบ")

    # 3. คำสั่ง "แสดงผล" (หัวใจหลักที่ทำให้ตารางปรากฏ)
    # ต้องอยู่นอก for loop และเยื้องมาทางซ้ายสุดของฟังก์ชัน
    if rows_content:
        full_html = f"""
        <table>
            <thead>
                <tr>
                    <th>ชื่อโครงการ</th>
                    <th>ประเภท</th>
                    <th>วันที่ส่ง</th>
                    <th>สถานะ</th>
                </tr>
            </thead>
            <tbody>
                {rows_content}
            </tbody>
        </table>
        """
        st.markdown(full_html, unsafe_allow_html=True)
    else:
        st.info("📌 ยังไม่มีข้อมูลโครงการในระบบ")

    # 4. ส่วนปุ่มแก้ไข (แยกออกมาไว้ใต้ตารางชัดเจน)
    render_edit_section() # แยกฟังก์ชันออกมาเพื่อไม่ให้ตีกับตาราง

def render_edit_section():
    fix_list = [d['name'] for d in st.session_state.documents if d['status'] == "แก้ไข"]
    if fix_list:
        st.write("---")
        st.subheader("📝 แก้ไขโครงการที่ได้รับแจ้ง")
        col_select, col_btn = st.columns([3, 1])
        with col_select:
            target = st.selectbox("เลือกโครงการที่ต้องการปรับปรุง", fix_list, label_visibility="collapsed")
        with col_btn:
            if st.button("ดำเนินการแก้ไข", use_container_width=True):
                st.session_state.edit_mode = True
                st.session_state.edit_target = target
                st.session_state.page = "จัดการเอกสาร"
                st.rerun()
    col1, col2 = st.columns([8, 2])
    with col2:
        if st.button("➕ สร้างโครงการ", use_container_width=True):
            st.session_state.page = "จัดการเอกสาร"
            st.rerun()
    
    # แสดงตารางสรุปโครงการ



from datetime import datetime

def render_form():
    # 1. ต้องครอบด้วยฟังก์ชัน render_form() เสมอเพื่อให้ระบบเรียกใช้ได้

    # เช็กว่าเป็นการแก้ไขโครงการเดิมหรือไม่
    default_name = ""
    if st.session_state.get('edit_mode') and st.session_state.get('edit_target'):
        default_name = st.session_state.edit_target
    
    
    with st.form("project_form", clear_on_submit=True):
        p_name = st.text_input("ชื่อโครงการ")
        p_type = st.selectbox("ประเภท", ["โครงการ", "กิจกรรม", "สัมมนา"])
        
        # --- จุดที่หายไป: ต้องมีช่องรับวันที่ เพื่อให้ project_date มีตัวตน ---
        project_date = st.date_input("วันที่จัดกิจกรรม", value=datetime.now())
        # -----------------------------------------------------------
        
        p_file = st.file_uploader("แนบรายละเอียดโครงการ (PDF)", type=['pdf'])
        submit_button = st.form_submit_button("🚀 ส่งโครงการ")
        
        if submit_button:
            if p_name and p_file:
                new_doc = {
                    "name": p_name,
                    "type": p_type,
                    "date": project_date.strftime("%d/%m/%Y"), # ตอนนี้จะไม่เหลืองแล้วเพราะมีตัวแปรด้านบน
                    "status": "รอตรวจ",
                    "pdf_data": p_file.getvalue(),
                    "file_name": p_file.name
                }
                st.session_state.documents.insert(0, new_doc)
                st.success("ส่งโครงการเรียบร้อยแล้ว!")
                
                # เปลี่ยนหน้ากลับไปแดชบอร์ดตามสั่ง
                st.session_state.page = "ผลตรวจเอกสาร"
                st.rerun()
            else:
                st.error("กรุณากรอกข้อมูลให้ครบถ้วนและแนบไฟล์ PDF")
            
                

def render_staff_dashboard():
    # --- ส่วนที่ 1: หัวข้อ ---
    pending_list = [d for d in st.session_state.documents if d['status'] == "รอตรวจ"]
    st.markdown(f"""
        <div style='margin-bottom: 20px;'>
            <h2 style='color: #0b1a71;'>📋 ระบบตรวจสอบเอกสาร (เจ้าหน้าที่)</h2>
            <p style='font-size: 16px;'>โครงการที่รอการตรวจสอบทั้งหมด: <b style='color: #fbbf24;'>{len(pending_list)}</b> รายการ</p>
        </div>
    """, unsafe_allow_html=True)

    # --- ส่วนที่ 2: วาดตาราง (ต้องเติมบรรทัดนี้ลงไปเพื่อให้ตารางแสดงผล) ---
    render_staff_table() 

    # --- ส่วนที่ 3: ตรวจสอบรายละเอียด ---
    st.write("---")
    st.markdown("### 🔍 ตรวจสอบรายละเอียดโครงการ")
    
    if pending_list:
        # ดึงรายชื่อโครงการที่รอตรวจมาให้เลือก
        names = [d['name'] for d in pending_list]
        selected_name = st.selectbox("เลือกโครงการที่ส่งมา", names, label_visibility="collapsed")
        
        # ค้นหาข้อมูลโครงการ
        doc = next(item for item in st.session_state.documents if item['name'] == selected_name)
        
        st.markdown(f"""
            <div class='content-card' style='padding: 20px; border-left: 5px solid #0b1a71;'>
                <h4 style='margin-top:0;'>กำลังตรวจสอบ: {doc['name']}</h4>
                <p>ประเภท: {doc['type']} | วันที่ส่ง: {doc['date']}</p>
                <p>📄 ไฟล์แนบ: <a href='#'>รายละเอียด.pdf</a></p>
            </div>
        """, unsafe_allow_html=True)
        
        # ปุ่มจัดการสถานะ
        col1, col2, _ = st.columns([2, 2, 6])
        with col1:
            if st.button("✅ อนุมัติ", use_container_width=True):
                update_status(selected_name, "อนุมัติ")
        with col2:
            if st.button("❌ ให้แก้ไข", use_container_width=True):
                update_status(selected_name, "แก้ไข")
    else:
        st.success("🎉 ไม่มีโครงการค้างตรวจในขณะนี้")

def render_staff_table():
    # ฟังก์ชันวาดตารางแบบบรรทัดเดียว (กันก้อนสีเทา)
    rows = ""
    for d in st.session_state.documents:
        dot = "#4ade80" if d['status'] == "อนุมัติ" else "#ef4444" if d['status'] == "แก้ไข" else "#fbbf24"
        rows += f"<tr><td>{d['name']}</td><td>{d['type']}</td><td>{d['date']}</td><td><div style='display:flex;align-items:center;justify-content:space-between;'>{d['status']}<span class='status-dot' style='background-color:{dot};'></span></div></td></tr>"
    
    html = f"<div class='content-card'><table><thead><tr><th>ชื่อโครงการ</th><th>ประเภท</th><th>วันที่ส่ง</th><th>สถานะ</th></tr></thead><tbody>{rows}</tbody></table></div>"
    st.markdown(html, unsafe_allow_html=True)

def update_status(name, new_status):
    for d in st.session_state.documents:
        if d['name'] == name:
            d['status'] = new_status
            st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)
    if st.button("⬅️ กลับหน้าหลัก"):
        st.session_state.page = "ผลตรวจเอกสาร"
        st.rerun()