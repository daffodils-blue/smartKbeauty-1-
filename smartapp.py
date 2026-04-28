import streamlit as st
from pathlib import Path
import textwrap

st.set_page_config(
    page_title="AI-AR 면접 메이크업 포트폴리오",
    page_icon="💄",
    layout="wide"
)

# 기본 예시 이미지 파일명입니다.
# app.py와 같은 폴더에 kimedu.png 파일을 같이 넣어야 처음 화면에 이미지가 보입니다.
DEFAULT_IMAGE = "kimedu.png"


def html(content: str):
    st.markdown(textwrap.dedent(content), unsafe_allow_html=True)


# -----------------------------
# CSS
# -----------------------------
html("""
<style>
body {
    background-color: #ffffff;
}

section[data-testid="stSidebar"] {
    background-color: #f0f2f6;
}

.main-card {
    background: linear-gradient(135deg, #ffe6e1, #fff0ec);
    padding: 56px 52px;
    border-radius: 34px;
    margin-bottom: 28px;
    box-shadow: 0 12px 32px rgba(150, 80, 80, 0.08);
}

.main-title {
    font-size: 46px;
    font-weight: 900;
    line-height: 1.2;
    color: #2d2d2d;
    margin-bottom: 24px;
}

.main-desc {
    font-size: 20px;
    line-height: 1.9;
    color: #555;
}

.section-title {
    font-size: 26px;
    font-weight: 900;
    color: #2d2d2d;
    margin-top: 30px;
    margin-bottom: 16px;
}

.sub-title {
    font-size: 22px;
    font-weight: 900;
    color: #343844;
    margin-top: 18px;
    margin-bottom: 10px;
}

.card {
    background-color: #ffffff;
    border: 1px solid #f2d8d3;
    border-radius: 24px;
    padding: 22px 24px;
    margin-bottom: 18px;
    box-shadow: 0 6px 20px rgba(100, 70, 70, 0.05);
}

.empty-pill {
    height: 64px;
    border-radius: 999px;
    border: 1px solid #f2d8d3;
    background-color: #ffffff;
    margin-bottom: 28px;
}

.caption {
    text-align: center;
    color: #9a9a9a;
    font-size: 14px;
    margin-top: 8px;
}

.info-box {
    background-color: #fff7f4;
    border: 1px solid #f2d8d3;
    border-radius: 20px;
    padding: 18px 20px;
    margin-bottom: 14px;
}

.keyword {
    display: inline-block;
    background-color: #fff1ed;
    border: 1px solid #f1cec5;
    border-radius: 999px;
    padding: 8px 14px;
    margin: 4px;
    font-weight: 800;
    color: #8f4d45;
}

.small-text {
    color: #666;
    line-height: 1.8;
    font-size: 16px;
}

.info-list {
    margin-top: 8px;
    padding-left: 20px;
    color: #343844;
    font-size: 17px;
    line-height: 1.9;
}

.profile-row {
    margin-bottom: 18px;
}

.profile-label {
    font-weight: 900;
    color: #343844;
    margin-bottom: 4px;
}

.profile-value {
    color: #666;
    font-size: 16px;
    line-height: 1.7;
}
</style>
""")


# -----------------------------
# 사이드바 입력값
# -----------------------------
st.sidebar.markdown("## 👤 나의 이미지 정보 입력")

name = st.sidebar.text_input("이름 또는 닉네임", value="김에듀")

job_field = st.sidebar.text_input(
    "지원 직무/분야",
    value="에듀테크 콘텐츠 기획자"
)

interview_options = [
    "교육/콘텐츠 직무 면접",
    "금융/사무/행정 직무 면접",
    "마케팅/기획 직무 면접",
    "서비스/영업 직무 면접",
    "디자인/콘텐츠 직무 면접"
]

interview_situation = st.sidebar.selectbox(
    "면접 상황",
    interview_options,
    index=0
)

skin_type_options = ["건성", "지성", "복합성", "민감성"]

skin_type = st.sidebar.selectbox(
    "피부 유형",
    skin_type_options,
    index=0
)

skin_tone_options = ["밝은 톤", "중간 톤", "차분한 톤"]

skin_tone = st.sidebar.selectbox(
    "피부톤",
    skin_tone_options,
    index=0
)

personal_color_options = ["봄 웜톤", "여름 쿨톤", "가을 웜톤", "겨울 쿨톤"]

personal_color = st.sidebar.selectbox(
    "퍼스널컬러",
    personal_color_options,
    index=0
)

