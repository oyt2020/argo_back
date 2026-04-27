# import os
# import uuid
# import cv2
# import numpy as np
# import base64
# from fastapi import FastAPI, UploadFile, File, HTTPException
# from fastapi.middleware.cors import CORSMiddleware
# from ultralytics import YOLO
#
#
# app = FastAPI()
#
# # 1. CORS 설정 (프론트엔드와 통신을 위해 유지 필수)
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )
#
# # 2. 이미지 저장 경로 설정 및 폴더 생성
# # 쿠버네티스 PVC가 마운트될 경로입니다.
# SAVE_DIR = "/data/images"
# if not os.path.exists(SAVE_DIR):
#     os.makedirs(SAVE_DIR, exist_ok=True)
#
# # 3. YOLO11 모델 로드 (이 줄이 빠지면 에러가 납니다!)
# model = YOLO("yolo11n-seg.pt")
#
# @app.get("/")
# def read_root():
#     return {"message": "YOLO11 Backend with Storage is running!"}
#
# @app.post("/predict")
# async def predict(file: UploadFile = File(...)):
#     # 4. 업로드 이미지 읽기
#     contents = await file.read()
#     nparr = np.frombuffer(contents, np.uint8)
#     img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
#
#     # 5. YOLO 분석 수행
#     results = model.predict(source=img, save=False, conf=0.25)
#     annotated_img = results[0].plot()
#
#     # 6. --- [저장 로직] EFS 볼륨(PVC)에 파일 저장 ---
#     # 파일명이 겹치지 않게 UUID를 생성합니다.
#     file_id = str(uuid.uuid4())
#     orig_filename = f"{file_id}_orig.jpg"
#     mask_filename = f"{file_id}_mask.jpg"
#
#     # 이미지 파일 저장 (cv2.imwrite)
#     cv2.imwrite(os.path.join(SAVE_DIR, orig_filename), img)
#     cv2.imwrite(os.path.join(SAVE_DIR, mask_filename), annotated_img)
#     # ----------------------------------------------
#
#     # 7. 프론트엔드 응답을 위한 Base64 인코딩
#     _, buffer = cv2.imencode('.jpg', annotated_img)
#     encoded_image = base64.b64encode(buffer).decode('utf-8')
#
#     return {
#         "success": True,
#         "image": f"data:image/jpeg;base64,{encoded_image}",
#         "count": len(results[0].boxes),
#         "saved_as": file_id # 확인용으로 ID 반환 (선택 사항)
#     }
#
# @app.post("/api/predict/fail")
# async def predict():
#     raise HTTPException(status_code=500, detail="forced failure")
#
# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(app, host="0.0.0.0", port=8000)

from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.post("/api/predict")
async def predict():
    raise HTTPException(status_code=500, detail="forced failure")