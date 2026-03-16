# -*- coding: utf-8 -*-
"""
블로그 스타일 정의 모듈
3가지 스타일의 구조와 패턴을 정의합니다.
"""
import random


# ──────────────────────────────────────────
# 공통 브랜딩 블록
# ──────────────────────────────────────────

BRANDING_INTROS = [
    (
        "앵콜을 부르는 강사!\n\n"
        "소개가 소개를 부르는 교육원\n\n"
        "​\n\n"
        "앵콜교육 1위 섭외 교육원\n\n"
        "고용노동부지정기관\n\n"
        "인류의지혜입니다."
    ),
    (
        "소문이 강의 요청으로\n\n"
        "강의 요청이 앵콜강의로 이어지는\n\n"
        "교육의 명가\n\n"
        "​\n\n"
        "인류의지혜입니다."
    ),
]

TRUST_UP_BLOCK = (
    "※ 잠시만요! ※\n\n"
    "< 회사와 강사님에 대한 >\n\n"
    "신뢰 UP↑ Time\n\n"
    "​\n\n"
    "인류의지혜 뉴스기사 모음\n\n"
    "여기에\n\n"
    "▼\n\n"
    "https://blog.naver.com/present9089/223303646381"
)

ENDING_PROMO = (
    "1. 지루할 틈이 없는 교육\n\n"
    "2. 수강생이 함께 참여하는 교육\n\n"
    "3. 먼저 앵콜 강의를\n\n"
    "요청할 수밖에 없는 교육원\n\n"
    "인류의지혜는\n\n"
    "이 모든 조건을 갖췄습니다!\n\n"
    "​\n\n"
    "이 모든 혜택이 있는\n\n"
    "차원이 다른 교육원!\n\n"
    "​\n\n"
    "강의가 궁금하시다면\n\n"
    "유튜브와 Naver 검색 ㄱㄱ!\n\n"
    "​\n\n"
    "'인류의지혜'\n\n"
    "'이현실 원장' 검색!\n\n"
    "​\n\n"
    "생생한 강의 현장도 함께\n\n"
    "확인하실 수 있습니다!"
)

ENDING_INSTRUCTOR = (
    "10년 이상의 베테랑 전문가 집단\n\n"
    "강사진\n\n"
    "업계 최고 실력을 자랑하는\n\n"
    "이현실 원장님이\n\n"
    "직. 접.!\n\n"
    "발로 뛰며 소통하고 있습니다.\n\n"
    "​\n\n"
    "*아래 링크를 통해\n\n"
    "강의 질의를 하실 수 있습니다.\n\n"
    "https://blog.naver.com/present9089/223115993812"
)

CLOSING = "읽어주셔서 감사합니다 ^^"


# ──────────────────────────────────────────
# 제목 생성 헬퍼
# ──────────────────────────────────────────

def generate_title_style1(topic, hook_keyword):
    """스타일1: '이것' 류 후킹 제목"""
    templates = [
        f"{topic}, {topic.split()[0]}은 '이것'의 불균형이 원인입니다.",
        f"{topic}, '이것'만 알면 예방할 수 있습니다.",
        f"{topic}, 원인은 바로 '이것'에 있었습니다.",
        f"{topic}, 바로 '{hook_keyword}'이 문제의 시작입니다.",
    ]
    return random.choice(templates)


def generate_title_style2(topic, count="5"):
    """스타일2: 숫자 유형 분류 제목"""
    templates = [
        f"{topic} {count}가지 유형 모르면 손해!",
        f"{topic} 반드시 알아야 할 {count}가지 유형!",
        f"{topic} {count}가지 핵심 유형 총정리!",
        f"{topic} 현장에서 가장 많은 {count}가지 사례!",
    ]
    return random.choice(templates)


