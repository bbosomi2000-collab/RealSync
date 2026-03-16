def generate_educational_hashtags(topic, target):
    """한국 교육 블로그용 해시태그 생성 (8-12개)"""
    import random
    
    # 기본 교육 해시태그
    base_tags = [
        "#교육", "#강의", "#세미나", "#워크샵", "#교육후기",
        "#직무교육", "#역량강화", "#전문교육", "#실무교육"
    ]
    
    # 주제 관련 해시태그
    topic_tags = []
    if "괴롭힘" in topic or "갑질" in topic:
        topic_tags = ["#직장내괴롭힘", "#갑질예방", "#조직문화", "#인권교육"]
    elif "안전" in topic:
        topic_tags = ["#산업안전", "#안전교육", "#안전관리", "#사고예방"]
    elif "소통" in topic or "커뮤니케이션" in topic:
        topic_tags = ["#소통", "#커뮤니케이션", "#조직소통", "#팀워크"]
    elif "리더십" in topic:
        topic_tags = ["#리더십", "#관리자교육", "#팀관리", "#조직관리"]
    else:
        # 일반적인 주제별 해시태그
        topic_tags = [f"#{topic}", f"#{topic}교육", f"#{topic}강의"]
    
    # 대상 관련 해시태그
    target_tags = []
    if "관리자" in target or "팀장" in target:
        target_tags = ["#관리자", "#팀장", "#중간관리자"]
    elif "신입" in target:
        target_tags = ["#신입사원", "#신규직원", "#오리엔테이션"]
    elif "직원" in target or "임직원" in target:
        target_tags = ["#직원교육", "#임직원", "#조직원"]
    else:
        target_tags = [f"#{target}"]
    
    # 일반 조직/교육 해시태그
    general_tags = [
        "#조직문화", "#인사교육", "#기업교육", "#직장생활",
        "#교육프로그램", "#강사", "#교육컨설팅", "#조직개발",
        "#인재개발", "#교육전문가", "#현장교육", "#맞춤교육"
    ]
    
    # 해시태그 조합 (8-12개)
    all_tags = base_tags + topic_tags + target_tags + general_tags
    
    # 중복 제거
    unique_tags = list(dict.fromkeys(all_tags))
    
    # 8-12개 선택
    num_tags = random.randint(8, 12)
    selected_tags = random.sample(unique_tags, min(num_tags, len(unique_tags)))
    
    return " ".join(selected_tags)