face_shape_options = ["둥근형", "긴형", "각진형", "하트형", "계란형"]

face_shape = st.sidebar.selectbox(
    "얼굴형",
    face_shape_options,
    index=0
)

feature_options = [
    "눈이 또렷함",
    "인상이 부드러움",
    "입술이 도톰함",
    "피부가 깨끗함",
    "이목구비가 선명함"
]

features = st.sidebar.multiselect(
    "이목구비 특징",
    feature_options,
    default=["눈이 또렷함"]
)

uploaded_file = st.sidebar.file_uploader(
    "AR 가상 메이크업 결과 사진 업로드",
    type=["png", "jpg", "jpeg"]
)

memo = st.sidebar.text_area(
    "포트폴리오 메모",
    value="면접 상황에 맞는 단정함과 신뢰감을 중심으로 이미지메이킹 방향을 설계했습니다."
)


# -----------------------------
# 기본 이미지 처리
# -----------------------------
def get_image_to_show():
    default_image_path = Path(DEFAULT_IMAGE)

    if uploaded_file is not None:
        return uploaded_file, "업로드한 AR 가상 메이크업 결과"

    if default_image_path.exists():
        return str(default_image_path), "기본 예시 AR 가상 메이크업 결과"

    return None, "이미지 파일을 찾을 수 없습니다."


image_to_show, image_caption = get_image_to_show()


# -----------------------------
# 추천 로직
# -----------------------------
def get_image_direction(interview_situation, personal_color):
    if "교육/콘텐츠" in interview_situation:
        base = "차분함과 창의성이 함께 느껴지는 내추럴 로즈 베이지 메이크업"
    elif "금융/사무/행정" in interview_situation:
        base = "신뢰감과 안정감이 느껴지는 단정한 세미매트 메이크업"
    elif "마케팅/기획" in interview_situation:
        base = "센스와 명확함이 드러나는 밝고 생기 있는 메이크업"
    elif "서비스/영업" in interview_situation:
        base = "친근함과 생기가 느껴지는 호감형 메이크업"
    else:
        base = "개성과 깔끔함이 균형 있게 드러나는 감각적인 메이크업"

    if personal_color == "봄 웜톤":
        color = "코랄, 피치, 살구 계열 컬러로 밝고 친근한 이미지 강조"
    elif personal_color == "여름 쿨톤":
        color = "로즈, 라벤더, 뮤트 핑크 계열로 부드럽고 맑은 이미지 강조"
    elif personal_color == "가을 웜톤":
        color = "베이지, 브라운, 테라코타 계열로 차분하고 고급스러운 이미지 강조"
    else:
        color = "로즈 레드, 버건디, 플럼 계열을 절제해 선명하고 전문적인 이미지 강조"

    return base, color


image_direction, color_direction = get_image_direction(interview_situation, personal_color)


# -----------------------------
# 메인 화면
# -----------------------------
left_space, main_col, right_space = st.columns([0.12, 0.76, 0.12])