def generate_title_style3(topic):
    """스타일3: 감성 후킹 제목"""
    templates = [
        f"{topic}, 하는 사람들은 '절.대.로' 모르는 당하는 사람들의 속마음",
        f"{topic}, 당사자만 모르는 주변의 '진.짜.' 속마음",
        f"{topic}, 아무도 말하지 않는 '진.실.'",
        f"{topic}, 겪어본 사람만 아는 그 마음",
    ]
    return random.choice(templates)


# ──────────────────────────────────────────
# 피드백 블록
# ──────────────────────────────────────────

FEEDBACK_TEMPLATES = [
    (
        "안녕하세요.\n"
        "○○○입니다.\n"
        "○○○에 대해 좋은 강의를 해주셔서 대단히 감사드립니다.\n\n"
        "실제 경험할 수 있는 다양한 사례를 바탕으로\n"
        "이해할 수 있는 뜻깊은 교육이었습니다.\n\n"
        "앞으로도 자주 연락드리도록 하겠습니다.\n"
        "감사합니다."
    ),
    (
        "강사님 이뻐요~~\n"
        "귀여우세요^^\n\n"
        "새로운 방식의 연수였습니다!"
    ),
    (
        "강사님과 연수 참여자가\n"
        "같이 만들어가는 강의 방법이\n"
        "인상적임!\n\n"
        "졸릴 시간 없이\n"
        "강의가 잼나네요!"
    ),
    (
        "처음 알았던 내용들이 많아서 놀랐어요.\n"
        "당장 팀에 가서 공유하고 싶어요!\n\n"
        "역시 명강사시네요!!"
    ),
]


# ──────────────────────────────────────────
# 스타일 1: 사례 시나리오 중심
# ──────────────────────────────────────────

def generate_style1(topic, subtopic, scenario, company_name="인류의지혜"):
    """
    스타일1 블로그 생성
    - topic: 교육 주제 (예: '갑질예방교육')
    - subtopic: 핵심 키워드 (예: '권력의 불균형')
    - scenario: dict with keys: situation, person_a, person_b, dialogues, analysis, conclusion
    """
    sections = []

    # 1) 제목
    title = generate_title_style1(topic, subtopic)
    sections.append(f"제목:\n{title}")

    # 2) 브랜딩 인트로
    sections.append(f"본문:\n{random.choice(BRANDING_INTROS)}")

    # 3) 현장 사진 1
    sections.append(f"[강의 현장 사진]\n현장사진 설명: {title}1")

    # 4) 신뢰 UP
    sections.append(TRUST_UP_BLOCK)

    # 5) 주제 도입
    intro = (
        f"{topic}\n\n"
        f"{subtopic}에 대해 알아보겠습니다.\n\n"
        "​\n\n"
        "정말로 강의 잘~ 하는\n\n"
        "그런 강사님 없을까요?\n\n"
        "왜?!\n\n"
        "없겠어요!!\n\n"
        "​\n\n"
        "여기 있습니다\n\n"
        "^_^\n\n"
        "​\n\n"
        "교육을 직접 받은\n\n"
        "교육담당자님들이\n\n"
        "다음 강의를 또다시 요청하는\n\n"
        "그런 강사님!"
    )
    sections.append(intro)

    # 6) 현장 사진 2
    sections.append(f"[강의 현장 사진]\n현장사진 설명: {title}2")

    # 7) 피드백
    sections.append("여.기.\n\n있습니다!!")
    fb = random.sample(FEEDBACK_TEMPLATES, min(2, len(FEEDBACK_TEMPLATES)))
    for i, f in enumerate(fb, 1):
        sections.append(f"[강의 후기 사진]\n사진 설명: {title}_피드백{i}\n\n{f}")

    # 8) 본론 - 주제 설명
    topic_body = (
        f"그럼 이어서\n"
        f"{subtopic}에 대해 알아보겠습니다.\n\n"
        f"{scenario['situation']}"
    )
    sections.append(topic_body)

    # 9) 현장 사진 3
    sections.append(f"[강의 현장 사진]\n현장사진 설명: {title}3")

    # 10) 사례 스케치 (대화)
    sections.append("사례 스케치")
    sections.append(scenario.get("scene_intro", "어느 날,\n\n다음과 같은 상황이 발생합니다."))

    for d in scenario.get("dialogues", []):
        speaker = d["speaker"]
        line = d["line"]
        sections.append(f"{line}\n\n{speaker}")

    # 11) 사례 분석
    sections.append(f"사례 분석\n\n{scenario['analysis']}")

    # 12) 결론
    sections.append(f"결론\n\n{scenario['conclusion']}")

    # 13) 다음 예고
    next_topic = scenario.get("next_preview", "다음 시간에는 관련 조직문화에 대해서 알아보겠습니다.")
    sections.append(f"이번 시간에는\n{subtopic}에 대한 사례를 다뤄보았습니다.\n\n{next_topic}")

    # 14) 프로모션
    sections.append(ENDING_PROMO)
    sections.append("[동영상]")
    sections.append(ENDING_INSTRUCTOR)
    sections.append(CLOSING)

    return "\n\n\n".join(sections)


