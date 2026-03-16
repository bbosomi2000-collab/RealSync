# -*- coding: utf-8 -*-
import streamlit as st
from PIL import Image
import io
import os
import re
import glob

from blog_styles import (
    generate_style1, generate_style2, generate_style3,
    auto_generate_scenario, auto_generate_voices_analysis,
    get_available_topics, generate_custom_topic_content,
    TOPIC_CONTENT_POOL,
)
from hashtag_generator import generate_educational_hashtags
from thumbnail_generator import generate_thumbnail_hooks, format_thumbnail_output
from ai_generator import generate_blog_with_gemini, generate_blog_with_claude

# 페이지 설정
st.set_page_config(
    page_title="RealSync",
    page_icon="🔄",
    layout="wide"
)

# ──────────────────────────────────────────
# CSS 스타일
# ──────────────────────────────────────────
st.markdown("""
<style>
    /* ── 사이드바 Deep Blue 테마 ── */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0a1628 0%, #1a2744 40%, #1e3a5f 100%);
        color: #e0e8f0;
    }
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3 {
        color: #ffffff !important;
    }
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] .stMarkdown {
        color: #c8d6e5 !important;
    }
    section[data-testid="stSidebar"] hr {
        border-color: rgba(255,255,255,0.15);
    }
    section[data-testid="stSidebar"] .stRadio label span {
        color: #e0e8f0 !important;
    }

    /* ── 본문 스타일 ── */
    .stTextArea textarea { font-size: 14px; line-height: 1.8; }
    .blog-preview {
        background: #fafafa;
        padding: 24px 20px;
        border-radius: 12px;
        border: 1px solid #e0e0e0;
        line-height: 2.0;
        white-space: pre-wrap;
        font-size: 15px;
        color: #333;
    }
    .gemini-badge {
        background: linear-gradient(135deg, #4285F4 0%, #34A853 50%, #FBBC05 75%, #EA4335 100%);
        color: white;
        padding: 4px 12px;
        border-radius: 12px;
        font-size: 12px;
        font-weight: bold;
        display: inline-block;
        margin-bottom: 8px;
    }
    .claude-badge {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 4px 12px;
        border-radius: 12px;
        font-size: 12px;
        font-weight: bold;
        display: inline-block;
        margin-bottom: 8px;
    }
    .template-badge {
        background: #48bb78;
        color: white;
        padding: 4px 12px;
        border-radius: 12px;
        font-size: 12px;
        font-weight: bold;
        display: inline-block;
        margin-bottom: 8px;
    }
</style>
""", unsafe_allow_html=True)


# ──────────────────────────────────────────
# 이미지 배치 헬퍼
# ──────────────────────────────────────────

IMAGE_PATTERN = re.compile(
    r'\[(강의 현장 사진|강의 후기 사진|동영상)\]\n?(?:현장사진 설명: (.+)|사진 설명: (.+)|동영상 설명: (.+))?',
    re.MULTILINE
)


