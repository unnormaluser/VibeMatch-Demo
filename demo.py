import streamlit as st
from openai import OpenAI

# 设置页面配置
st.set_page_config(
    page_title="VibeMatch",
    page_icon="💬",
    layout="wide"
)

# 页面标题
st.title("VibeMatch 🇺🇸 社交破冰与情绪分析器")

# 侧边栏
with st.sidebar:
    st.header("⚙️ 系统设置")
    
    # API Key 输入
    api_key = st.text_input(
        "🔑 OpenAI API Key",
        type="password",
        placeholder="请输入您的 API Key..."
    )
    
    # 出海市场选择器
    target_market = st.selectbox(
        "� 目标出海市场",
        [
            "🇺🇸 北美市场 (英语)",
            "🇸🇦 中东市场 (阿拉伯语)",
            "🇮🇩 东南亚市场 (印尼语)",
            "🇯🇵 日本市场 (日语)",
            "🇨🇳 国内测试 (中文)"
        ]
    )
    
    # 模型选择
    model选择 = st.selectbox(
        "🤖 AI 模型",
        ["gpt-3.5-turbo", "gpt-4", "文心一言", "通义千问", "智谱GLM"]
    )
    
    st.divider()
    st.caption("💡 VibeMatch 使用先进的 AI 技术，帮助您在不同文化背景下找到最适合的社交破冰方式。")
    st.caption("🎭 支持多种风格，让您的开场白脱颖而出。")
    st.caption("🌍 支持多语言出海，覆盖全球主要市场。")
    
    # 成本看板
    if 'usage_data' in st.session_state and st.session_state.usage_data:
        st.divider()
        st.subheader("💰 成本看板")
        
        usage_data = st.session_state.usage_data
        prompt_tokens = usage_data.get('prompt_tokens', 0)
        completion_tokens = usage_data.get('completion_tokens', 0)
        total_tokens = prompt_tokens + completion_tokens
        
        # 估算成本（假设每1000 tokens成本为0.0003元）
        estimated_cost = (total_tokens / 1000) * 0.0003
        
        st.metric(
            label="消耗 Token 数",
            value=f"{total_tokens:,}",
            delta=f"Prompt: {prompt_tokens:,} | Completion: {completion_tokens:,}"
        )
        
        st.metric(
            label="预估成本",
            value=f"￥{estimated_cost:.6f}",
            delta="极低成本"
        )
        
        st.caption("🚀 底层驱动：国产大模型")

st.divider()

# 主界面分栏
left_col, right_col = st.columns([1, 1.5])

# 左侧：输入区域
with left_col:
    st.subheader("📝 输入信息")
    
    # Bio 输入
    bio_input = st.text_area(
        "对方的 Tinder/Mico 个人简介 (Bio) 或兴趣标签",
        height=180,
        placeholder="例如：Coffee lover ☕ | Travel enthusiast ✈️ | Foodie 🍕\n偶尔健身 | 喜欢独立音乐 | 养了一只猫..."
    )
    
    st.divider()
    
    # Vibe 风格选择
    st.subheader("🎭 Vibe 风格")
    vibe_style = st.radio(
        "选择您想要的破冰风格",
        options=[
            "Gen Z 流行梗",
            "幽默自嘲风",
            "深度存在主义哲理风",
            "热情直球风"
        ],
        horizontal=False
    )
    
    st.divider()
    
    # 生成按钮
    generate_button = st.button(
        "✨ 生成破冰开场白",
        type="primary",
        use_container_width=True
    )

# 右侧：结果展示区
with right_col:
    st.subheader("📊 分析结果")
    
    # 初始化结果展示
    if 'result' not in st.session_state:
        st.session_state.result = None
    
    # 显示等待状态
    if st.session_state.result is None:
        st.info("💬 等待生成破冰开场白...")
        st.markdown("""
        <div style="
            background: #f8f9fa;
            border-radius: 10px;
            padding: 40px;
            text-align: center;
            margin-top: 20px;
        ">
        <span style="font-size: 48px;">💭</span>
        <p style="margin-top: 20px; color: #6c757d;">输入对方的 Bio 并选择风格，点击生成按钮开始分析</p>
        </div>
        """, unsafe_allow_html=True)
    
    # 显示生成结果
    else:
        snapshot, openers = st.session_state.result
        
        # 性格快照
        st.markdown("### 🧠 性格快照")
        st.markdown(f"""
        <div style="
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            border-radius: 15px;
            color: white;
            font-size: 18px;
            text-align: center;
            margin-bottom: 20px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        ">
        {snapshot}
        </div>
        """, unsafe_allow_html=True)
        
        # 破冰话术
        st.markdown("### 💬 破冰话术")
        
        # 聊天气泡样式
        for i, opener in enumerate(openers[:3]):
            st.markdown(f"""
            <div style="
                display: flex;
                justify-content: flex-start;
                margin-bottom: 15px;
            ">
            <div style="
                background: #DCF8C6;
                border-radius: 18px 18px 18px 4px;
                padding: 12px 16px;
                max-width: 80%;
                box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            ">
            <p style="margin: 0; font-size: 14px; line-height: 1.4;">{opener}</p>
            </div>
            </div>
            """, unsafe_allow_html=True)