# ──────────────────────────────────────────
# 스타일 2: 유형 분류 중심
# ──────────────────────────────────────────

def generate_style2(topic, types_list, company_target="", company_name="인류의지혜"):
    """
    스타일2 블로그 생성
    - topic: 교육 주제
    - types_list: list of dicts [{"name": "...", "desc": "...", "example": "..."}]
    - company_target: 교육 대상 회사 (예: '○○하이텍')
    """
    sections = []
    count = str(len(types_list))

    # 1) 제목
    title = generate_title_style2(topic, count)
    sections.append(f"제목:\n{title}")

    # 2) 본문 시작
    sections.append("본문:\n\n안녕하세요.")
    sections.append(random.choice(BRANDING_INTROS))

    # 3) 현장 사진
    sections.append(f"[강의 현장 사진]\n현장사진 설명: {company_name} 강의현장")

    # 4) 감성 도입
    hook_questions = [
        "남에게 말 못 할 고충\n\n"
        "직장 상사의 교묘한 괴롭힘\n\n"
        "​상사의 부당한 업무지시\n\n"
        '"혹시 지금 겪고 계시나요?"',

        "직장에서의 스트레스\n\n"
        "동료와의 갈등\n\n"
        "​해결되지 않는 고민들\n\n"
        '"혹시 공감되시나요?"',
    ]
    sections.append(random.choice(hook_questions))

    # 5) 교육 설명
    if company_target:
        edu_desc = (
            f"이번 시간에는\n\n"
            f"{company_target}에서\n\n"
            f"{topic}을 진행하였습니다."
        )
    else:
        edu_desc = (
            f"이번 시간에는\n\n"
            f"{topic}을 진행하였습니다."
        )
    sections.append(edu_desc)

    # 6) 유형 목차
    toc_lines = [f"{i+1}. {t['name']}" for i, t in enumerate(types_list)]
    sections.append("\n".join(toc_lines))

    # 7) 유형 본론 전환
    sections.append(
        f"직장에서 일어나는\n"
        f"{topic}의 대부분은\n"
        "사람과 사람 사이에서 일어나는\n"
        "크고 작은\n"
        "오해로부터 시작됩니다.\n\n"
        f"{count}가지 유형을\n"
        "알아보겠습니다."
    )

    # 8) 각 유형 상세
    for i, t in enumerate(types_list):
        section = (
            f"{i+1}. {t['name']}\n\n"
            f"- {t['desc']}\n\n"
            f"​\n\n"
            f"ex) {t['example']}"
        )
        sections.append(section)

        # 중간 사진 (홀수 번째)
        if (i + 1) % 2 == 0:
            sections.append(f"[강의 현장 사진]\n현장사진 설명: {company_name} 강의 현장({topic})")

    # 9) 교육 반응
    sections.append(
        "교육생분들의 만족감이 얼마나 높은지\n\n"
        "강의 사진에서도\n\n"
        "현장의 분위기가 물씬 느껴집니다.\n\n"
        "​\n\n"
        "그래서\n\n"
        "'이. 런.'\n\n"
        "피드백도 받아볼 수 있었는데요!"
    )

    # 10) 피드백
    fb = random.sample(FEEDBACK_TEMPLATES, min(2, len(FEEDBACK_TEMPLATES)))
    for i, f in enumerate(fb, 1):
        sections.append(f"[강의 후기 사진]\n사진 설명: {topic} 피드백{i}\n\n{f}")

    # 11) 프로모션
    sections.append(ENDING_PROMO.replace(
        "인류의지혜는\n\n이 모든 조건을 갖췄습니다!",
        f"{company_name}는\n\n이 모든 조건을 갖췄습니다!"
    ))
    sections.append(ENDING_INSTRUCTOR)

    # 12) 다음 예고 & 마무리
    sections.append(
        f"다음 시간에는\n\n"
        f"{topic} 해법에\n\n"
        "대해서 알아보겠습니다.\n\n"
        "​\n\n"
        "감사합니다!"
    )

    return "\n\n\n".join(sections)


