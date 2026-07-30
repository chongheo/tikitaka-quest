import streamlit as st
import pandas as pd
from gtts import gTTS
import io

# 브라우저 타이틀 설정
st.set_page_config(page_title="티키타카 퀘스트", page_icon="💡")

st.title("💡 하버드식 티키타카 퀘스트")
st.write("AI 멘토가 전하는 지혜와 공감의 한마디를 들어보세요!")

# CSV 파일 읽기
try:
    df = pd.read_csv("dialogues.csv")
    
    # 1. 테마 선택
    themes = df['테마'].unique()
    selected_theme = st.selectbox("어떤 고민이 있나요?", themes)
    
    # 2. 상황 선택
    filtered_df = df[df['테마'] == selected_theme]
    situations = filtered_df['상황'].tolist()
    selected_situation = st.selectbox("구체적인 상황을 선택하세요:", situations)
    
    # 선택된 대화 가져오기
    row = filtered_df[filtered_df['상황'] == selected_situation].iloc[0]
    eng_text = row['영어대화']
    kor_text = row['한국어대화']
    
    # 화면 출력
    st.info(f"**🇺🇸 English:** {eng_text}")
    st.success(f"**🇰🇷 한국어:** {kor_text}")
    
    # 3. 음성 재생
    st.write("---")
    lang = st.radio("목소리 언어 선택:", ("한국어", "English"))
    
    if st.button("🔊 멘토의 목소리 듣기"):
        selected_lang = 'ko' if lang == "한국어" else 'en'
        text_to_speak = kor_text if lang == "한국어" else eng_text
        
        # 음성 생성
        tts = gTTS(text=text_to_speak, lang=selected_lang)
        fp = io.BytesIO()
        tts.write_to_fp(fp)
        
        # 오디오 플레이어 출력
        st.audio(fp.getvalue(), format='audio/mp3')
        st.balloons()
        
except Exception as e:
    st.error("dialogues.csv 파일을 확인해 주세요!")