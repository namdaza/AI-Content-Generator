# AI Content Generator for Marketers 🚀

**AI Content Generator** là công cụ tạo nội dung tự động tối ưu cho ngành Marketing. Ứng dụng giúp các Content Creator, Copywriter và Marketer nhanh chóng tạo ra các bài viết Facebook, bài Blog chuẩn SEO và Email Marketing với nhiều phong cách (Tone) khác nhau chỉ trong vài giây.

Dự án sử dụng **Google Gemini API** (thông qua SDK `google-genai` mới nhất) kết hợp với giao diện **Streamlit** trực quan, dễ sử dụng.

---

## ✨ Tính Năng Nổi Bật

- 📝 **Đa dạng loại nội dung:**
  - **Facebook Post:** Thu hút, nhiều icon, có hashtag.
  - **Blog Post:** Chuẩn SEO, phân tích sâu, cấu trúc H1-H2-H3.
  - **Email Marketing:** Gợi ý Subject Line, cá nhân hóa, CTA mạnh mẽ.
- 🎭 **Tùy chỉnh phong cách (Tone):**
  - **Bán hàng (Sales):** Tập trung vào lợi ích, tạo sự khan hiếm, thúc đẩy mua hàng.
  - **Chuyên gia (Expert):** Kiến thức sâu sắc, uy tín, đáng tin cậy.
  - **Viral:** Hài hước, bắt trend, dễ lan truyền.
- 🛠️ **Tái sử dụng Prompt Template:** Hệ thống prompt được thiết kế sẵn (Prompt Engineering) giúp tối ưu hóa kết quả đầu ra của AI.
- 🔐 **Bảo mật API Key:** Hỗ trợ cấu hình qua file `.env` hoặc nhập trực tiếp trên giao diện (Không lưu trữ cứng Key trên GitHub).

---

## 🛠️ Công Nghệ Sử Dụng

- **Ngôn ngữ:** Python 3.9+
- **Framework UI:** Streamlit
- **AI Model:** Google Gemini API (`gemini-2.5-flash`, `gemini-1.5-pro`)
- **SDK:** `google-genai`

---

## 🚀 Hướng Dẫn Cài Đặt & Chạy Local

### 1. Clone dự án
```bash
git clone https://github.com/your-username/AI-Content-Generator.git
cd AI-Content-Generator
```

### 2. Tạo môi trường ảo (Khuyên dùng)
```bash
python -m venv venv
# Trên Windows:
venv\Scripts\activate
# Trên macOS/Linux:
source venv/bin/activate
```

### 3. Cài đặt các thư viện cần thiết
```bash
pip install -r requirements.txt
```

### 4. Cấu hình API Key
- Tạo file `.env` từ file `.env.example`:
  ```bash
  cp .env.example .env
  ```
- Mở file `.env` và điền Gemini API Key của bạn (Lấy miễn phí tại [Google AI Studio](https://aistudio.google.com/)).
- *Lưu ý: Nếu không dùng file `.env`, bạn vẫn có thể nhập API Key trực tiếp trên giao diện web.*

### 5. Khởi chạy ứng dụng
```bash
streamlit run app.py
```

---

## 📸 Giao diện ứng dụng

*(Bạn có thể tự chụp ảnh màn hình và cập nhật vào đây sau khi chạy ứng dụng)*

---

## 🤝 Đóng Góp

Mọi đóng góp nhằm cải thiện Prompt Template hoặc tính năng mới đều được chào đón. Hãy tạo Issue hoặc Pull Request nhé!

## 📄 License

Dự án này được cấp phép theo tiêu chuẩn MIT License.