# 生成函数
def generate_opening_lines(api_key, bio, style, model, market):
    client = OpenAI(api_key=api_key)
    
    # 根据目标市场设置语言和文化提示
    market_config = {
        "🇺🇸 北美市场 (英语)": {
            "language": "英语",
            "culture": "美国年轻世代社交文化（尤其是 Tinder, Bumble, Mico 等平台）",
            "output_lang": "英文"
        },
        "🇸🇦 中东市场 (阿拉伯语)": {
            "language": "阿拉伯语",
            "culture": "中东地区年轻世代社交文化，尊重当地宗教和文化传统",
            "output_lang": "阿拉伯语"
        },
        "🇮🇩 东南亚市场 (印尼语)": {
            "language": "印尼语",
            "culture": "东南亚（特别是印尼）年轻世代社交文化，注重家庭和社区价值观",
            "output_lang": "印尼语"
        },
        "🇯🇵 日本市场 (日语)": {
            "language": "日语",
            "culture": "日本年轻世代社交文化，注重礼貌和含蓄表达",
            "output_lang": "日语"
        },
        "🇨🇳 国内测试 (中文)": {
            "language": "中文",
            "culture": "中国年轻世代社交文化，熟悉国内社交平台特点",
            "output_lang": "中文"
        }
    }
    
    config = market_config.get(market, market_config["🇺🇸 北美市场 (英语)"])
    
    prompt = f"""你是一个精通{config['culture']}的约会教练与心理分析师。

根据用户提供的对方 Bio 和选定的 Vibe 风格，完成两件事：

【性格快照】：用一句话（不多于 20 个字）总结对方的潜在性格特征。

【破冰话术】：生成 3 条完美符合所选 Vibe 风格的{config['output_lang']}开场白（附带简短的中文解释），要求自然、不做作、能引发对方回复的欲望，并且符合{config['culture']}的社交习惯。

对方 Bio：{bio}

选定 Vibe 风格：{style}

目标市场：{market}

请严格按照以下格式返回：
【性格快照】
(一句话描述)

【破冰话术】
1. [{config['output_lang']}开场白] - [中文解释]
2. [{config['output_lang']}开场白] - [中文解释]
3. [{config['output_lang']}开场白] - [中文解释]"""

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": f"你是一个专业的约会教练，擅长分析社交平台上的个人简介并生成吸引人的开场白，精通{config['culture']}。"},
            {"role": "user", "content": prompt}
        ],
        temperature=0.8,
        max_tokens=500
    )

    return response.choices[0].message.content, response.usage

def parse_response(response_text):
    parts = response_text.split("【性格快照】")
    if len(parts) < 2:
        return "无法解析结果", []

    snapshot_part = parts[1]
    opener_part = snapshot_part.split("【破冰话术】")

    snapshot = opener_part[0].strip() if len(opener_part) > 1 else "无法解析"
    openers_text = opener_part[1] if len(opener_part) > 1 else ""

    openers = []
    for line in openers_text.strip().split("\n"):
        line = line.strip()
        if line and (line[0].isdigit() or line.startswith("-")):
            openers.append(line.lstrip("0123456789. -"))

    return snapshot, openers

# 处理生成按钮点击
if generate_button:
    if not api_key:
        st.warning("🔑 嘿～请先输入您的 API Key，让我有能量去跨越太平洋！")
    elif not bio_input.strip():
        st.warning("📝 嘿，请先输入对方的 Bio 让我看看～")
    else:
        with st.spinner(f"正在为{target_market}解析对方的脑电波... 🧠✨"):
            try:
                result, usage = generate_opening_lines(api_key, bio_input, vibe_style, model选择, target_market)
                snapshot, openers = parse_response(result)
                
                # 保存结果到 session state
                st.session_state.result = (snapshot, openers)
                st.session_state.usage_data = {
                    'prompt_tokens': usage.prompt_tokens,
                    'completion_tokens': usage.completion_tokens
                }
                
                # 触发庆祝特效
                st.balloons()
                st.toast(f'✨ 破冰灵感生成完毕！去征服{target_market}的社交场吧！')
                
                # 刷新页面以显示结果
                st.experimental_rerun()
                
            except Exception as e:
                st.error(f"❌ 生成失败：{str(e)}")
