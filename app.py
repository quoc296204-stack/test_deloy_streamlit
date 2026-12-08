import platform
from datetime import datetime, timezone
import streamlit as st

st.set_page_config(
    page_title="Streamlit Deploy Test",
    page_icon="🚀",
    layout="centered",
)

st.title("🚀 Test Deploy Streamlit App")
st.caption("Ứng dụng nhỏ gọn để kiểm tra quy trình deploy từ GitHub lên Streamlit Community Cloud.")

# 1. Test tương tác & Session State
st.subheader("1. Test tương tác & Session State")

if "notes" not in st.session_state:
    st.session_state.notes = ["Khởi tạo project thành công!"]

with st.form("note_form", clear_on_submit=True):
    new_note = st.text_input(
        "Nhập một ghi chú thử nghiệm:",
        placeholder="Ví dụ: Deploy lần 1 thành công...",
    )
    submitted = st.form_submit_button("Thêm ghi chú")
    if submitted and new_note.strip():
        st.session_state.notes.append(new_note.strip())
        st.toast("Đã thêm ghi chú!", icon="✅")

for idx, note in enumerate(st.session_state.notes, start=1):
    st.write(f"**{idx}.** {note}")

st.divider()

# 2. Test đọc Secrets (dùng để kiểm tra cấu hình API Key trên Cloud)
st.subheader("2. Kiểm tra cấu hình Secrets")
try:
    test_secret = st.secrets.get("TEST_KEY", None)
except Exception:
    test_secret = None

if test_secret:
    st.success("Đã nhận diện được `TEST_KEY` từ Streamlit Secrets!")
else:
    st.info("Chưa cấu hình `TEST_KEY` (Bình thường nếu bạn chưa thêm Secrets trên Cloud).")

# 3. Thông tin môi trường Server
with st.expander("Xem thông tin môi trường chạy App"):
    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    st.write(f"- **Hệ điều hành:** `{platform.system()} {platform.release()}`")
    st.write(f"- **Phiên bản Python:** `{platform.python_version()}`")
    st.write(f"- **Phiên bản Streamlit:** `{st.__version__}`")
    st.write(f"- **Thời gian server (UTC):** `{now_utc}`")

if st.button("🎉 Ăn mừng deploy thành công"):
    st.balloons()