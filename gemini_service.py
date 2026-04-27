import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def generate_content_with_gemini(api_key, system_instruction, prompt, model_id="gemini-2.5-flash"):
    """
    Tạo nội dung sử dụng Gemini API.
    
    Args:
        api_key (str): API Key của người dùng (nếu có).
        system_instruction (str): Chỉ dẫn hệ thống (Persona).
        prompt (str): Prompt đã được render từ template.
        model_id (str): ID của model Gemini.
        
    Returns:
        str: Nội dung được tạo hoặc thông báo lỗi.
    """
    try:
        # Ưu tiên sử dụng API Key người dùng nhập trực tiếp, nếu không thì lấy từ .env
        final_api_key = api_key if api_key and api_key.strip() != "" else os.getenv("GEMINI_API_KEY")
        
        if not final_api_key:
            raise ValueError("Không tìm thấy API Key. Vui lòng nhập API Key ở thanh bên (Sidebar) hoặc cấu hình trong file .env")
        
        client = genai.Client(api_key=final_api_key)
        
        response = client.models.generate_content(
            model=model_id,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.7, # Độ sáng tạo vừa phải, phù hợp cho marketing
            )
        )
        
        return response.text
    except Exception as e:
        return f"❌ Đã xảy ra lỗi: {str(e)}"
