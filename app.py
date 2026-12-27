import streamlit as st
from datetime import time

# 웹페이지 기본 설정
st.set_page_config(
    page_title="카페인 & 수면 분석기",
    page_icon="☕",
    layout="centered"
)

st.title("☕ 카페인 & 수면 분석기")
st.write(
    "오늘 섭취한 카페인 양을 확인하고 "
    "건강한 수면 습관을 만들어 보세요."
)
st.divider()

# 1. 사용자 정보 입력
st.subheader("1. 사용자 정보 입력")

weight = st.number_input(
    "몸무게 (kg)",
    min_value=1.0,
    max_value=200.0,
    value=60.0,
    step=0.5
)

age_group = st.selectbox(
    "연령대를 선택하세요.",
    ["청소년", "성인"]
)

wake_time = st.time_input(
    "기상 예정 시각",
    value=time(7, 0)
)

st.divider()

# 2. 카페인 섭취 시각 입력
st.subheader("2. 카페인 섭취 정보")

drink_time = st.time_input(
    "카페인을 마지막으로 섭취한 시각",
    value=time(15, 0)
)

st.caption(
    "※ 여러 음료를 마신 경우 음료별 섭취 시각은 "
    "후속 단계에서 각각 입력하도록 확장할 예정입니다."
)

st.divider()

# 3. 입력값 확인 및 다음 단계 준비
if st.button("입력 정보 확인", use_container_width=True):
    if weight <= 0:
        st.error("올바른 몸무게를 입력해 주세요.")
    else:
        # 다른 화면에서도 사용할 수 있도록 세션에 저장
        st.session_state["weight"] = weight
        st.session_state["age_group"] = age_group
        st.session_state["wake_time"] = wake_time
        st.session_state["drink_time"] = drink_time

        st.success("사용자 정보가 정상적으로 입력되었습니다.")
        st.write("### 입력 정보 확인")
        st.write(f"몸무게: {weight:.1f} kg")
        st.write(f"연령대: {age_group}")
        st.write(f"기상 예정 시각: {wake_time.strftime('%H:%M')}")
        st.write(f"마지막 카페인 섭취 시각: {drink_time.strftime('%H:%M')}")

        st.info(
            "현재 버전은 사용자 정보 입력 단계입니다. "
            "다음 단계에서 음료별 카페인 섭취량 계산 기능을 추가합니다."
        )

st.caption(
    "주의: 화면의 초기 몸무게와 시간은 입력 편의를 위한 예시값이며, "
    "의학적 진단이나 개인별 수면 안전 기준을 제공하지 않습니다."
)
