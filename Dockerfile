## 1. 파이썬 베이스 이미지 선택
#FROM python:3.11-slim
#
## 2. 컨테이너 내부 작업 디렉토리 설정
#WORKDIR /app
#
## 3. OpenCV 및 YOLO 실행에 필요한 시스템 라이브러리 설치
#RUN apt-get update && apt-get install -y \
#    libgl1 \
#    libglib2.0-0 \
#    && rm -rf /var/lib/apt/lists/*
#
## 4. 의존성 파일 복사 및 설치
#COPY requirements.txt .
#RUN pip install --no-cache-dir torch torchvision --index-url https://download.pytorch.org/whl/cpu && \
#    pip install --no-cache-dir -r requirements.txt
#
## 5. 소스 코드 복사
#COPY . .
#
## 6. FastAPI 실행 (포트 8000)
#EXPOSE 8000
#CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]