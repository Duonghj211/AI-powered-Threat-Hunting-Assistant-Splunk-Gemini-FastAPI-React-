from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from google import genai
from dotenv import load_dotenv
import os
import time


# =========================
# Load API key
# =========================

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("Missing GEMINI_API_KEY in .env file")

client = genai.Client(api_key=GEMINI_API_KEY)


# =========================
# FastAPI app
# =========================

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =========================
# Request model
# =========================

class GenerateRequest(BaseModel):
    question: str
    platform: str = "SPL"


# =========================
# Prompt
# =========================

def build_prompt(question: str) -> str:
    return f"""
Bạn là chuyên gia SOC/SIEM.

Nhiệm vụ:
Chuyển yêu cầu tiếng Việt của người dùng thành truy vấn SPL cho Splunk.

Bối cảnh hệ thống thực nghiệm:
- SIEM: Splunk Enterprise.
- Windows Server gửi log về Splunk bằng Splunk Universal Forwarder.
- Log Windows Security:
  index=main
  sourcetype="WinEventLog:Security"
- EventCode=4625: đăng nhập thất bại.
- EventCode=4688: tạo tiến trình mới.
- Kali Linux: 192.168.44.129.
- Windows Server: 192.168.44.130.

Quy tắc bắt buộc:
1. Chỉ trả về truy vấn SPL.
2. Không giải thích.
3. Không dùng markdown.
4. Không dùng dấu ``` trong câu trả lời.
5. Truy vấn phải chạy được trên Splunk.
6. Nếu yêu cầu nói về đăng nhập thất bại nhiều lần, dùng EventCode=4625 và thống kê số lần thất bại.
7. Nếu yêu cầu nói về PowerShell đáng ngờ, dùng EventCode=4688 và tìm các dấu hiệu như:
   powershell.exe, PowerShell, ExecutionPolicy, Bypass, DownloadString, IEX, EncodedCommand, NoProfile, 192.168.44.129.
8. Nếu yêu cầu nói về quét cổng hoặc Nmap, tìm các dấu hiệu:
   Nmap scan, Nmap scan report, 192.168.44.129, 192.168.44.130.

Ví dụ 1:
Yêu cầu:
Tìm các tài khoản đăng nhập thất bại nhiều lần trên Windows Server

SPL:
index=main sourcetype="WinEventLog:Security" EventCode=4625
| stats count as failed_count by Account_Name
| search Account_Name!="-" failed_count>=5

Ví dụ 2:
Yêu cầu:
Tìm PowerShell đáng ngờ tải script từ Kali

SPL:
index=main sourcetype="WinEventLog:Security" EventCode=4688
| search ("powershell.exe" OR "PowerShell") ("ExecutionPolicy" OR "Bypass" OR "DownloadString" OR "IEX" OR "EncodedCommand" OR "NoProfile" OR "192.168.44.129")
| table _time ComputerName Account_Name New_Process_Name Process_Command_Line

Ví dụ 3:
Yêu cầu:
Tìm hoạt động quét cổng từ Kali

SPL:
index=* ("Nmap scan" OR "Nmap scan report" OR "192.168.44.129" OR "192.168.44.130")
| table _time host source sourcetype _raw

Yêu cầu người dùng:
{question}
"""


# =========================
# Clean output
# =========================

def clean_query(text: str) -> str:
    query = text.strip()

    query = query.replace("```spl", "")
    query = query.replace("```SPL", "")
    query = query.replace("```", "")
    query = query.strip()

    return query


# =========================
# Routes
# =========================

@app.get("/")
def root():
    return {
        "status": "running",
        "message": "Gemini SPL Generator API is running"
    }


@app.post("/generate")
def generate_query(req: GenerateRequest):
    question = req.question.strip()
    platform = req.platform.strip().upper()

    if platform != "SPL":
        return {
            "success": False,
            "query": "",
            "error": "Hệ thống demo hiện chỉ hỗ trợ SPL cho Splunk."
        }

    prompt = build_prompt(question)

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        query = clean_query(response.text)

        return {
            "success": True,
            "query": query,
            "source": "Gemini API"
        }

    except Exception as e:
        return {
            "success": False,
            "query": "",
            "source": "Gemini API",
            "error": f"Gemini API lỗi hoặc đang quá tải: {str(e)}"
        }