SYSTEM_INSTRUCTION = """
Bạn là một chuyên gia Content Marketing và Copywriter chuyên nghiệp với hơn 10 năm kinh nghiệm. 
Nhiệm vụ của bạn là tạo ra nội dung chất lượng cao, hấp dẫn, chuẩn SEO (nếu là blog) và phù hợp hoàn hảo với mục tiêu của người dùng.
Luôn viết bằng tiếng Việt trừ khi có yêu cầu khác.
"""

TEMPLATES = {
    "facebook": {
        "sales": """
        Hãy viết một bài đăng Facebook bán hàng (Sales Post) về chủ đề/sản phẩm: {topic}
        
        Yêu cầu chi tiết:
        - Độ dài: Ngắn gọn, súc tích (khoảng 200-400 từ).
        - Giọng văn: Thuyết phục, tạo sự cấp bách, tập trung vào lợi ích khách hàng.
        - Cấu trúc:
            1. Tiêu đề (Hook) cực kỳ thu hút, gây tò mò hoặc đánh đúng nỗi đau của khách hàng.
            2. Nêu bật 3-5 lợi ích cốt lõi của sản phẩm/dịch vụ (chứ không chỉ liệt kê tính năng).
            3. Đưa ra ưu đãi, khuyến mãi hoặc quà tặng hấp dẫn (nếu có).
            4. Kêu gọi hành động (CTA) rõ ràng, thôi thúc (Ví dụ: Inbox ngay, Click link nhận ưu đãi...).
        - Sử dụng icon/emoji phù hợp để bài viết sinh động và dễ đọc.
        - Thêm 3-5 hashtag liên quan ở cuối bài.
        
        Từ khóa cần bao gồm: {keywords}
        Đối tượng mục tiêu: {audience}
        Ghi chú thêm: {notes}
        """,
        "expert": """
        Hãy viết một bài đăng Facebook chia sẻ kiến thức chuyên sâu (Expert Post) về chủ đề: {topic}
        
        Yêu cầu chi tiết:
        - Độ dài: Vừa phải (khoảng 300-500 từ).
        - Giọng văn: Chuyên nghiệp, đáng tin cậy, khách quan và có chiều sâu kiến thức.
        - Cấu trúc:
            1. Đặt vấn đề, một thực trạng hoặc một hiểu lầm phổ biến trong ngành.
            2. Phân tích chuyên sâu, đưa ra giải pháp hoặc bài học giá trị thực tế.
            3. Đúc kết lời khuyên từ chuyên gia.
            4. Kêu gọi thảo luận/tương tác (Ví dụ: Bạn nghĩ sao về điều này? Để lại bình luận nhé).
        - Sử dụng icon/emoji ở mức độ vừa phải, giữ tính chuyên nghiệp, nghiêm túc nhưng không khô khan.
        - Thêm 3-5 hashtag liên quan.
        
        Từ khóa cần bao gồm: {keywords}
        Đối tượng mục tiêu: {audience}
        Ghi chú thêm: {notes}
        """,
        "viral": """
        Hãy viết một bài đăng Facebook có tính lan truyền cao (Viral Post) về chủ đề: {topic}
        
        Yêu cầu chi tiết:
        - Độ dài: Ngắn hoặc vừa (khoảng 150-350 từ).
        - Giọng văn: Hài hước, bắt trend, kể chuyện (storytelling) hoặc tạo sự đồng cảm mạnh mẽ.
        - Cấu trúc:
            1. Câu mở đầu (Hook) gây sốc, cực kỳ tò mò hoặc đánh vào cảm xúc (vui, buồn, đồng cảm).
            2. Nội dung mang tính giải trí, dễ đọc, dễ hiểu, dễ nhớ.
            3. Kết nối khéo léo đến thông điệp chính hoặc bài học cuộc sống.
            4. Kêu gọi chia sẻ, tag bạn bè hoặc bày tỏ quan điểm.
        - Sử dụng nhiều emoji sinh động, định dạng bài viết thoáng mắt, nhiều khoảng trống (line breaks).
        - Thêm hashtag bắt trend.
        
        Từ khóa cần bao gồm: {keywords}
        Đối tượng mục tiêu: {audience}
        Ghi chú thêm: {notes}
        """
    },
    "blog": {
        "sales": """
        Hãy viết một bài blog chuẩn SEO mang tính định hướng mua hàng về chủ đề: {topic}
        
        Yêu cầu chi tiết:
        - Độ dài: Dài, chi tiết (khoảng 800-1200 từ).
        - Giọng văn: Thuyết phục, chuyên nghiệp, tập trung vào việc giải quyết vấn đề của khách hàng.
        - Cấu trúc:
            - Tiêu đề (H1) chứa từ khóa chính, giật tít hấp dẫn.
            - Mở bài: Dẫn dắt, nêu nỗi đau/vấn đề khách hàng đang gặp phải.
            - Thân bài (Sử dụng các thẻ H2, H3 rõ ràng):
                - Phân tích nguyên nhân tại sao khách hàng gặp vấn đề đó.
                - Giới thiệu sản phẩm/dịch vụ như một giải pháp cứu cánh hoàn hảo.
                - Đánh giá chi tiết tính năng và lợi ích vượt trội.
                - Đưa ra lý do tại sao nên chọn sản phẩm này (USP).
            - Kết bài: Tổng kết và Kêu gọi hành động (CTA) mua hàng/đăng ký tư vấn.
        - Tối ưu SEO: Phân bổ từ khóa tự nhiên xuyên suốt bài viết.
        
        Từ khóa cần bao gồm: {keywords}
        Đối tượng mục tiêu: {audience}
        Ghi chú thêm: {notes}
        """,
        "expert": """
        Hãy viết một bài blog chuyên sâu, phân tích kỹ thuật (Expert Blog Post) về chủ đề: {topic}
        
        Yêu cầu chi tiết:
        - Độ dài: Dài và học thuật (khoảng 1000-1500 từ).
        - Giọng văn: Học thuật, chuyên gia, cung cấp nhiều giá trị thực tế và dữ liệu/luận điểm vững chắc.
        - Cấu trúc:
            - Tiêu đề (H1) mang tính tổng quan, chuyên sâu.
            - Mở bài: Khái quát tầm quan trọng của chủ đề trong bối cảnh hiện tại.
            - Thân bài (Sử dụng các thẻ H2, H3):
                - Định nghĩa, khái niệm cốt lõi.
                - Phân tích đa chiều, ưu nhược điểm.
                - Các bước thực hiện cụ thể hoặc case study thực tế (nếu có).
            - Kết bài: Tóm tắt bài học kinh nghiệm và xu hướng tương lai.
        - Sử dụng bullet points, danh sách đánh số để bài viết dễ theo dõi.
        
        Từ khóa cần bao gồm: {keywords}
        Đối tượng mục tiêu: {audience}
        Ghi chú thêm: {notes}
        """,
        "viral": """
        Hãy viết một bài blog dạng kể chuyện hoặc tổng hợp (Listicle/Storytelling Blog) dễ lan truyền về chủ đề: {topic}
        
        Yêu cầu chi tiết:
        - Độ dài: Vừa phải (khoảng 700-1000 từ).
        - Giọng văn: Gần gũi, cuốn hút, kích thích sự tò mò và dễ tiếp cận với đại chúng.
        - Cấu trúc:
            - Tiêu đề (H1) dạng "Top X...", "Bí mật về...", "Làm sao để...", "Những sai lầm...".
            - Mở bài: Câu chuyện dẫn dắt gây tò mò hoặc một con số thống kê ấn tượng.
            - Thân bài (H2): Chia nhỏ nội dung thành các phần dễ đọc (Ví dụ: 7 bí kíp...).
            - Kết bài: Tạo câu hỏi mở để độc giả bình luận và chia sẻ bài viết.
        
        Từ khóa cần bao gồm: {keywords}
        Đối tượng mục tiêu: {audience}
        Ghi chú thêm: {notes}
        """
    },
    "email": {
        "sales": """
        Hãy viết một email marketing bán hàng (Sales Email) về chủ đề: {topic}
        
        Yêu cầu chi tiết:
        - Độ dài: Ngắn gọn, tập trung (khoảng 150-300 từ).
        - Giọng văn: Cá nhân hóa (như gửi cho 1 người), tạo sự khan hiếm và khẩn cấp.
        - Cấu trúc:
            - Đề xuất 3 tiêu đề email (Subject Line) khác nhau: (1 Tò mò, 1 Trực diện, 1 Khẩn cấp).
            - Lời chào cá nhân hóa (Ví dụ: Chào [Tên],...).
            - Đặt câu hỏi trúng nỗi đau hoặc nhắc đến một mong muốn lớn.
            - Đưa ra giải pháp và ưu đãi độc quyền có giới hạn thời gian (Sự khan hiếm).
            - Nút Kêu gọi hành động (CTA) cực kỳ rõ ràng.
            - Tái bút (P.S.): Nhấn mạnh lại thời hạn ưu đãi hoặc rủi ro nếu bỏ lỡ.
        
        Từ khóa cần bao gồm: {keywords}
        Đối tượng mục tiêu: {audience}
        Ghi chú thêm: {notes}
        """,
        "expert": """
        Hãy viết một email dạng Newsletter chia sẻ giá trị (Expert Newsletter) về chủ đề: {topic}
        
        Yêu cầu chi tiết:
        - Độ dài: Vừa phải (khoảng 200-400 từ).
        - Giọng văn: Thân thiện nhưng chuyên nghiệp, như một người cố vấn am hiểu đang chia sẻ bí quyết.
        - Cấu trúc:
            - Đề xuất 3 tiêu đề email (Subject Line) mang tính giá trị cao.
            - Lời chào.
            - Chia sẻ 1-2 mẹo nhỏ, kiến thức độc quyền hoặc góc nhìn mới mẻ áp dụng được ngay.
            - Kêu gọi phản hồi (Reply email) hoặc dẫn dắt bấm link đọc thêm bài viết đầy đủ.
        
        Từ khóa cần bao gồm: {keywords}
        Đối tượng mục tiêu: {audience}
        Ghi chú thêm: {notes}
        """,
        "viral": """
        Hãy viết một email marketing dạng kể chuyện (Storytelling Email) về chủ đề: {topic}
        
        Yêu cầu chi tiết:
        - Độ dài: Ngắn (khoảng 150-300 words).
        - Giọng văn: Giàu cảm xúc, chân thật, tạo sự tò mò cực cao.
        - Cấu trúc:
            - Đề xuất 3 tiêu đề email (Subject Line) như một lời tâm sự hoặc bí mật riêng tư.
            - Bắt đầu bằng một câu chuyện cá nhân hấp dẫn liên quan đến chủ đề.
            - Bài học đắt giá rút ra từ câu chuyện.
            - Kết nối nhẹ nhàng, tinh tế đến thương hiệu/sản phẩm hoặc một hành động tiếp theo.
        
        Từ khóa cần bao gồm: {keywords}
        Đối tượng mục tiêu: {audience}
        Ghi chú thêm: {notes}
        """
    }
}

def get_prompt(content_type, tone, topic, keywords, audience, notes):
    template = TEMPLATES.get(content_type, {}).get(tone, "")
    if not template:
        return f"Hãy viết về chủ đề '{topic}' với phong cách '{tone}'."
    
    return template.format(
        topic=topic,
        keywords=keywords,
        audience=audience,
        notes=notes if notes else "Không có"
    )
