def generate_thumbnail_hooks(topic, audience):
    """썸네일 훅 문구 생성기 (15-25자, 호기심 자극, 실용적 톤)"""
    import random
    
    # 기본 훅 템플릿
    base_templates = [
        f"{topic} 꼭 알아야 할 것",
        f"{topic} 실수 피하는 법", 
        f"{topic} 핵심 정리",
        f"{audience} {topic} 가이드",
        f"{topic} 이것만 기억하자",
        f"{topic} 놓치기 쉬운 부분",
        f"{audience}를 위한 {topic}",
        f"{topic} 기본부터 차근차근",
        f"{topic} 체크포인트 5가지",
        f"{topic} 현실적인 접근법"
    ]
    
    # 호기심 자극형 템플릿
    curiosity_templates = [
        f"{topic} 이래서 중요했구나",
        f"{audience} {topic} 어디서 배우지?",
        f"{topic} 생각보다 간단해요",
        f"{topic} 알고 나니 달라진 점",
        f"{audience} {topic} 왜 필요한가",
        f"{topic} 진짜 중요한 건 이것",
        f"{topic} 모르면 손해보는 것",
        f"{audience} {topic} 시작하기",
        f"{topic} 의외의 핵심은?",
        f"{topic} 제대로 하는 방법"
    ]
    
    # 실용적 접근 템플릿
    practical_templates = [
        f"{topic} 바로 적용 가능한",
        f"{audience} {topic} 실전편",
        f"{topic} 현장에서 써보니",
        f"{topic} 단계별 접근법",
        f"{audience} {topic} 꿀팁 모음",
        f"{topic} 효과적인 방법은",
        f"{topic} 실무 관점에서",
        f"{audience} {topic} 최신 트렌드",
        f"{topic} 성공 사례 공유",
        f"{topic} 실제 적용 후기"
    ]
    
    # 문제 해결형 템플릿
    solution_templates = [
        f"{audience} {topic} 고민 해결",
        f"{topic} 자주 묻는 질문",
        f"{topic} 헷갈리는 부분들",
        f"{audience} {topic} 어려운 이유",
        f"{topic} 흔한 실수들",
        f"{topic} 궁금했던 포인트",
        f"{audience} {topic} 주의사항",
        f"{topic} 간과하기 쉬운 것",
        f"{topic} 막힐 때 해결책",
        f"{audience} {topic} 문제점 분석"
    ]
    
    # 모든 템플릿 합치기
    all_templates = base_templates + curiosity_templates + practical_templates + solution_templates
    
    # 길이 체크 함수 (15-25자)
    def is_valid_length(text):
        return 15 <= len(text) <= 25
    
    # 유효한 길이의 템플릿만 필터링
    valid_templates = [t for t in all_templates if is_valid_length(t)]
    
    # 5개 선택 (중복 제거)
    if len(valid_templates) >= 5:
        selected = random.sample(valid_templates, 5)
    else:
        # 템플릿이 부족하면 반복 허용
        selected = random.choices(valid_templates, k=5)
    
    return selected

def format_thumbnail_output(hooks):
    """썸네일 문구를 지정된 형식으로 포맷팅"""
    output = "썸네일 문구 추천\n\n"
    for i, hook in enumerate(hooks, 1):
        output += f"{i}. {hook}\n"
    return output