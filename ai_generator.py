# -*- coding: utf-8 -*-
"""
AI 블로그 자동 생성 모듈
- Google Gemini API (무료)
- Claude API (유료, 고품질)
"""

# ──────────────────────────────────────────
# 공통 스타일 가이드 프롬프트
# ──────────────────────────────────────────

STYLE1_DESCRIPTION = """
[스타일 1: 사례 시나리오형]
- 구조: 브랜딩 인트로 → 신뢰 UP 블록 → 주제 도입(강사 추천) → 교육 피드백 → 사례 시나리오(대화체) → 사례 분석 → 결론 → 다음 예고 → 프로모션 → 마무리
- 특징:
  * 제목에 '이것', 따옴표로 후킹 (예: "갑질은 '이것'의 불균형이 원인입니다")
  * 대화체 시나리오: 등장인물(김부장/박대리 등)이 실제 직장 상황을 대화로 연기
  * "왜?! 없겠어요!!" "여.기. 있습니다!!" 같은 강조 표현
  * 짧은 문단(1~3줄)으로 끊어서 가독성 극대화
  * 교육생 피드백 인용 (실제 후기 느낌)
  * 결론에서 문제 해결 방향 제시
"""

STYLE2_DESCRIPTION = """
[스타일 2: 유형 분류형]
- 구조: 인사 → 브랜딩 → 현장 사진 → 감성 도입(질문) → 교육 설명 → 유형 목차 → 각 유형 상세(정의+예시) → 교육 반응 → 피드백 → 프로모션 → 다음 예고
- 특징:
  * 제목에 숫자 (예: "5가지 유형 모르면 손해!")
  * "남에게 말 못 할 고충" "혹시 지금 겪고 계시나요?" 같은 공감형 도입
  * 번호 리스트(1. 2. 3...)로 유형 정리
  * 각 유형마다: 이름 → 설명 → ex) 예시 구조
  * 중간중간 강의 현장 사진 배치
  * "'이.런.' 피드백도 받아볼 수 있었는데요!" 같은 전환 표현
"""

STYLE3_DESCRIPTION = """
[스타일 3: 감성/현장 목소리형]
- 구조: 브랜딩 → 신뢰 UP → 감성 도입(질문) → 현장 목소리 수집 → 피드백 → 실제 응답들(부정적 인식) → 분석 → 교육 효과 설명 → 감성 CTA → 프로모션
- 특징:
  * 제목에 '절.대.로', 점으로 강조 (예: "갑질하는 사람들은 '절.대.로' 모르는 당하는 사람들의 속마음")
  * "혹시 지금... 힘들지 않으세요?" 같은 감성 질문
  * 현장에서 수집한 생생한 목소리들 나열 (짧은 키워드형)
  * 교육의 효과를 수치/결과로 설득
  * "더 이상 망설일 필요... 있을까요?" 감성적 CTA
"""

COMMON_ELEMENTS = """
[공통 요소 - 반드시 포함]
1. 브랜딩 인트로:
   "앵콜을 부르는 강사! / 소개가 소개를 부르는 교육원 / 앵콜교육 1위 섭외 교육원 / 고용노동부지정기관 / 인류의지혜입니다."

2. [강의 현장 사진] 플레이스홀더: 글 중간중간에 배치 (최소 3회)
   형식: [강의 현장 사진]
   현장사진 설명: (설명)

3. [강의 후기 사진] 플레이스홀더: 피드백 섹션에 배치 (최소 2회)
   형식: [강의 후기 사진]
   사진 설명: (설명)

4. 교육생 피드백: 실제 교육 후기처럼 자연스러운 인용

5. 프로모션 마무리:
   "1. 지루할 틈이 없는 교육 / 2. 수강생이 함께 참여하는 교육 / 3. 먼저 앵콜 강의를 요청할 수밖에 없는 교육원"

6. 강사 소개: "10년 이상의 베테랑 전문가 집단 강사진 / 이현실 원장님이 직. 접.! 발로 뛰며 소통하고 있습니다."

7. 마무리: "읽어주셔서 감사합니다 ^^"

[글쓰기 톤 규칙]
- 짧은 문단 (1~3줄)씩 끊어쓰기
- 빈 줄로 문단 사이 여백 충분히
- ^^, ^_^, ~, !, ​ 등 친근한 표현 사용
- "여.기.", "직. 접.!", "절.대.로" 같은 점 강조 표현
- 독자에게 직접 말하는 대화체 ("~하시나요?", "~해보세요!")
- 네이버 블로그 특유의 읽기 쉬운 스타일
"""


