# AI + DB + Web 연동 프로젝트 실습 : 이미지 파일 분류
# - 이미지 파일 선택 -> AI가 분류 -> DB에 분류 결과 저장 -> 이미지 검색

# ===========================================================
# [모듈 구성]
# - app.py : 메인 모듈 (웹 화면)
# - character_ai.py : 이미지 분류 모델
# - character_db.py : 분류 결과 DB 처리
# ===========================================================

import os
from datetime import datetime
import threading

import pandas as pd
import streamlit as st
from streamlit_webrtc import webrtc_streamer, VideoProcessorBase
from PIL import Image

import hand_ai as ai
import hand_db as db

import av, cv2, numpy as np

# ===========================================================
#  1. 준비하기
# ===========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
CAPTURE_DIR = os.path.join(DATA_DIR, "captures")

os.makedirs(CAPTURE_DIR, exist_ok=True)

# if "currentImage" not in st.session_state:
    # st.session_state.currentImage = None

if "init" not in st.session_state:
    st.session_state.init = True
    st.session_state.result = None


class VideoProcessor(VideoProcessorBase):
    def __init__(self):
        self.lock = threading.Lock()
        self.currentImage = None

    def recv(self, frame):
        # global currentImage
        img = frame.to_ndarray(format="bgr24")
        # st.session_state.currentImage = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        with self.lock:
            self.currentImage = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        # print(currentImage)
        return av.VideoFrame.from_ndarray(img, format="bgr24")
    def GetImage(self):
        with self.lock:
            if self.currentImage is None:
                return None
            return self.currentImage.copy()




try:
    if "init_db" not in st.session_state:
        st.session_state.init_db = True
        db.init_db()

        
    st.title("American Sign Language")
    www = webrtc_streamer(key="kira", video_processor_factory=VideoProcessor, media_stream_constraints={"video": True, "audio": False})
    if st.button("Check"):
        if www.video_processor is None:
            st.warning("open camera first")
        else:
            curcurImage = www.video_processor.GetImage()
            if curcurImage is None:
                st.warning("NO IMAGE")
            else:
                img = Image.fromarray(curcurImage)
                # print("YES I AM")
                with st.spinner("Classifying..."):
                    label, score = ai.classify(img)

                st.session_state.result = (label, score, img)
    if st.session_state.result is not None:

        st.image(st.session_state.result[2], width=400)
        st.subheader(f"Classification Result : {st.session_state.result[0]} ({st.session_state.result[1]:.0%})")

        if st.button("Save in DB"):
            file = f"{st.session_state.result[0]}_{datetime.now():%Y%m%d_%H%M%S}.jpg"
            st.session_state.result[2].save(os.path.join(CAPTURE_DIR, file))
            db.save_detection(st.session_state.result[0], st.session_state.result[1], file)
            st.success("Saved.")



        


# ===========================================================
#  2. 이미지 파일 선택 -> 분류 -> DB 저장
# ===========================================================

    # uploaded = st.file_uploader("분류할 이미지 파일을 선택하세요.", type=["jpg", "jpeg", "png"])

    # if uploaded is None:
    #     st.info("이미지 파일을 선택하세요.")
    # else:
    #     image = Image.open(uploaded).convert("RGB")
    #     st.image(image, width=400)

    #     with st.spinner("분류하는 중..."):
    #         label, score = ai.classify(image)        # 확률이 가장 높은 결과

    #     st.subheader(f"분류 결과 : {characters[label]} ({score:.0%})")

    #     if st.button("DB 저장하기"):
    #         file = f"{label}_{datetime.now():%Y%m%d_%H%M%S}.jpg"
    #         image.save(os.path.join(CAPTURE_DIR, file))

    #         db.save_detection(label, score, file)
    #         st.success("저장했습니다.")


# ===========================================================
#  3. 이미지 검색
#  - 분류(전체 / 뽀로로 / 크롱 / 포비)를 고르면 DB 에서 검색해서 사진과 분류 결과를 보여줌
# ===========================================================

    st.divider()

    choices = {"All": None}
    for i in range(26):
        choices[chr(ord("A") + i)] = chr(ord("A") + i)

    choice = st.radio("Classification", list(choices), horizontal=True)

    rows = db.load_detections(name=choices[choice])

    if rows:
        df = pd.DataFrame(
            rows,
            columns=["No.", "Alphabet", "Probability", "Image"]
        )

        # on_select="rerun" : 행을 선택하면 화면 코드를 다시 실행하고, 선택한 행 번호를 event로 돌려줌
        event = st.dataframe(df, width="stretch", hide_index=True, on_select="rerun", selection_mode="single-row")

        if st.button("Look Image"):
            selected = event.selection.rows         # 선택한 행의 위치 목록

            if not selected:
                st.warning("Check Which Image You Want To Look")
            else:
                row = df.iloc[selected[0]]
                st.image(os.path.join(CAPTURE_DIR, row["Image"]), width=200)

except Exception as e:
    st.error("An Unexpected Error Occured.")
    # print(f"Error Message: {e}")