def assign_images_to_slots(uploaded_files):
    if not uploaded_files:
        return [], []
    scene_imgs = []
    feedback_imgs = []
    for f in uploaded_files:
        name_lower = f.name.lower()
        if "후기" in name_lower or "피드백" in name_lower or "feedback" in name_lower:
            feedback_imgs.append(f)
        else:
            scene_imgs.append(f)
    if not feedback_imgs and len(scene_imgs) > 2:
        split = max(2, len(scene_imgs) * 2 // 3)
        feedback_imgs = scene_imgs[split:]
        scene_imgs = scene_imgs[:split]
    return scene_imgs, feedback_imgs


def render_blog_with_images(blog_text, scene_imgs, feedback_imgs, key_prefix=""):
    scene_idx = 0
    feedback_idx = 0
    parts = IMAGE_PATTERN.split(blog_text)
    i = 0
    while i < len(parts):
        if i % 5 == 0:
            text_chunk = parts[i].strip()
            if text_chunk:
                st.markdown(f'<div class="blog-preview">{text_chunk}</div>', unsafe_allow_html=True)
        else:
            img_type = parts[i] if i < len(parts) else None
            caption_scene = parts[i+1] if i+1 < len(parts) else None
            caption_feedback = parts[i+2] if i+2 < len(parts) else None
            caption_video = parts[i+3] if i+3 < len(parts) else None
            caption = caption_scene or caption_feedback or caption_video or ""
            if img_type == "강의 현장 사진":
                if scene_imgs and scene_idx < len(scene_imgs):
                    st.image(Image.open(scene_imgs[scene_idx]), caption=caption, use_container_width=True)
                    scene_idx += 1
                else:
                    st.info(f"📷 [강의 현장 사진] {caption}")
            elif img_type == "강의 후기 사진":
                if feedback_imgs and feedback_idx < len(feedback_imgs):
                    st.image(Image.open(feedback_imgs[feedback_idx]), caption=caption, use_container_width=True)
                    feedback_idx += 1
                else:
                    st.info(f"📷 [강의 후기 사진] {caption}")
            elif img_type == "동영상":
                st.info("🎬 [동영상 위치] - 유튜브 영상을 삽입하세요")
            i += 3
        i += 1


def render_blog_preview(blog_text, uploaded_files, key_prefix=""):
    if uploaded_files:
        scene_imgs, feedback_imgs = assign_images_to_slots(uploaded_files)
        st.markdown("#### 📸 이미지 배치 정보")
        col_info1, col_info2 = st.columns(2)
        with col_info1:
            st.caption(f"강의 현장 사진: {len(scene_imgs)}장")
        with col_info2:
            st.caption(f"강의 후기 사진: {len(feedback_imgs)}장")
        st.markdown("---")
        render_blog_with_images(blog_text, scene_imgs, feedback_imgs, key_prefix)
    else:
        st.markdown(f'<div class="blog-preview">{blog_text}</div>', unsafe_allow_html=True)
    st.markdown("---")
    with st.expander("📄 텍스트 원본 보기 / 복사", expanded=False):
        st.text_area("원본 텍스트", value=blog_text, height=400, key=f"{key_prefix}_raw_text", label_visibility="collapsed")


# ──────────────────────────────────────────
# 메인 앱
# ──────────────────────────────────────────
def main():
    st.title("🔄 RealSync")
    st.caption("AI 기반 글로벌 SNS 통합 콘텐츠 허브")

    # ── 사이드바 ──
    with st.sidebar:
        st.header("⚙️ 생성 모드")
        gen_mode = st.radio(
            "생성 방식 선택",
            options=[
                "🤖 AI 생성 - Gemini (무료)",
                "🧠 AI 생성 - Claude (유료/고품질)",
                "📋 템플릿 생성 (오프라인)",
            ],
            index=0,
            help="Gemini: 무료 AI 생성\nClaude: 유료이지만 더 높은 품질\n템플릿: API 키 없이 즉시 생성"
        )
        use_gemini = "Gemini" in gen_mode
        use_claude = "Claude" in gen_mode
        use_ai = use_gemini or use_claude

        api_key = ""

        if use_gemini:
            st.markdown("---")
            st.subheader("🔑 Gemini API 설정 (무료)")
            api_key = st.text_input(
                "Google Gemini API Key",
                type="password",
                placeholder="AIzaSy...",
                help="Google AI Studio에서 무료 발급"
            )
            if not api_key:
                st.info("👉 **무료 API 키 발급:**\nhttps://aistudio.google.com/apikey\n\n1. 위 링크 접속\n2. Google 로그인\n3. 'API 키 만들기' 클릭\n4. 생성된 키 복사 후 여기 붙여넣기\n\n💡 신용카드 불필요, 완전 무료!")

        elif use_claude:
            st.markdown("---")
            st.subheader("🔑 Claude API 설정 (유료)")
            api_key = st.text_input(
                "Anthropic API Key",
                type="password",
                placeholder="sk-ant-...",
                help="Anthropic Console에서 발급 (유료)"
            )
            if not api_key:
                st.warning("API 키를 입력해야 AI 생성이 가능합니다.\nhttps://console.anthropic.com\n\n💰 $5로 약 100편 생성 가능")

        st.markdown("---")
        st.header("📖 스타일 가이드")
        st.subheader("스타일 1: 사례 시나리오형")
        st.write("대화체 시나리오 → 분석 → 결론 구조")
        st.subheader("스타일 2: 유형 분류형")
        st.write("번호 리스트로 유형별 정의와 예시 정리")
        st.subheader("스타일 3: 감성/현장 목소리형")
        st.write("현장 목소리로 공감 유도 + 감성 CTA")

        st.markdown("---")
        st.subheader("📷 사진 업로드 팁")
        st.write("• 파일명에 '후기'/'피드백' → 후기 사진")
        st.write("• 나머지 → 강의 현장 사진")

    # ── 입력 섹션 ──
    st.header("📋 입력 정보")

    col_main, col_side = st.columns([2, 1])

    with col_main:
        available_topics = get_available_topics()
        topic_option = st.selectbox(
            "교육 주제 선택",
            options=["직접 입력"] + available_topics,
            help="사전 정의된 주제를 선택하거나 직접 입력하세요"
        )
        if topic_option == "직접 입력":
            topic = st.text_input("교육 주제 직접 입력", value="", placeholder="예: 갑질예방교육, 성희롱예방교육, 리더십교육 등")
        else:
            topic = topic_option

    with col_side:
        style_choice = st.radio(
            "글쓰기 스타일",
            options=[
                "스타일 1: 사례 시나리오형",
                "스타일 2: 유형 분류형",
                "스타일 3: 감성/현장 목소리형",
                "전체 스타일 한번에 생성",
            ],
            index=0,
        )

    # ── 사진 업로드 ──
    st.header("📷 사진 업로드 (선택사항)")
    uploaded_files = st.file_uploader(
        "강의 현장 사진, 후기 사진 등을 업로드하세요",
        type=["jpg", "jpeg", "png", "webp"],
        accept_multiple_files=True,
        help="파일명에 '후기'/'피드백' 포함 → 후기 사진, 나머지 → 현장 사진"
    )

    if uploaded_files:
        scene_imgs, feedback_imgs = assign_images_to_slots(uploaded_files)
        st.success(f"총 {len(uploaded_files)}장 업로드 완료! (현장 {len(scene_imgs)}장 / 후기 {len(feedback_imgs)}장)")
        with st.expander("🖼️ 업로드된 사진 미리보기", expanded=False):
            if scene_imgs:
                st.caption("📸 강의 현장 사진")
                cols = st.columns(min(len(scene_imgs), 5))
                for idx, f in enumerate(scene_imgs):
                    with cols[idx % 5]:
                        st.image(Image.open(f), caption=f.name, width=150)
            if feedback_imgs:
                st.caption("📝 강의 후기 사진")
                cols = st.columns(min(len(feedback_imgs), 5))
                for idx, f in enumerate(feedback_imgs):
                    with cols[idx % 5]:
                        st.image(Image.open(f), caption=f.name, width=150)

    # ── 세부 옵션 ──
    with st.expander("🔧 세부 옵션 (선택사항)", expanded=False):
        col_opt1, col_opt2 = st.columns(2)
        with col_opt1:
            company_target = st.text_input("교육 대상 기관/회사명", value="", placeholder="예: ○○하이텍")
            subtopic_input = st.text_input("소주제 / 핵심 키워드", value="", placeholder="비워두면 자동 선택됩니다")
        with col_opt2:
            num_types = st.slider("유형 개수 (스타일2용)", min_value=3, max_value=7, value=5)
            company_name = st.text_input("교육원명", value="인류의지혜")
        if use_ai:
            extra_instructions = st.text_area(
                "AI에게 추가 지시사항 (선택)",
                value="", height=80,
                placeholder="예: 유머를 넣어줘, 더 공식적인 톤으로 써줘, 사례를 2개 넣어줘 등"
            )
        else:
            extra_instructions = ""

    # ── 생성 버튼 ──
    st.divider()

    if use_gemini:
        mode_label = "🤖 Gemini AI로 블로그 글 생성하기 (무료)"
    elif use_claude:
        mode_label = "🧠 Claude AI로 블로그 글 생성하기 (유료)"
    else:
        mode_label = "🚀 블로그 글 생성하기"

    if st.button(mode_label, type="primary", use_container_width=True):
        if not topic:
            st.error("교육 주제를 입력해주세요!")
            return

        if use_ai and not api_key:
            if use_gemini:
                st.error("사이드바에서 Gemini API Key를 입력해주세요! (무료 발급: https://aistudio.google.com/apikey)")
            else:
                st.error("사이드바에서 Claude API Key를 입력해주세요!")
            return

        img_msg = f" (사진 {len(uploaded_files)}장 포함)" if uploaded_files else ""
        if use_gemini:
            mode_msg = "Gemini AI (무료)"
        elif use_claude:
            mode_msg = "Claude AI (유료)"
        else:
            mode_msg = "템플릿"
        st.success(f"'{topic}' 주제로 [{mode_msg}] 블로그 글을 생성합니다!{img_msg}")

        # 콘텐츠 풀 (템플릿 모드용)
        if topic in TOPIC_CONTENT_POOL:
            content_pool = TOPIC_CONTENT_POOL[topic]
        else:
            content_pool = generate_custom_topic_content(topic)

        # 탭 구성
        if "전체" in style_choice:
            tab_names = ["📝 스타일1: 사례 시나리오형", "📋 스타일2: 유형 분류형", "💬 스타일3: 감성/현장 목소리형", "🏷️ 해시태그", "🖼️ 썸네일 문구"]
            tabs = st.tabs(tab_names)
            generate_all = True
        else:
            tab_names = [f"📝 {style_choice}", "🏷️ 해시태그", "🖼️ 썸네일 문구"]
            tabs = st.tabs(tab_names)
            generate_all = False

        # ── AI 생성 함수 ──
        def render_ai_style(tab, style_num, key_prefix):
            with tab:
                style_names = {1: "사례 시나리오형", 2: "유형 분류형", 3: "감성/현장 목소리형"}

                if use_claude:
                    st.markdown('<span class="claude-badge">🧠 Claude AI (유료)</span>', unsafe_allow_html=True)
                    spinner_msg = f"Claude가 스타일 {style_num} 글을 작성 중..."
                    ai_fn = generate_blog_with_claude
                else:
                    st.markdown('<span class="gemini-badge">🤖 Gemini AI (무료)</span>', unsafe_allow_html=True)
                    spinner_msg = f"Gemini가 스타일 {style_num} 글을 작성 중..."
                    ai_fn = generate_blog_with_gemini

                st.subheader(f"스타일 {style_num}: {style_names[style_num]}")

                with st.spinner(spinner_msg):
                    try:
                        result = ai_fn(
                            api_key=api_key,
                            topic=topic,
                            style_num=style_num,
                            company_name=company_name,
                            company_target=company_target,
                            subtopic=subtopic_input,
                            extra_instructions=extra_instructions,
                        )
                        render_blog_preview(result, uploaded_files, key_prefix=key_prefix)
                        st.download_button(
                            "💾 텍스트 파일로 다운로드",
                            data=result.encode("utf-8"),
                            file_name=f"{topic}_AI_스타일{style_num}.txt",
                            mime="text/plain",
                            key=f"dl_ai_{key_prefix}"
                        )
                    except Exception as e:
                        error_msg = str(e)
                        st.error(f"AI 생성 중 오류: {error_msg}")
                        if "API_KEY" in error_msg.upper() or "auth" in error_msg.lower() or "invalid" in error_msg.lower():
                            st.info("🔑 API 키를 다시 확인해주세요.")
                        else:
                            st.info("잠시 후 다시 시도하거나, 템플릿 모드를 사용해보세요.")

        # ── 템플릿 생성 함수 ──
        def render_template_style1(tab):
            with tab:
                st.markdown('<span class="template-badge">📋 템플릿</span>', unsafe_allow_html=True)
                st.subheader("스타일 1: 사례 시나리오형")
                import random
                subtopic = subtopic_input if subtopic_input else random.choice(content_pool["subtopics"])
                scenario = auto_generate_scenario(topic, subtopic)
                result = generate_style1(topic, subtopic, scenario, company_name)
                render_blog_preview(result, uploaded_files, key_prefix="t1")
                st.download_button("💾 텍스트 파일로 다운로드", data=result.encode("utf-8"), file_name=f"{topic}_스타일1.txt", mime="text/plain", key="dl_t1")

        def render_template_style2(tab):
            with tab:
                st.markdown('<span class="template-badge">📋 템플릿</span>', unsafe_allow_html=True)
                st.subheader("스타일 2: 유형 분류형")
                types_list = content_pool["type_names"][:num_types]
                result = generate_style2(topic, types_list, company_target, company_name)
                render_blog_preview(result, uploaded_files, key_prefix="t2")
                st.download_button("💾 텍스트 파일로 다운로드", data=result.encode("utf-8"), file_name=f"{topic}_스타일2.txt", mime="text/plain", key="dl_t2")

        def render_template_style3(tab):
            with tab:
                st.markdown('<span class="template-badge">📋 템플릿</span>', unsafe_allow_html=True)
                st.subheader("스타일 3: 감성/현장 목소리형")
                voices = content_pool["voices"]
                analysis = auto_generate_voices_analysis(topic)
                result = generate_style3(topic, voices, analysis, company_name)
                render_blog_preview(result, uploaded_files, key_prefix="t3")
                st.download_button("💾 텍스트 파일로 다운로드", data=result.encode("utf-8"), file_name=f"{topic}_스타일3.txt", mime="text/plain", key="dl_t3")

        def render_hashtags(tab):
            with tab:
                st.subheader("해시태그")
                hashtags = generate_educational_hashtags(topic, company_target or "직장인")
                st.text_area("해시태그", value=hashtags, height=100, key="hashtags_out", label_visibility="collapsed")
                if st.button("📋 복사", key="copy_hash"):
                    st.code(hashtags)

        def render_thumbnails(tab):
            with tab:
                st.subheader("썸네일 문구")
                hooks = generate_thumbnail_hooks(topic, company_target or "직장인")
                formatted = format_thumbnail_output(hooks)
                st.text_area("썸네일 훅 문구", value=formatted, height=200, key="thumb_out", label_visibility="collapsed")
                if st.button("📋 복사", key="copy_thumb"):
                    st.code(formatted)

        # ── 렌더링 실행 ──
        if generate_all:
            if use_ai:
                render_ai_style(tabs[0], 1, "ai1")
                render_ai_style(tabs[1], 2, "ai2")
                render_ai_style(tabs[2], 3, "ai3")
            else:
                render_template_style1(tabs[0])
                render_template_style2(tabs[1])
                render_template_style3(tabs[2])
            render_hashtags(tabs[3])
            render_thumbnails(tabs[4])
        else:
            # style_choice에서 숫자 추출 (안전하게)
            style_num = 1  # 기본값
            for ch in style_choice:
                if ch in ("1", "2", "3"):
                    style_num = int(ch)
                    break

            if use_ai:
                render_ai_style(tabs[0], style_num, f"ai{style_num}")
            else:
                if style_num == 1:
                    render_template_style1(tabs[0])
                elif style_num == 2:
                    render_template_style2(tabs[0])
                else:
                    render_template_style3(tabs[0])
            render_hashtags(tabs[1])
            render_thumbnails(tabs[2])


if __name__ == "__main__":
    main()
