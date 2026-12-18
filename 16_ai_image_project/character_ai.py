# AI 모듈
# - 파인 튜닝한 이미지 분류 모델로 이미지를 뽀로로 / 크롱 / 포비로 분류

import os
from dotenv import load_dotenv
import spaces
from transformers import pipeline



BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "model")

classifier = pipeline("image-classification", model=MODEL_DIR, device="cuda")


# ===========================================================
#  2. 이미지 분류
#  - classify() : 하나의 이미지를 분류해서 (분류, 확률) 로 돌려줌
# ===========================================================

def classify(image):
    result = classifier(image, top_k=1)[0]
    return result["label"], result["score"]