def _build_system_prompt(style_num, company_name):
    """스타일별 시스템 프롬프트 생성"""
    style_descriptions = {
        1: STYLE1_DESCRIPTION,
        2: STYLE2_DESCRIPTION,
        3: STYLE3_DESCRIPTION,
    }
    selected_style = style_descriptions.get(style_num, STYLE1_DESCRIPTION)

    return f"""당신은 한국 네이버 블로그 전문 작가입니다.
교육 회사 '{company_name}'의 블로그에 올릴 교육 홍보 글을 작성합니다.

아래 스타일 가이드를 반드시 따라주세요:

{selected_style}

{COMMON_ELEMENTS}

중요 규칙:
- 반드시 위 스타일의 구조와 톤을 정확히 따를 것
- [강의 현장 사진]과 [강의 후기 사진] 플레이스홀더를 반드시 포함할 것
- 실제 네이버 블로그에 바로 올릴 수 있는 완성된 글을 작성할 것
- 짧은 문단으로 끊어쓰고, 빈 줄로 충분한 여백을 줄 것
- 한국어 존댓말 사용, 친근하면서도 전문적인 톤 유지
"""


def _build_user_prompt(topic, style_num, company_name, company_target, subtopic, extra_instructions):
    """유저 프롬프트 생성"""
    target_info = f"\n교육 대상 기관: {company_target}" if company_target else ""
    subtopic_info = f"\n핵심 키워드/소주제: {subtopic}" if subtopic else ""
    extra_info = f"\n추가 요청사항: {extra_instructions}" if extra_instructions else ""

    return f"""다음 조건으로 블로그 글을 작성해주세요:

교육 주제: {topic}
교육원명: {company_name}{target_info}{subtopic_info}{extra_info}

스타일 {style_num}번으로 작성해주세요.
제목부터 마무리 인사까지 완성된 글을 작성해주세요."""


# ──────────────────────────────────────────
# Google Gemini (무료)
# ──────────────────────────────────────────

def generate_blog_with_gemini(
    api_key: str,
    topic: str,
    style_num: int,
    company_name: str = "인류의지혜",
    company_target: str = "",
    subtopic: str = "",
    extra_instructions: str = "",
) -> str:
    """Google Gemini API로 블로그 글 생성 (무료)"""
    import google.generativeai as genai

    genai.configure(api_key=api_key)

    system_prompt = _build_system_prompt(style_num, company_name)
    user_prompt = _build_user_prompt(topic, style_num, company_name, company_target, subtopic, extra_instructions)

    model = genai.GenerativeModel(
        model_name="gemini-2.0-flash",
        system_instruction=system_prompt,
    )

    response = model.generate_content(user_prompt)
    return response.text


# ──────────────────────────────────────────
# Anthropic Claude (유료, 고품질)
# ──────────────────────────────────────────

def generate_blog_with_claude(
    api_key: str,
    topic: str,
    style_num: int,
    company_name: str = "인류의지혜",
    company_target: str = "",
    subtopic: str = "",
    extra_instructions: str = "",
) -> str:
    """Claude API로 블로그 글 생성 (유료)"""
    import anthropic

    client = anthropic.Anthropic(api_key=api_key)

    system_prompt = _build_system_prompt(style_num, company_name)
    user_prompt = _build_user_prompt(topic, style_num, company_name, company_target, subtopic, extra_instructions)

    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=4096,
        system=system_prompt,
        messages=[{"role": "user", "content": user_prompt}]
    )

    return message.content[0].text
