# 카페인 & 수면 분석기

고등학교 솔버톤 프로젝트용 Streamlit 웹 앱입니다.

## 현재 구현된 기능
- 몸무게 입력
- 연령대 선택
- 기상 예정 시각 입력
- 마지막 카페인 섭취 시각 입력
- 입력값을 Streamlit 세션에 임시 저장하고 확인

현재 파일은 프로젝트의 **1단계(사용자 정보 입력 화면)** 구현본입니다.  
음료별 카페인 함량 계산, 권장량 비교, 잔존 카페인 추정, 수면 기록 분석 및 Kaplan-Meier 분석은 다음 단계에서 추가합니다.

## 로컬에서 실행하기

Python을 설치한 뒤 프로젝트 폴더에서 아래 명령어를 실행합니다.

```bash
pip install -r requirements.txt
streamlit run app.py
```

## GitHub에 올리기
저장소의 최상위 폴더에 `app.py`, `requirements.txt`, `README.md`를 올립니다.

## Streamlit Community Cloud 배포
1. Streamlit Community Cloud에 로그인합니다.
2. GitHub 저장소를 연결합니다.
3. Main file path에 `app.py`를 지정합니다.
4. Deploy를 누릅니다.

## 주의
초기 화면의 몸무게와 시간은 예시 입력값입니다. 카페인 반감기와 개인별 대사 차이는 실제 사용자마다 다르며, 이 앱은 의료적 진단이나 치료 지침을 제공하지 않습니다.
