import pandas as pd
import streamlit as st
import joblib
rf_model = joblib.load('tomato_model.yujin.pkl')


# 1. 페이지 설정 및 제목 (귀여운 토마토 아이콘 적용)
st.set_page_config(page_title="토마토 착과율 예측기", page_icon="🍅", layout="centered")

st.title("🍅 방울토마토 착과율 예측기 🍅")
st.markdown("---")
st.subheader("실시간 농장 환경 데이터를 입력해 주세요! ✨")

# 2. 사용자 입력 받기 (사이드바 또는 메인 화면에 슬라이더로 배치)
# 슬라이더의 (min_value, max_value, default_value)는 상황에 맞게 조절 가능합니다.
temp = st.slider("🌡️ 내부 온도 입력 (°C)", 0.0, 50.0, 25.0, step=0.1)
humidity = st.slider("💧 내부 습도 입력 (%)", 0.0, 100.0, 60.0, step=0.1)
soil_temp = st.slider("🌱 지온(토양 온도) 입력 (°C)", 0.0, 50.0, 18.0, step=0.1)

st.markdown("---")

# 3. DataFrame으로 변환 (예측 모델 입력용)
input_data = pd.DataFrame(
    [[temp, humidity, soil_temp]], columns=["내부온도", "내부습도", "지온"]
)

# 데이터 확인용 (선택 사항 - 귀엽게 접이식 메뉴로 제공)
with st.expander("📊 내가 입력한 데이터 확인하기"):
    st.dataframe(input_data)

# 4. 예측 및 결과 출력 버튼
if st.button("🍅 착과율 예측하기 🍅", use_container_width=True):
    # 예측 수행
    predicted = rf_model.predict(input_data)

    # 귀여운 풍선 효과 추가! 🎉
    st.balloons()

    # 결과 강조 창
    st.success("✨ 예측이 완료되었습니다! ✨")

    # 대형 메트릭 카드로 결과 보여주기
    st.metric(label="📊 예상 착과율", value=f"{predicted[0]:.1f} %")

    # 결과에 따른 귀여운 한마디
    if predicted[0] >= 70:
        st.write("🍅 대박! 토마토가 아주 주렁주렁 열릴 환경이에요! 🥰")
    elif predicted[0] >= 40:
        st.write("🍅 무럭무럭 잘 자라고 있네요! 조금만 더 신경 써주세요! ☀️")
    else:
        st.write("🍅 환경 관리가 조금 필요해 보여요! 힘내라 토마토! 💪")