import streamlit as st
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
import os
load_dotenv()

SENDER_EMAIL = os.getenv("SENDER_EMAIL")
SENDER_PASSWORD = os.getenv("SENDER_PASSWORD")
RECEIVER_EMAIL = os.getenv("RECEIVER_EMAIL")

def send_email(data: dict):
    msg = MIMEMultipart()
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECEIVER_EMAIL
    msg["Subject"] = f"[CLASS CONNECT 신청] {data['name']} ({data['age']}세)"
    body = f"""
CLASS CONNECT 소개팅 신청
━━━━━━━━━━━━━━━━━━━━━━
이름       : {data['name']}
나이       : {data['age']}세
성별       : {data['gender']}
직장/직업  : {data['job']}
거주 지역  : {data['region']}
키         : {data['height']}cm
학력       : {data['education']}
연소득     : {data['income']}
자기소개   :
{data['intro']}
이상형     :
{data['ideal']}
━━━━━━━━━━━━━━━━━━━━━━
    """
    msg.attach(MIMEText(body, "plain", "utf-8"))
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, msg.as_string())

st.set_page_config(page_title="CLASS CONNECT", page_icon="💎", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@200;300;400&family=Montserrat:wght@200;300;400&display=swap');

* { color: #ffffff !important; }

html, body, .stApp, [class*="css"] {
    background-color: #080808 !important;
    font-family: 'Montserrat', sans-serif;
}

/* 히어로 */
.hero {
    text-align: center;
    padding: 72px 16px 56px;
    border-bottom: 1px solid #c9a84c33;
    background: radial-gradient(ellipse at 50% -20%, #c9a84c14 0%, transparent 65%);
    position: relative;
}

.logo-text {
    font-family: 'Montserrat', sans-serif;
    font-weight: 200;
    font-size: 10px;
    letter-spacing: 7px;
    color: #c9a84c !important;
    text-transform: uppercase;
    margin-bottom: 28px;
}

.hero-title {
    font-family: 'Noto Serif KR', serif;
    font-weight: 200;
    font-size: 56px;
    color: #ffffff !important;
    letter-spacing: 8px;
    margin: 0 0 16px;
    line-height: 1.2;
}

.hero-sub {
    font-family: 'Montserrat', sans-serif;
    font-weight: 200;
    font-size: 11px;
    letter-spacing: 4px;
    color: #c9a84ccc !important;
    text-transform: uppercase;
    margin-bottom: 40px;
}

.gold-line {
    width: 50px;
    height: 1px;
    background: linear-gradient(90deg, transparent, #c9a84c, transparent);
    margin: 0 auto 36px;
}

.badge-row {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 28px;
}

.badge {
    font-family: 'Montserrat', sans-serif;
    font-size: 9px;
    letter-spacing: 3px;
    color: #ffffffaa !important;
    text-transform: uppercase;
    display: flex;
    align-items: center;
    gap: 7px;
}

.badge-dot {
    width: 5px;
    height: 5px;
    background: #c9a84c;
    border-radius: 50%;
    display: inline-block;
    flex-shrink: 0;
}

/* 중간 소개 문구 */
.intro-section {
    text-align: center;
    padding: 56px 16px 40px;
    border-bottom: 1px solid #ffffff08;
}

/* 섹션 라벨 */
.sec-label {
    font-family: 'Montserrat', sans-serif;
    font-weight: 300;
    font-size: 9px;
    letter-spacing: 5px;
    color: #c9a84c !important;
    text-transform: uppercase;
    margin: 44px 0 20px;
    padding-bottom: 12px;
    border-bottom: 1px solid #c9a84c33;
    display: flex;
    align-items: center;
    gap: 12px;
}

.sec-label::before {
    content: '';
    display: inline-block;
    width: 16px;
    height: 1px;
    background: #c9a84c;
    flex-shrink: 0;
}

/* 입력 라벨 */
.stTextInput > label,
.stNumberInput > label,
.stTextArea > label,
.stSelectbox > label,
.stRadio > label {
    font-family: 'Montserrat', sans-serif !important;
    font-size: 9px !important;
    font-weight: 300 !important;
    letter-spacing: 3px !important;
    text-transform: uppercase !important;
    color: #ffffffbb !important;
    margin-bottom: 6px !important;
}

/* 입력 박스 */
.stTextInput > div > div > input,
.stNumberInput > div > div > input,
.stTextArea > div > div > textarea {
    background-color: #0f0f0f !important;
    border: 1px solid #c9a84c44 !important;
    border-radius: 0px !important;
    color: #ffffff !important;
    font-family: 'Noto Serif KR', serif !important;
    font-size: 15px !important;
    font-weight: 200 !important;
    padding: 14px 16px !important;
}

.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus,
.stNumberInput > div > div > input:focus {
    border-color: #c9a84c !important;
    box-shadow: 0 0 0 1px #c9a84c33 !important;
}

/* 셀렉트박스 */
.stSelectbox > div > div {
    background-color: #0f0f0f !important;
    border: 1px solid #c9a84c44 !important;
    border-radius: 0px !important;
    color: #ffffff !important;
}

/* 라디오 */
.stRadio > div {
    gap: 20px !important;
    flex-direction: row !important;
}

.stRadio > div > label {
    font-family: 'Noto Serif KR', serif !important;
    font-size: 14px !important;
    color: #ffffff !important;
    text-transform: none !important;
    background: #0f0f0f !important;
    border: 1px solid #c9a84c44 !important;
    padding: 8px 20px !important;
    border-radius: 0 !important;
}

/* 제출 버튼 */
.stFormSubmitButton > button {
    background: linear-gradient(135deg, #c9a84c22, #c9a84c11) !important;
    border: 1px solid #c9a84c !important;
    border-radius: 0 !important;
    color: #c9a84c !important;
    font-family: 'Montserrat', sans-serif !important;
    font-size: 10px !important;
    font-weight: 300 !important;
    letter-spacing: 6px !important;
    text-transform: uppercase !important;
    padding: 20px !important;
    width: 100% !important;
    margin-top: 36px !important;
    transition: all 0.4s !important;
}

.stFormSubmitButton > button:hover {
    background: #c9a84c22 !important;
    box-shadow: 0 0 24px #c9a84c22 !important;
}

/* 체크박스 */
.stCheckbox {
    margin-top: 28px !important;
    padding: 16px !important;
    border: 1px solid #ffffff10 !important;
    background: #0f0f0f !important;
}

.stCheckbox > label {
    font-family: 'Montserrat', sans-serif !important;
    font-size: 10px !important;
    letter-spacing: 1px !important;
    color: #ffffffcc !important;
    text-transform: none !important;
}

/* 폼 테두리 제거 */
div[data-testid="stForm"] {
    border: none !important;
    padding: 0 !important;
    background: transparent !important;
}

/* placeholder */
::placeholder { color: #ffffff44 !important; }

/* 푸터 */
.footer {
    text-align: center;
    font-family: 'Montserrat', sans-serif;
    font-size: 8px;
    letter-spacing: 3px;
    color: #ffffff33 !important;
    text-transform: uppercase;
    padding: 56px 0 32px;
    border-top: 1px solid #ffffff08;
    margin-top: 40px;
}
</style>

<div class="hero">
    <div class="logo-text">Verified &nbsp;·&nbsp; Premium &nbsp;·&nbsp; Exclusive</div>
    <h1 class="hero-title">클래스 커넥트</h1>
    <p class="hero-sub">검증된 품격 있는 만남</p>
    <div class="gold-line"></div>
    <div class="badge-row">
        <span class="badge"><span class="badge-dot"></span>신원 검증</span>
        <span class="badge"><span class="badge-dot"></span>직업 확인</span>
        <span class="badge"><span class="badge-dot"></span>프리미엄 매칭</span>
        <span class="badge"><span class="badge-dot"></span>100% 비공개</span>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="intro-section">
    <p style="font-family:'Noto Serif KR',serif; font-size:19px; font-weight:200; color:#ffffff !important; letter-spacing:3px; line-height:2; margin-bottom:16px;">
        오직 검증된 분들을 위한<br>특별한 연결
    </p>
    <div style="width:30px; height:1px; background:#c9a84c; margin:20px auto;"></div>
    <p style="font-family:'Montserrat',sans-serif; font-size:10px; letter-spacing:2px; color:#ffffff88 !important; line-height:1.8;">
        신청서 작성 후 담당자 검토를 통해<br>개별 매칭이 진행됩니다
    </p>
</div>
""", unsafe_allow_html=True)

with st.form("class_connect_form"):

    st.markdown('<div class="sec-label">기본 정보</div>', unsafe_allow_html=True)
    name = st.text_input("이름 *", placeholder="성함을 입력해주세요")
    age = st.number_input("나이 *", min_value=25, max_value=55, value=30)
    gender = st.radio("성별 *", ["남성", "여성"])
    height = st.number_input("키 (cm) *", min_value=150, max_value=210, value=170)
    region = st.selectbox("거주 지역 *", [
        "서울 강남", "서울 서초", "서울 용산", "서울 기타",
        "경기", "부산", "대구", "인천", "광주", "대전", "기타"
    ])

    st.markdown('<div class="sec-label">검증 정보</div>', unsafe_allow_html=True)
    job = st.text_input("직장 / 직업 *", placeholder="예: 삼성전자 수석연구원 / 변호사")
    education = st.selectbox("최종 학력", [
        "대졸", "대학원졸 (석사)", "대학원졸 (박사)", "해외대학교졸"
    ])
    income = st.selectbox("연소득", [
        "5천만원 이상", "1억원 이상", "2억원 이상", "3억원 이상", "직접 기재 안함"
    ])

    st.markdown('<div class="sec-label">자기소개 & 이상형</div>', unsafe_allow_html=True)
    intro = st.text_area("자기소개 *", placeholder="성격, 취미, 라이프스타일, 가치관 등을 자유롭게 작성해주세요.", height=140)
    ideal = st.text_area("이상형", placeholder="바라시는 상대방의 조건을 자유롭게 작성해주세요.", height=110)

    agree = st.checkbox("수집된 개인정보는 매칭 목적으로만 활용되며 철저히 보호됨에 동의합니다")
    submitted = st.form_submit_button("✦  신청서 제출하기  ✦")

if submitted:
    if not all([name, job, intro, agree]):
        st.error("필수 항목을 모두 입력하고 개인정보 동의를 체크해주세요.")
    else:
        data = {
            "name": name, "age": age, "gender": gender,
            "job": job, "region": region, "height": height,
            "education": education, "income": income,
            "intro": intro, "ideal": ideal if ideal else "미작성"
        }
        try:
            with st.spinner("신청서를 전송 중입니다..."):
                send_email(data)
            st.success("신청서가 접수되었습니다. 담당자 검토 후 개별 연락드리겠습니다.")
            st.balloons()
        except Exception as e:
            st.error(f"전송 중 오류가 발생했습니다: {e}")

st.markdown("""
<div class="footer">
    © 2025 Class Connect &nbsp;·&nbsp; All Rights Reserved &nbsp;·&nbsp; Premium Matchmaking Service
</div>
""", unsafe_allow_html=True)
