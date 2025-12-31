# Hair Consulting AI (헤어 컨설팅 AI)

사용자의 사진을 업로드하여 얼굴형에 맞는 헤어스타일을 컨설팅해주고, AI로 합성된 결과를 보여주는 서비스입니다.

## 🛠 Tech Stack

### Backend
- **Framework**: FastAPI (Python)
- **AI Integration**: Google Gemini (LLM & Image Generation), OpenAI API (Optional)
- **Library**: Uvicorn, Pydantic, google-generativeai, httpx

### Frontend
- **Framework**: React + TypeScript (Vite)
- **Styling**: CSS Modules / Standard CSS
- **State/API**: Axios

---

## 📂 Project Structure

```bash
miniproj-hair-consulting/
├── backend/            # FastAPI 백엔드 서버
│   ├── app/            # 애플리케이션 코드
│   ├── storage/        # 이미지 저장소 (원본/결과)
│   └── .venv/          # Python 가상환경
└── frontend/           # React 프론트엔드
    ├── src/            # 리액트 소스 코드
    └── node_modules/   # 의존성
```

---

## 🚀 Getting Started

프로젝트를 실행하기 위해 터미널을 **2개** 열어서 백엔드와 프론트엔드를 각각 실행해주세요.

### 1. Backend Setup

`backend` 폴더로 이동하여 의존성을 설치하고 서버를 실행합니다.

```bash
cd backend

# 가상환경 생성 및 실행
# python -m venv .venv 
# source .venv/bin/activate  (Mac/Linux)
# .venv\Scripts\activate     (Windows)

# 의존성 설치
pip install -r requirements.txt

# (필수) AI 기능 사용을 위해 .env 파일에 API 키를 설정합니다. (아래 Configuration 섹션 참고)

# 서버 실행 (Live Reload 모드)
uvicorn app.main:app --reload --port 8000
```
* 서버 주소: `http://localhost:8000`
* API 문서(Swagger): `http://localhost:8000/docs`

### 2. Frontend Setup

`frontend` 폴더로 이동하여 의존성을 설치하고 개발 서버를 실행합니다.

```bash
cd frontend

# 의존성 설치
npm install

# 개발 서버 실행
npm run dev
```
* Local 주소: `http://localhost:5173` (터미널에 뜨는 주소 확인)

---

## 📝 Configuration

### Environment Variables (.env)
AI 기능을 사용하려면 `backend` 폴더에 `.env` 파일을 생성하고 API 키를 설정해야 합니다. 키가 없으면 더미 데이터로 동작합니다.

```ini
# backend/.env 파일 예시
# --- LLM 기반 컨설팅 ---
OPENAI_API_KEY="sk-..."

# --- 이미지 합성 ---
# Google AI Studio에서 API 키를 발급받으세요.
GEMINI_API_KEY="AIza..." 
```

또는, 직접 환경변수를 설정할 수 있습니다.
- **PowerShell (Windows):**
  ```powershell
  $env:GEMINI_API_KEY="AIza..."
  $env:OPENAI_API_KEY="sk-..."
  ```
- **Bash (Mac/Linux):**
  ```bash
  export GEMINI_API_KEY="AIza..."
  export OPENAI_API_KEY="sk-..."
  ```

### AI 모델 선택
기본 이미지 생성 모델은 `gemini-2.5-flash-image-preview` 입니다. 변경하려면 `.env` 파일에 다음을 추가하세요.
```ini
GEMINI_MODEL_ID="gemini-3-pro-image-preview"
```

### SynthID 워터마크
Google Gemini로 생성된 이미지에는 식별을 위한 SynthID 워터마크가 포함될 수 있습니다.

## 🤝 Contribution
* `main` 브랜치는 배포 가능한 상태를 유지합니다.
* 새로운 기능 개발 시 `feature/기능명` 브랜치를 생성하여 작업해주세요.