# ──────────────────────────────────────────
# 스타일 3: 감성/현장 목소리 중심
# ──────────────────────────────────────────

def generate_style3(topic, voices_negative, voices_analysis, company_name="인류의지혜"):
    """
    스타일3 블로그 생성
    - topic: 교육 주제
    - voices_negative: list of str - 현장에서 수집한 부정적 목소리
    - voices_analysis: str - 목소리 분석 및 교육 효과 설명
    """
    sections = []

    # 1) 제목
    title = generate_title_style3(topic)
    sections.append(f"제목:\n{title}")

    # 2) 브랜딩
    sections.append(f"본문:\n{random.choice(BRANDING_INTROS)}")

    # 3) 현장 사진 1
    sections.append(f"[강의 현장 사진]\n현장사진 설명: {title}1")

    # 4) 신뢰 UP
    sections.append(TRUST_UP_BLOCK)

    # 5) 감성 도입
    emotional_intro = (
        f"{topic},\n\n"
        "​\n\n"
        "경제적 활동을 하기 위해\n\n"
        "들어간 직장.\n\n"
        "​\n\n"
        '"혹시 지금...\n\n'
        '힘들지 않으세요?"\n\n'
        "​\n\n"
        '"그 사람은 대체\n\n'
        '왜 그러는 걸까요?"\n\n'
        "​\n\n"
        "더 이상 외롭게\n\n"
        "혼자서 견뎌내지 마세요."
    )
    sections.append(emotional_intro)

    # 6) 현장 사진 2
    sections.append(f"[강의 현장 사진]\n현장사진 설명: {title}2")

    # 7) 현장 목소리 전환
    sections.append(
        "생각보다도\n\n"
        "문제를 겪는 사람도\n\n"
        "너무나 많습니다.\n\n"
        "​\n\n"
        "그래서\n\n"
        f"{company_name}에서 직접\n\n"
        "현장의 목소리를 담아왔습니다."
    )

    # 8) 현장 사진 3
    sections.append(f"[강의 현장 사진]\n현장사진 설명: {title}3")

    # 9) 피드백 (긍정)
    sections.append(
        "먼저!\n\n"
        "교육 후 교육생과\n\n"
        "교육 담당자님의 피드백입니다."
    )
    fb = random.sample(FEEDBACK_TEMPLATES, min(2, len(FEEDBACK_TEMPLATES)))
    for i, f in enumerate(fb, 1):
        sections.append(f"[강의 후기 사진]\n사진 설명: {title}_피드백{i}\n\n{f}")

    # 10) 현장 목소리 (부정적 인식)
    sections.append(
        "자 그럼,\n\n"
        "지금부터 현장에서\n\n"
        "사람들이\n\n"
        "어떤 생각을 하고\n\n"
        "어떤 마음을 품고 있는지\n\n"
        "한 번 살펴볼까요?"
    )

    # 목소리들을 2개씩 묶어서 사진 블록으로
    for i in range(0, len(voices_negative), 3):
        chunk = voices_negative[i:i+3]
        voice_text = "\n\n".join(chunk)
        sections.append(
            f"[강의 후기 사진]\n"
            f"사진 설명: {title}_현장목소리{i//3 + 1}\n\n"
            f"{voice_text}"
        )

    # 11) 분석 및 교육 효과
    sections.append(
        "이렇게 사람들의\n\n"
        "속마음을 읽어보니 어떠신가요?\n\n"
        "​\n\n"
        "대체적으로 부정적인 시선과\n\n"
        "마음속에 쌓여있는 감정들이\n\n"
        "많이 느껴집니다."
    )
    sections.append(voices_analysis)

    # 12) CTA
    sections.append(
        '"더 이상\n'
        '망설일 필요...\n'
        '있을까요?"\n\n'
        "​\n\n"
        "다음 시간에도\n\n"
        "유용한 내용으로 찾아뵙겠습니다 ^_^"
    )

    # 13) 프로모션
    sections.append(ENDING_PROMO)
    sections.append("[동영상]")
    sections.append(ENDING_INSTRUCTOR)
    sections.append(CLOSING)

    return "\n\n\n".join(sections)


