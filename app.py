import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Nộp Báo Cáo KNGTBH DƯỢC 14B", page_icon="📄", layout="centered")

# Khởi tạo nơi lưu tạm dữ liệu và file trong phiên làm việc
if "danh_sach" not in st.session_state:
    st.session_state.danh_sach = []

st.title("📄 Nộp Báo Cáo KNGTBH DƯỢC 14B")

# Chia 2 tab: 1 bên nộp bài, 1 bên xem lại bài đã nộp
tab1, tab2 = st.tabs(["📤 Nộp báo cáo", "📋 Danh sách & Xem file đã nộp"])

with tab1:
    with st.form("form_nop_bao_cao", clear_on_submit=True):
        lop = st.selectbox("Lớp *", ["CĐ D14B1", "CĐ D14B2", "CĐ D14B3"])
        ho_ten = st.text_input("Họ và tên *", placeholder="Nhập họ và tên đầy đủ")
        mssv = st.text_input("Mã số sinh viên *", placeholder="Nhập MSSV")
        uploaded_file = st.file_uploader(
            "File báo cáo *",
            type=["pdf", "doc", "docx", "zip", "rar", "pptx", "txt"]
        )
        submitted = st.form_submit_button("Nộp báo cáo")

        if submitted:
            if not ho_ten.strip() or not mssv.strip() or uploaded_file is None:
                st.error("Vui lòng điền đầy đủ thông tin và đính kèm file báo cáo.")
            else:
                thoi_gian = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
                # Lưu cả nội dung file (bytes) để có thể tải lại
                st.session_state.danh_sach.append({
                    "Lớp": lop,
                    "Họ và tên": ho_ten.strip(),
                    "MSSV": mssv.strip(),
                    "Tên file": uploaded_file.name,
                    "Thời gian nộp": thoi_gian,
                    "data": uploaded_file.getvalue(),
                    "mime": uploaded_file.type
                })
                st.success(f"Đã ghi nhận bài nộp của {ho_ten} ({mssv})! Chuyển sang tab 'Danh sách & Xem file đã nộp' để kiểm tra.")

with tab2:
    if not st.session_state.danh_sach:
        st.info("Chưa có bài báo cáo nào được nộp.")
    else:
        # Hiển thị bảng danh sách (ẩn cột dữ liệu nhị phân của file)
        df = pd.DataFrame([
            {k: v for k, v in item.items() if k not in ["data", "mime"]}
            for item in st.session_state.danh_sach
        ])
        st.dataframe(df, use_container_width=True)

        st.subheader("Tải lại / Kiểm tra từng file")
        for i, item in enumerate(st.session_state.danh_sach):
            col1, col2 = st.columns([3, 1])
            with col1:
                st.write(f"**{i+1}. {item['Họ và tên']}** ({item['MSSV']} - {item['Lớp']}) — `{item['Tên file']}`")
            with col2:
                st.download_button(
                    label="Tải xuống",
                    data=item["data"],
                    file_name=item["Tên file"],
                    mime=item["mime"],
                    key=f"dl_{i}"
                )