with main_col:
    html("""
    <div class="main-card">
        <div class="main-title">
            AI-AR 면접 메이크업 포트폴리오 💄
        </div>
        <div class="main-desc">
            피부 유형, 피부톤, 퍼스널컬러, 얼굴형, 이목구비를 바탕으로<br>
            면접 상황에 어울리는 개인 맞춤형 이미지메이킹 메이크업을 설계하는<br>
            포트폴리오 웹페이지입니다.
        </div>
    </div>
    """)

    col_a, col_b = st.columns(2)

    with col_a:
        html('<div class="empty-pill"></div>')

    with col_b:
        html('<div class="empty-pill"></div>')

    image_col, text_col = st.columns([1, 1.1])

    with image_col:
        html('<div class="section-title">📸 AR 가상 메이크업 이미지</div>')

        if image_to_show is not None:
            st.image(image_to_show, use_container_width=True)
            html(f'<div class="caption">{image_caption}</div>')
        else:
            st.warning("기본 이미지 파일이 없습니다. app.py와 같은 폴더에 kimedu.png를 넣어주세요.")

        html('<div class="empty-pill"></div>')

        html('<div class="section-title">🧾 입력된 이미지 분석 정보</div>')

        html(f"""
        <div class="card">
            <div class="profile-row">
                <div class="profile-label">이름</div>
                <div class="profile-value">{name}</div>
            </div>

            <div class="profile-row">
                <div class="profile-label">지원 직무/분야</div>
                <div class="profile-value">{job_field}</div>
            </div>

            <div class="profile-row">
                <div class="profile-label">면접 상황</div>
                <div class="profile-value">{interview_situation}</div>
            </div>

            <div class="profile-row">
                <div class="profile-label">피부 유형</div>
                <div class="profile-value">{skin_type}</div>
            </div>

            <div class="profile-row">
                <div class="profile-label">피부톤</div>
                <div class="profile-value">{skin_tone}</div>
            </div>

            <div class="profile-row">
                <div class="profile-label">퍼스널컬러</div>
                <div class="profile-value">{personal_color}</div>
            </div>

            <div class="profile-row">
                <div class="profile-label">얼굴형</div>
                <div class="profile-value">{face_shape}</div>
            </div>
        </div>
        """)

    with text_col:
        html('<div class="section-title">✨ 맞춤형 면접 메이크업 추천</div>')

        html('<div class="sub-title">1. 이미지메이킹 방향</div>')
        html(f"""
        <div class="info-box">
            <ul class="info-list">
                <li>{image_direction}</li>
                <li>{memo}</li>
            </ul>
        </div>
        """)

        html('<div class="sub-title">2. 베이스 메이크업</div>')
        html(f"""
        <div class="info-box">
            <ul class="info-list">
                <li>{skin_type} 피부를 고려해 얇고 균일한 베이스 사용</li>
                <li>면접 상황에서는 과한 광보다 깔끔한 세미매트 피부 표현 추천</li>
                <li>{skin_tone}에 맞춰 파운데이션 색상과 목 톤의 경계 확인</li>
            </ul>
        </div>
        """)

        html('<div class="sub-title">3. 컬러 메이크업</div>')
        html(f"""
        <div class="info-box">
            <ul class="info-list">
                <li>{color_direction}</li>
                <li>립은 MLBB 또는 코랄 계열로 생기와 단정함을 함께 연출</li>
                <li>블러셔는 얼굴 중앙보다 광대 바깥쪽에 은은하게 적용</li>
            </ul>
        </div>
        """)

        html('<div class="sub-title">4. 얼굴형 보완</div>')
        html(f"""
        <div class="info-box">
            <ul class="info-list">
                <li>{face_shape} 얼굴형의 장점을 살릴 수 있도록 자연스러운 윤곽 정리</li>
                <li>턱선과 얼굴 외곽은 과하지 않게 정리해 단정한 인상 완성</li>
                <li>면접에서는 과한 쉐딩보다 전체 조화와 깔끔함을 우선</li>
            </ul>
        </div>
        """)

        html('<div class="sub-title">5. 이목구비 포인트</div>')

        feature_tags = "".join([f'<span class="keyword">{feature}</span>' for feature in features])

        html(f"""
        <div class="info-box">
            {feature_tags}
            <br><br>
            <ul class="info-list">
                <li>눈썹은 자연스럽고 정돈된 형태로 신뢰감 강조</li>
                <li>눈매는 또렷하지만 과하지 않게 표현</li>
                <li>전체 메이크업은 면접 TPO에 맞게 절제된 분위기로 완성</li>
            </ul>
        </div>
        """)

    html('<div class="section-title">📌 면접 전 최종 체크리스트</div>')

    check_col1, check_col2, check_col3 = st.columns(3)

    with check_col1:
        html("""
        <div class="card">
            <b>대면 면접</b><br><br>
            ✓ 피부 표현이 너무 두껍지 않은지 확인<br>
            ✓ 립 컬러가 과하게 튀지 않는지 확인<br>
            ✓ 눈썹과 헤어라인이 단정한지 확인
        </div>
        """)

    with check_col2:
        html("""
        <div class="card">
            <b>비대면 면접</b><br><br>
            ✓ 카메라 화면에서 얼굴이 흐려 보이지 않는지 확인<br>
            ✓ 눈썹과 립의 선명도 확인<br>
            ✓ 조명 아래 피부 번들거림 확인
        </div>
        """)

    with check_col3:
        html("""
        <div class="card">
            <b>최종 이미지</b><br><br>
            ✓ 신뢰감과 단정함이 느껴지는지 확인<br>
            ✓ 지원 직무 이미지와 어울리는지 확인<br>
            ✓ 나의 강점이 자연스럽게 드러나는지 확인
        </div>
        """)

    html("""
    <div class="main-card" style="margin-top: 36px;">
        <div class="main-title" style="font-size: 34px;">
            면접 메이크업의 목표는 더 화려해지는 것이 아니라,<br>
            나의 강점을 단정하고 신뢰감 있게 전달하는 것입니다.
        </div>
    </div>
    """)