# ──────────────────────────────────────────
# 주제별 자동 콘텐츠 생성기
# ──────────────────────────────────────────

# 주제별 사전 정의 콘텐츠 풀
TOPIC_CONTENT_POOL = {
    "갑질예방교육": {
        "subtopics": ["권력의 불균형", "조직문화의 문제", "소통 부재", "인식 부족"],
        "type_names": [
            {"name": "개인 간 갑질", "desc": "서로 다른 직급·나이·경력 간에 발생하는 부당한 대우", "example": "선배가 후배에게 업무 외 개인 심부름 강요"},
            {"name": "직급 간 갑질", "desc": "상급자가 하급자에게 지위를 이용한 부당 행위", "example": "팀장이 팀원에게 주말 근무 강요, 인격 모독"},
            {"name": "업무 관련 갑질", "desc": "업무 배분·평가 등에서 발생하는 불공정 행위", "example": "특정 직원에게만 과도한 업무 부여"},
            {"name": "언어적 갑질", "desc": "모욕적 언어, 비하, 조롱 등 언어를 통한 괴롭힘", "example": "회의 중 특정인 의견을 지속적으로 무시·비하"},
            {"name": "사회적 갑질", "desc": "따돌림, 정보 차단 등 관계를 이용한 괴롭힘", "example": "팀 회식이나 회의에서 특정인을 의도적으로 배제"},
        ],
        "voices": [
            "소양 부족 ㅠㅠ", "상대방의 입장을\n이해하려는 태도 부족",
            "소통 부족", "자기 생각이\n옳다고만 믿고 있어서",
            "인격장애", "인성 소양 부족",
            "나와 다름의 불인정", "그도 전에 당한 것을\n따라하려는 심리",
            "성격이 꼬임", "교만.\n참 권위를 모름",
        ],
    },
    "직장내괴롭힘예방교육": {
        "subtopics": ["갈등의 원인", "소통의 부재", "조직문화", "인식 개선"],
        "type_names": [
            {"name": "개인 간 갈등", "desc": "서로 다른 가치관과 성향, 의사소통 스타일로 인해 개인 간에 발생하는 갈등", "example": "업무 방식의 차이, 개인적 성격의 충돌 등"},
            {"name": "직급 간 갈등", "desc": "서로 다른 직급 간 업무 목표와 방식의 차이로 인한 갈등", "example": "상사와 부하 직원 간의 권한 남용, 업무 부담 등"},
            {"name": "부서 간 갈등", "desc": "다른 부서 간의 업무 목표와 방식의 차이로 인한 갈등", "example": "마케팅 부서와 영업 부서의 목표 충돌, 자원 분배 불균형 등"},
            {"name": "조직 내 문화와 개인의 가치 갈등", "desc": "회사의 조직 문화와 개인의 가치관이 일치하지 않아 발생하는 갈등", "example": "회사의 경쟁 중심 문화와 협력을 중시하는 개인의 가치 충돌 등"},
            {"name": "업무 중심 갈등", "desc": "업무 실행 방식, 업무 분배, 업무 평가 기준 등에서 발생하는 갈등", "example": "업무 분배의 불공정, 성과 평가의 불평등 등"},
        ],
        "voices": [
            "왜 나한테만 이러는 거지...", "말을 해도 안 통해요",
            "상사 눈치만 보게 됩니다", "퇴사하고 싶지만\n생계가 걱정돼요",
            "하루하루가 전쟁 같아요", "출근이 두려워요",
            "나만 참으면 되는 건가...", "도움을 요청할 곳이 없어요",
        ],
    },
    "성희롱예방교육": {
        "subtopics": ["인식의 차이", "경계선의 모호함", "조직 내 권력관계", "2차 피해"],
        "type_names": [
            {"name": "언어적 성희롱", "desc": "성적인 농담, 외모 평가, 사적인 질문 등 언어를 통한 성희롱", "example": "회식 자리에서 반복적으로 외모나 체형에 대해 언급"},
            {"name": "시각적 성희롱", "desc": "음란한 사진·영상 게시, 성적 제스처 등 시각적 행위", "example": "업무 단체 채팅방에 부적절한 이미지 공유"},
            {"name": "물리적 성희롱", "desc": "불필요한 신체 접촉, 강제적 스킨십 등 물리적 행위", "example": "어깨를 주무르거나 팔을 잡는 등 원치 않는 접촉"},
            {"name": "온라인 성희롱", "desc": "SNS·메신저를 통한 성적 메시지, 스토킹 등", "example": "퇴근 후 반복적으로 사적인 연락, 만남 강요"},
            {"name": "지위 이용 성희롱", "desc": "직장 내 지위를 이용하여 성적 요구를 하는 행위", "example": "승진·평가를 미끼로 사적 만남 요구"},
        ],
        "voices": [
            "농담이라고 하는데\n저는 불쾌해요", "참아야 하나 싶어서\n더 힘들어요",
            "신고하면 불이익 받을까봐\n두려워요", "주변에서 '예민하다'고 해요",
            "나만 이상한 건가\n싶었어요", "2차 피해가\n더 무서워요",
        ],
    },
    "리더십교육": {
        "subtopics": ["소통형 리더십", "코칭 리더십", "서번트 리더십", "변혁적 리더십"],
        "type_names": [
            {"name": "지시형 리더십", "desc": "명확한 지시와 통제를 중심으로 하는 리더십 스타일", "example": "신입사원이 많은 팀에서 업무 절차를 구체적으로 안내"},
            {"name": "코칭형 리더십", "desc": "구성원의 성장과 역량 개발을 지원하는 리더십", "example": "1:1 면담을 통해 팀원의 강점을 발견하고 성장 방향 제시"},
            {"name": "지원형 리더십", "desc": "구성원의 의견을 존중하고 자율성을 부여하는 리더십", "example": "팀원들이 스스로 목표를 설정하고 방법을 선택하도록 지원"},
            {"name": "위임형 리더십", "desc": "권한과 책임을 구성원에게 위임하는 리더십", "example": "경험이 풍부한 팀원에게 프로젝트 전체를 맡기고 결과만 확인"},
            {"name": "변혁적 리더십", "desc": "비전을 제시하고 구성원에게 영감을 주는 리더십", "example": "조직의 미래 비전을 공유하며 팀원들의 동기를 이끌어냄"},
        ],
        "voices": [
            "우리 팀장은 소통이 안 돼요", "지시만 하고\n의견은 안 들어요",
            "칭찬이 없어서\n동기부여가 안 돼요", "팀 분위기가\n너무 경직돼 있어요",
            "리더가 바뀌면\n팀이 달라질 텐데...", "소통하는 리더가\n그리워요",
        ],
    },
    "소통교육": {
        "subtopics": ["경청의 기술", "공감 대화법", "비폭력 대화", "세대 간 소통"],
        "type_names": [
            {"name": "상하 소통 갈등", "desc": "상급자와 하급자 간 소통 방식의 차이로 인한 갈등", "example": "보고 방식에 대한 기대 차이, 피드백 전달 방식 문제"},
            {"name": "세대 간 소통 갈등", "desc": "MZ세대와 기성세대 간 가치관·소통 방식 차이", "example": "메신저 소통 vs 대면 소통 선호 차이"},
            {"name": "부서 간 소통 갈등", "desc": "서로 다른 부서 간 정보 공유 부족과 오해", "example": "프로젝트 진행 시 타 부서와의 협업 과정에서 정보 누락"},
            {"name": "비언어적 소통 문제", "desc": "표정, 태도, 제스처 등에서 발생하는 오해", "example": "무표정한 반응이 무관심으로 오해받는 경우"},
            {"name": "온라인 소통 갈등", "desc": "메신저·이메일 등 텍스트 기반 소통에서의 오해", "example": "짧은 답장이 무례하게 느껴지는 경우"},
        ],
        "voices": [
            "말해봤자 소용없어요", "의견을 내면\n무시당하는 느낌이에요",
            "소통이 아니라\n통보예요", "세대 차이라고\n치부당해요",
            "진짜 소통이 뭔지\n모르겠어요", "듣는 척만 하고\n변하는 건 없어요",
        ],
    },
}


