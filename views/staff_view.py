import streamlit as st

def render_nav_buttons():
    cols = st.columns([1.5, 1.5, 3, 1, 2])
    with cols[0]:
        if st.button("ผลตรวจเอกสาร", key="nav_dash"): 
            st.session_state.page = "ผลตรวจเอกสาร"
            st.rerun()
    with cols[1]:
        if st.button("จัดการเอกสาร", key="nav_man"): 
            st.session_state.page = "จัดการเอกสาร"
            st.rerun()

def render_staff_dashboard():
    # 1. เตรียมข้อมูลพื้นฐาน
    pending_list = [d for d in st.session_state.documents if d['status'] == "รอตรวจ"]
    
    # 2. หัวข้อระบบ (ย้ายมาไว้ด้านบนให้ชัดเจน)
    st.markdown(f"<h2 style='color: #1d4ed8;'>📋 ผลการตรวจสอบเอกสาร (เจ้าหน้าที่)</h2>", unsafe_allow_html=True)
    st.write(f"รายการรอตรวจ: **{len(pending_list)}** รายการ")
    
    # 3. วาดตารางภาพรวม
    render_staff_table() 

    st.write("---")
    st.subheader("🔍 ตรวจสอบรายละเอียดโครงการ")
    
    if pending_list:
        names = [d['name'] for d in pending_list]
        selected_name = st.selectbox("เลือกโครงการ", names, label_visibility="collapsed")
        
        # --- จุดแก้ไขที่ 1: ต้องหา 'doc' ให้เจอก่อนจะเรียกใช้ด้านล่าง ---
        doc = next(item for item in st.session_state.documents if item['name'] == selected_name)
        st.markdown(f"📌 **โครงการ:** {doc['name']}")

        # 3. วางปุ่ม PDF ตรงนี้ (หลังจากที่มีตัวแปร doc แล้ว)
        if "pdf_data" in doc and doc["pdf_data"]:
            st.download_button(
                label="📄 คลิกเพื่อเปิดดูรายละเอียด (PDF)",
                data=doc["pdf_data"],
                file_name=doc["file_name"],
                mime="application/pdf",
                use_container_width=True,
                key=f"view_pdf_{doc['name']}" 
            )
        
        # --- จุดแก้ไขที่ 2: ช่องกรอกเหตุผล (ต้องวางหลังประกาศ doc แล้วเท่านั้น) ---
        comment = st.text_area("ระบุเหตุผลที่ให้แก้ไข (ถ้ามี)", key=f"comment_{doc['name']}")
        # -------------------------------------------------------

        # ปุ่มจัดการสถานะ
        col_space1, col_approve, col_space2, col_edit, col_space3 = st.columns([1.5, 3, 0.5, 3, 1.5])

        with col_approve:
            if st.button("✅ อนุมัติ", use_container_width=True, key="staff_approve"):
                update_status(selected_name, "อนุมัติ", "") # ส่ง comment ว่าง

        with col_edit:
            if st.button("❌ ให้แก้ไข", use_container_width=True, key="staff_edit"):
                update_status(selected_name, "แก้ไข", comment) # ส่ง comment ที่กรอก
    else:
        st.success("🎉 ไม่มีโครงการค้างตรวจสอบในขณะนี้")
def render_staff_table():
    # แก้ปัญหา "โค้ดโผล่" โดยรวม HTML ไว้ในตัวแปรเดียวก่อน
    rows = ""
    for d in st.session_state.documents:
        dot = "#4ade80" if d['status'] == "อนุมัติ" else "#ef4444" if d['status'] == "แก้ไข" else "#fbbf24"
        staff_reason = ""
        if d['status'] == "แก้ไข" and d.get('comment'):
            staff_reason = f"<br><small style='color: #ef4444;'>โน้ต: {d['comment']}</small>"
        # ------------------------------------------------------------------
        
        # เพิ่ม {staff_reason} ต่อท้ายชื่อโครงการใน <td> แรก
        rows += f"<tr><td>{d['name']}{staff_reason}</td><td>{d['type']}</td><td>{d['date']}</td><td><div style='display:flex;align-items:center;justify-content:space-between;'>{d['status']}<span class='status-dot' style='background-color:{dot};'></span></div></td></tr>"
        
    
    html_table = f"<div class='content-card'><table><thead><tr><th>ชื่อโครงการ</th><th>ประเภท</th><th>วันที่ส่ง</th><th>สถานะ</th></tr></thead><tbody>{rows}</tbody></table></div>"
    st.markdown(html_table, unsafe_allow_html=True)

def update_status(name, new_status, comment): # เพิ่ม parameter comment
    for d in st.session_state.documents:
        if d['name'] == name:
            d['status'] = new_status
            d['comment'] = comment # เก็บเหตุผลลงใน dictionary ของโครงการนั้นๆ
            st.session_state.page = "ผลตรวจเอกสาร"
            st.rerun()