import streamlit as st
from datetime import datetime

# Cấu hình trang
st.set_page_config(page_title="Nộp Báo Cáo KNGTBH DƯỢC 14B", page_icon="📄", layout="centered")

# Tiêu đề
st.title("📄 Nộp Báo Cáo KNGTBH DƯỢC 14B")
st.write("Vui lòng điền đầy đủ thông tin và đính kèm file báo cáo bên dưới.")

# Form nộp báo cáo
with st.form("form_nop_bao_cao", clear_on_submit=True):
    # Chọn lớp
    lop = st.selectbox(
        "Lớp *",
        ["CĐ D14B1", "CĐ D14B2", "CĐ D14B3"]
    )
    
    # Họ và tên
    ho_ten = st.text_input("Họ và tên *", placeholder="Nhập họ và tên đầy đủ")
    
    # Mã số sinh viên
    mssv = st.text_input("Mã số sinh viên *", placeholder="Nhập MSSV")
    
    # Tải file báo cáo
    uploaded_file = st.file_uploader(
        "File báo cáo *",
        type=["pdf", "doc", "docx", "zip", "rar", "pptx"],
        help="Chấp nhận file PDF, Word, PowerPoint, ZIP/RAR"
    )
    
    # Nút nộp
    submitted = st.form_submit_button("Nộp báo cáo")

    if submitted:
        if not ho_ten.strip() or not mssv.strip() or uploaded_file is None:
            st.error("Vui lòng điền đầy đủ Họ và tên, Mã số sinh viên và đính kèm File báo cáo.")
        else:
            thoi_gian = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            st.success("Nộp báo cáo thành công!")
            st.info(
                f"**Thông tin đã ghi nhận:**\n"
                f"- **Lớp:** {lop}\n"
                f"- **Họ và tên:** {ho_ten}\n"
                f"- **MSSV:** {mssv}\n"
                f"- **File đã nộp:** {uploaded_file.name}\n"
                f"- **Thời gian nộp:** {thoi_gian}"
            )