def get_available_topics():
    """사용 가능한 주제 목록 반환"""
    return list(TOPIC_CONTENT_POOL.keys())


def generate_custom_topic_content(topic):
    """사전 정의되지 않은 주제에 대한 기본 콘텐츠 생성"""
    return {
        "subtopics": [f"{topic}의 원인", f"{topic}의 유형", f"{topic}의 해결책", f"{topic}의 예방법"],
        "type_names": [
            {"name": f"{topic} 유형 1", "desc": f"{topic}에서 가장 빈번하게 발생하는 유형", "example": "실제 현장에서 자주 목격되는 사례"},
            {"name": f"{topic} 유형 2", "desc": f"인식 부족으로 인해 발생하는 {topic} 유형", "example": "본인은 인지하지 못하지만 주변에 영향을 미치는 사례"},
            {"name": f"{topic} 유형 3", "desc": f"조직문화와 관련된 {topic} 유형", "example": "조직의 구조적 문제에서 비롯되는 사례"},
            {"name": f"{topic} 유형 4", "desc": f"소통 부재로 발생하는 {topic} 유형", "example": "의사소통의 단절에서 시작되는 사례"},
            {"name": f"{topic} 유형 5", "desc": f"개인의 가치관 차이에서 비롯되는 {topic} 유형", "example": "서로 다른 가치관이 충돌하면서 발생하는 사례"},
        ],
        "voices": [
            "정말 힘들어요", "변화가 필요해요",
            "누군가 알아줬으면 좋겠어요", "교육이 도움이 됐어요",
            "이제라도 알게 되어 다행이에요", "앞으로 조심해야겠어요",
        ],
    }


