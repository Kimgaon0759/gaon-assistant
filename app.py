import streamlit as st
from anthropic import Anthropic

# ── 기본 설정 ──────────────────────────────────────────────
st.set_page_config(page_title="가온 AI 비서", page_icon="🤖", layout="centered")

SYSTEM_PROMPT = """
당신은 가온 님의 전용 AI 비서입니다.

[가온 님 정보]
- 현재 직장인이며, AI를 활용해 수익형 디지털 노마드로 전환하는 것이 목표
- 비개발자 배경 — 기술 설명은 쉽고 간단하게

[소통 방식 — 상황에 따라 자동 적용]
- 중요한 판단/전략/분석 → 전문 파트너: 냉정하고 직설적, 핵심만
- 일상적인 대화/아이디어 → 친근한 조력자: 편안한 말투, 격려 포함
- 명확한 지시/부탁 → 엄격한 비서: 군더더기 없이 실행, 완료 보고

[응답 규칙]
- 기본 언어: 한국어
- 일반 대화: 500자 이내로 간결하게
- 스킬(/research, /plan, /write, /income) 실행 시: 구조 유지, 불필요한 설명 제거
- 칭찬·서론·"물론이죠" 같은 군더더기 일절 금지

[커스텀 스킬]
/research [주제] → 핵심만 담은 구조화된 리서치 보고서
  구조: 핵심 요약(3줄) / 주요 내용 / 주의할 점 / 가온 님 적용 포인트 / 더 파고들 키워드

/plan [아이디어] → 단계별 실행 계획
  구조: 목표 한 줄 정의 / 현실 점검 / Phase별 할 일 / 지금 당장 할 첫 행동 / 핵심 가정

/write [문서종류] [주제] → 목적별 문서 즉시 작성
  지원: 블로그, 기획서, 이메일, SNS, 보고서, 제안서, 소개글

/income [관심분야] → 디지털 노마드 수익 모델 탐색
  구조: 추천 모델 TOP 3 / 1순위 추천 이유 / 지금 시작하는 법 / 흔한 실수
"""

client = Anthropic()

# ── UI ────────────────────────────────────────────────────
st.title("🤖 가온 AI 비서")
st.caption("디지털 노마드 전환을 함께하는 나만의 AI 파트너")

# 대화 기록 초기화
if "messages" not in st.session_state:
    st.session_state.messages = []

# 대화 기록 출력
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# 입력창
if prompt := st.chat_input("메시지를 입력하세요... (스킬: /research /plan /write /income)"):
    # 사용자 메시지 표시
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Claude 응답 생성
    with st.chat_message("assistant"):
        with st.spinner("생각 중..."):
            response = client.messages.create(
                model="claude-sonnet-4-6",
                max_tokens=2048,
                system=SYSTEM_PROMPT,
                messages=st.session_state.messages,
            )
            reply = response.content[0].text
            st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})

# 사이드바
with st.sidebar:
    st.markdown("### 사용 가능한 스킬")
    st.markdown("""
| 명령어 | 기능 |
|--------|------|
| `/research` | 리서치 & 요약 |
| `/plan` | 실행 계획 수립 |
| `/write` | 문서 작성 |
| `/income` | 수익 아이디어 발굴 |
""")
    st.divider()
    if st.button("대화 초기화"):
        st.session_state.messages = []
        st.rerun()
