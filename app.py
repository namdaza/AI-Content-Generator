import streamlit as st
import os
from dotenv import load_dotenv
import prompts
import gemini_service

# Load environment variables
load_dotenv()

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="AI Content Generator for Marketers",
    page_icon="✍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CUSTOM CSS FOR PREMIUM LOOK ---
st.markdown("""
    <style>
    .main-title {
        font-size: 3rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 2rem;
    }
    .subtitle {
        font-size: 1.2rem;
        color: #4a5568;
        text-align: center;
        margin-bottom: 3rem;
    }
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: bold;
        border: none;
        padding: 0.6rem 2rem;
        border-radius: 8px;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
    }
    </style>
""", unsafe_allow_html=True)

# --- HEADER ---
st.markdown('<h1 class="main-title">AI Content Generator</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Trợ lý sáng tạo nội dung tự động tối ưu cho ngành Marketing</p>', unsafe_allow_html=True)

# --- SIDEBAR ---
with st.sidebar:
    st.image("https://img.icons8.com/fluent/96/000000/brain.png", width=80)
    st.title("Cấu hình")
    
    # API Key Input
    api_key_env = os.getenv("GEMINI_API_KEY", "")
    api_key_input = st.text_input(
        "Gemini API Key",
        value=api_key_env if api_key_env else "",
        type="password",
        help="Lấy API Key từ Google AI Studio. Nếu đã cấu hình trong .env, bạn có thể để trống."
    )
    
    if not api_key_env and not api_key_input:
        st.warning("⚠️ Vui lòng nhập API Key để tiếp tục.")
    
    # Model Selection
    model_option = st.selectbox(
        "Chọn Model",
        options=["gemini-2.5-flash", "gemini-2.0-flash", "gemini-1.5-pro"],
        index=0,
        help="gemini-2.5-flash là lựa chọn tối ưu nhất về tốc độ và chất lượng cho content."
    )
    
    st.markdown("---")
    st.markdown("""
    ### Hướng dẫn:
    1. Chọn loại nội dung.
    2. Chọn phong cách (Tone).
    3. Điền thông tin chủ đề & từ khóa.
    4. Nhấn **Tạo Nội Dung**.
    """)
    
    st.info("💡 Dự án mã nguồn mở phục vụ cho cộng đồng Marketing Việt Nam.")

# --- MAIN APP LOGIC ---
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.subheader("📝 Nhập Thông Tin")
    
    # 1. Content Type
    content_type = st.selectbox(
        "Bạn muốn viết nội dung gì?",
        options=[
            ("facebook", "Bài đăng Facebook (Facebook Post)"),
            ("blog", "Bài viết Blog (Chuẩn SEO)"),
            ("email", "Email Marketing / Newsletter")
        ],
        format_func=lambda x: x[1]
    )[0]
    
    # 2. Tone
    tone = st.selectbox(
        "Phong cách viết (Tone):",
        options=[
            ("sales", "Bán hàng (Thuyết phục, Kêu gọi hành động)"),
            ("expert", "Chuyên gia (Sâu sắc, Uy tín, Đáng tin)"),
            ("viral", "Viral (Hài hước, Kể chuyện, Bắt trend)")
        ],
        format_func=lambda x: x[1]
    )[0]
    
    # 3. Input Fields
    topic = st.text_area(
        "Chủ đề / Tên sản phẩm / Dịch vụ (Bắt buộc):",
        placeholder="Ví dụ: Khóa học Digital Marketing thực chiến cho người mới bắt đầu",
        height=100
    )
    
    keywords = st.text_input(
        "Từ khóa chính (Cách nhau bằng dấu phẩy):",
        placeholder="Ví dụ: học marketing online, khóa học marketing, digital marketing 2026"
    )
    
    audience = st.text_input(
        "Đối tượng mục tiêu (Không bắt buộc):",
        placeholder="Ví dụ: Sinh viên mới ra trường, người muốn chuyển ngành"
    )
    
    notes = st.text_area(
        "Ghi chú thêm / Yêu cầu đặc biệt (Không bắt buộc):",
        placeholder="Ví dụ: Thêm chương trình giảm giá 20% khi đăng ký trước ngày 30/4",
        height=100
    )
    
    # Generate Button
    generate_btn = st.button("🚀 Tạo Nội Dung Tự Động")

with col2:
    st.subheader("✨ Kết Quả")
    
    if generate_btn:
        if not topic.strip():
            st.error("❌ Vui lòng điền 'Chủ đề / Tên sản phẩm' để AI có dữ liệu xử lý.")
        else:
            # Prepare Prompt
            prompt_text = prompts.get_prompt(
                content_type=content_type,
                tone=tone,
                topic=topic,
                keywords=keywords if keywords else "Tùy chọn theo ngữ cảnh",
                audience=audience if audience else "Đại chúng / Khách hàng tiềm năng",
                notes=notes
            )
            
            # Use appropriate API key
            final_api = api_key_input if api_key_input else api_key_env
            
            with st.spinner("🤖 AI đang suy nghĩ và viết bài, vui lòng chờ trong giây lát..."):
                generated_content = gemini_service.generate_content_with_gemini(
                    api_key=final_api,
                    system_instruction=prompts.SYSTEM_INSTRUCTION,
                    prompt=prompt_text,
                    model_id=model_option
                )
                
                # Display output
                if "❌" in generated_content:
                    st.error(generated_content)
                else:
                    st.success("🎉 Nội dung đã được tạo thành công!")
                    
                    # Display the text in a readable format
                    st.markdown(generated_content)
                    
                    # Add download button
                    st.download_button(
                        label="📥 Tải xuống (File .txt)",
                        data=generated_content,
                        file_name=f"{content_type}_{tone}.txt",
                        mime="text/plain"
                    )
    else:
        st.info("Nội dung sau khi tạo sẽ hiển thị ở đây. Hãy điền thông tin và nhấn nút bên trái!")