def auto_generate_scenario(topic, subtopic):
    """주제와 소주제에 맞는 시나리오 자동 생성"""
    return {
        "situation": (
            f"{subtopic}은(는)\n"
            f"직장 내에서 가장 기본적이면서도\n"
            f"심각한 원인 중 하나입니다.\n\n"
            f"​\n\n"
            f"상하 관계가 명확한 조직에서는\n"
            f"특히 이러한 문제가 빈번히 발생하며,\n"
            f"그로 인해 직원들 사이에\n"
            f"심각한 정서적, 심리적 고통을\n"
            f"초래할 수 있습니다.\n\n"
            f"​\n\n"
            f"구체적인 사례를 통해 살펴보겠습니다."
        ),
        "scene_intro": "어느 날,\n\n다음과 같은 상황이 발생합니다.",
        "dialogues": [
            {"speaker": "A 부장", "line": "이 일 좀 처리해 줘.\n시간 없으니까 빨리."},
            {"speaker": "B 대리", "line": "부장님, 저 지금\n다른 업무가 있는데요..."},
            {"speaker": "A 부장", "line": "그건 네 사정이고,\n내가 시키는 건 무조건 해야지.\n이런 태도로는 여기서 오래 못 버틸 거야."},
        ],
        "analysis": (
            f"이 사례에서는\n"
            f"{subtopic}이(가) 명확하게 드러나며,\n"
            f"하급자는 상사의 지시에\n"
            f"따를 수밖에 없는 상황에 놓이게 됩니다.\n\n"
            f"​\n\n"
            f"이러한 행동은\n"
            f"큰 스트레스와 불만을 유발하며,\n"
            f"결국 조직 내 분위기와 생산성 저하로\n"
            f"이어질 수 있습니다."
        ),
        "conclusion": (
            f"{subtopic}(으)로 인한 문제는\n"
            f"조직 내부의 신뢰를 파괴하고,\n"
            f"구성원들의 업무 만족도와 팀워크를\n"
            f"저하시키는 주요 원인입니다.\n\n"
            f"​\n\n"
            f"이러한 문제를 해결하기 위해서는\n"
            f"명확한 정의와 규정을 마련하고,\n"
            f"구성원들이 상호 존중의 문화 속에서\n"
            f"소통할 수 있는 환경을 조성해야 합니다.\n\n"
            f"​\n\n"
            f"모든 구성원이 공정하고 건강한\n"
            f"직장 문화를 만드는 데 기여할 때,\n"
            f"근본적으로 해결할 수 있을 것입니다."
        ),
        "next_preview": f"다음 시간에는\n관련 조직문화에 대해서 알아보겠습니다.",
    }


