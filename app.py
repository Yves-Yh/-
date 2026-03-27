import streamlit as st
import requests
import json

# 页面标题
st.set_page_config(page_title="光谱AI视频工坊", page_icon="🎬")
st.title("🎬 光谱AI视频工坊")
st.markdown("一键生成带货视频，10秒出片")

# 侧边栏：API配置（建议用secrets管理）
with st.sidebar:
    st.header("⚙️ 配置")
    deepseek_key = st.text_input("DeepSeek API Key", type="password")
    midjourney_key = st.text_input("Midjourney API Key", type="password")
    keling_key = st.text_input("可灵API Key", type="password")
    elevenlabs_key = st.text_input("ElevenLabs API Key", type="password")
    use_mock = st.checkbox("使用模拟模式（无需API密钥）", value=True)

# 主界面
col1, col2 = st.columns(2)
with col1:
    product_name = st.text_input("商品名称", placeholder="例如：运动鞋")
    product_image = st.text_input("商品图片URL", placeholder="https://...")
    scene = st.selectbox("视频场景", ["618大促", "双11", "日常种草", "清仓特卖"])

with col2:
    st.markdown("**示例效果**")
    st.image("https://via.placeholder.com/300x200?text=AI生成视频预览", caption="生成后的视频将显示在这里")

if st.button("✨ 一键生成视频", type="primary"):
    if not product_name or not product_image:
        st.error("请填写商品名称和图片URL")
        st.stop()
    
    with st.spinner("AI正在创作视频，请稍候..."):
        # 这里应该调用你的后端API，但为了演示，我们模拟返回
        if use_mock:
            import time
            time.sleep(2)
            video_url = "https://via.placeholder.com/640x360?text=生成的视频链接"
            st.success("生成成功！")
            st.video(video_url)
            st.info(f"文案示例：{scene}特惠！{product_name}，限时抢购！")
        else:
            # 实际调用API的代码（需实现）
            st.error("真实API模式尚未实现，请使用模拟模式测试")