def auto_generate_voices_analysis(topic):
    """주제에 맞는 현장 목소리 분석 텍스트 생성"""
    return (
        f"안타깝게도\n"
        f"본인은 의도가 없이\n"
        f"문제 행동을 하는 경우가 참 많습니다.\n\n"
        f"​\n\n"
        f"이런 경우\n"
        f"{topic}을\n"
        f"실시하는 것만으로도\n"
        f"상당수 문제 행위가 바로잡아졌으며\n\n"
        f"​\n\n"
        f"본인과 동료들의\n"
        f"회사 생활의 질이 더 좋아졌다는\n"
        f"답변을 받았습니다.\n\n"
        f"​\n\n"
        f"그로 인해\n"
        f"정기적인 {topic}\n"
        f"요청 또한 많아졌습니다.\n\n"
        f"​\n\n"
        f"그것뿐만이 아닙니다!\n\n"
        f"이렇게 모든 직원들이 모인 앞에서\n"
        f"교육을 공개적으로 진행하는\n"
        f"이유가 또 있습니다!\n\n"
        f"​\n\n"
        f"바로 잘못된 행동이란 사실을 알면서도\n"
        f"행해지던 행동들에 대해\n"
        f"인식을 심어주어,\n\n"
        f"​\n\n"
        f"그 이후로는\n"
        f"그 횟수나 빈도수가 줄어들고\n"
        f"최종적으로는 더 이상 문제 행위를\n"
        f"하지 않는다는 결과도 나왔습니다.\n\n"
        f"​\n\n"
        f"이렇게 '제대로 된'\n"
        f"{topic}은\n"
        f"그 가치를\n"
        f"실시간으로 입증하고 있습니다."
    )
