# import os
# import streamlit as st
# from python_a2a import A2AClient, Message, TextContent, MessageRole
# import openai

# # Configuration classes
# class TaskConfig:
#     def __init__(self, type="general_summary", focus="key_insights", max_words=1000):
#         self.type = type
#         self.focus = focus
#         self.max_words = max_words

# class SummaryAgent:
#     def __init__(self, api_key: str):
#         self.client = openai.OpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")

#     def build_prompt(self, scraped: str, config: TaskConfig):
#         return (
#             f"You are an expert analyst. Summarize the following content with focus on “{config.focus}”.\n\n"
#             f"Content:\n{scraped}\n\nLimit summary to approx {config.max_words} words."
#         )

#     def generate_summary(self, scraped_text, config: TaskConfig):
#         prompt = self.build_prompt(scraped_text, config)
#         prompt_tokens = int(len(prompt.split()) * 1.3)
#         max_tokens = min(8192 - prompt_tokens, config.max_words * 2, 2048)
#         resp = self.client.chat.completions.create(
#             model="meta-llama/llama-4-maverick-17b-128e-instruct",
#             messages=[
#                 {"role": "system", "content": "You are an expert research analyst."},
#                 {"role": "user", "content": prompt}
#             ],
#             max_tokens=max_tokens,
#             temperature=0.7
#         )
#         return resp.choices[0].message.content

# # Streamlit UI
# st.set_page_config(page_title="🌐 Central Agent", layout="wide")
# st.title("🌐 Central Agent: Coordinator for Scraper & Summarizer")

# # API Key setup
# api_key = st.secrets.get("GROQ_API_KEY") or os.getenv("GROQ_API_KEY")
# if not api_key:
#     st.error("Missing GROQ_API_KEY")
#     st.stop()

# # Agent URLs
# scraper_url = st.text_input("🔗 Scraper Agent A2A URL", value="http://localhost:8789/a2a")
# summarizer_agent = SummaryAgent(api_key)

# # Input form
# url = st.text_input("🌍 URL to summarize", "")
# task_type = st.selectbox("📘 Task Type", ["general_summary", "news_analysis"])
# focus = st.selectbox("🔎 Focus", ["key_insights", "action_items"])
# max_words = st.slider("📝 Max Words", 200, 5000, 1000, step=100)

# if st.button("🔄 Run End-to-End Pipeline"):
#     if not url:
#         st.warning("Please enter a URL.")
#         st.stop()

#     st.info("🔍 Sending URL to Agent A (Scraper)...")
#     scraper_client = A2AClient(scraper_url)
#     scrape_msg = Message(content=TextContent(text=url), role=MessageRole.USER)
#     response = scraper_client.send_message(scrape_msg)

#     scraped = response.content.text
#     st.subheader("🔍 Scraped Content Preview")
#     st.write(scraped[:1000] + "...")

#     st.info("🧠 Sending content to Agent B (Summarizer)...")
#     config = TaskConfig(type=task_type, focus=focus, max_words=max_words)
#     with st.spinner("Generating summary..."):
#         summary = summarizer_agent.generate_summary(scraped, config)

#     st.success("✅ Summary Ready")
#     st.subheader("📝 Summary")
#     st.write(summary)






#ok

# import os
# import streamlit as st
# from python_a2a import A2AClient, Message, TextContent, MessageRole

# # Streamlit UI
# st.set_page_config(page_title="🌐 Central Agent", layout="wide")
# st.title("🌐 Central Agent: Coordinator for Scraper & Summarizer")

# # Agent A and Agent B URLs
# scraper_url = st.text_input("🔗 Scraper Agent A2A URL", value="http://localhost:8789/a2a")
# summarizer_url = st.text_input("🧠 Summarizer Agent A2A URL", value="http://localhost:8788/a2a")

# # Input form
# url = st.text_input("🌍 URL to summarize", "")
# task_type = st.selectbox("📘 Task Type", ["general_summary", "news_analysis"])
# focus = st.selectbox("🔎 Focus", ["key_insights", "action_items"])
# max_words = st.slider("📝 Max Words", 200, 5000, 1000, step=100)

# if st.button("🔄 Run End-to-End Pipeline"):
#     if not url:
#         st.warning("Please enter a URL.")
#         st.stop()

#     # Send URL to Agent A (Scraper)
#     st.info("🔍 Sending URL to Agent A (Scraper)...")
#     scraper_client = A2AClient(scraper_url)
#     scrape_msg = Message(content=TextContent(text=url), role=MessageRole.USER)
#     response = scraper_client.send_message(scrape_msg)

#     scraped = response.content.text
#     st.subheader("🔍 Scraped Content Preview")
#     st.write(scraped[:1000] + "...")

#     # Send scraped content to Agent B (Summarizer)
#     st.info("🧠 Sending content to Agent B (Summarizer)...")
#     summarizer_client = A2AClient(summarizer_url)
#     summary_msg = Message(content=TextContent(text=scraped), role=MessageRole.USER)
#     summary_response = summarizer_client.send_message(summary_msg)

#     summary = summary_response.content.text
#     st.success("✅ Summary Ready")
#     st.subheader("📝 Summary")
#     st.write(summary)







import os
import streamlit as st
from python_a2a import A2AClient, Message, TextContent, MessageRole
import time

# Page config with custom styling
st.set_page_config(
    page_title="🌐 AI Web Intelligence Hub", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    
    .agent-card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
    }
    
    .success-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 1rem 0;
    }
    
    .metric-card {
        background: white;
        padding: 1rem;
        border-radius: 8px;
        text-align: center;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        border: 1px solid #e9ecef;
    }
    
    .stButton > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.75rem 2rem;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
    }
    
    .status-running {
        color: #ffc107;
    }
    
    .status-complete {
        color: #28a745;
    }
    
    .status-error {
        color: #dc3545;
    }
</style>
""", unsafe_allow_html=True)

# Main header
st.markdown("""
<div class="main-header">
    <h1>🌐 AI Web Intelligence Hub</h1>
    <p>Intelligent Web Scraping & AI-Powered Content Analysis</p>
</div>
""", unsafe_allow_html=True)

# Sidebar configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    
    st.subheader("🔗 Agent Endpoints")
    scraper_url = st.text_input(
        "Scraper Agent URL", 
        value="http://localhost:8789/a2a",
        help="URL endpoint for the web scraping agent"
    )
    summarizer_url = st.text_input(
        "Summarizer Agent URL", 
        value="http://localhost:8788/a2a",
        help="URL endpoint for the content summarization agent"
    )
    
    st.divider()
    
    st.subheader("🎯 Analysis Settings")
    task_type = st.selectbox(
        "Analysis Type", 
        ["general_summary", "news_analysis", "technical_review", "market_research"],
        help="Choose the type of analysis to perform"
    )
    
    focus = st.selectbox(
        "Focus Area", 
        ["key_insights", "action_items", "technical_details", "business_impact"],
        help="Select what aspect to emphasize in the analysis"
    )
    
    max_words = st.slider(
        "Summary Length (words)", 
        200, 5000, 1500, 
        step=100,
        help="Target length for the generated summary"
    )
    
    st.divider()
    
    # Agent status indicators
    st.subheader("🤖 Agent Status")
    st.markdown("🔍 **Scraper Agent**")
    st.markdown("🧠 **Summarizer Agent**")

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("🌍 Web Content Analysis")
    
    # URL input with enhanced styling
    url = st.text_input(
        "Enter URL to analyze:",
        placeholder="https://example.com/article",
        help="Paste the URL of the webpage you want to scrape and analyze"
    )
    
    # Advanced options expander
    with st.expander("🔧 Advanced Options"):
        col_a, col_b = st.columns(2)
        with col_a:
            include_metadata = st.checkbox("Include page metadata", value=True)
            extract_images = st.checkbox("Extract image information", value=False)
        with col_b:
            custom_headers = st.checkbox("Use custom headers", value=False)
            ignore_robots = st.checkbox("Ignore robots.txt", value=False)

with col2:
    st.subheader("📊 Quick Stats")
    
    if 'last_analysis' in st.session_state:
        stats = st.session_state.last_analysis
        
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown(f"""
            <div class="metric-card">
                <h3>{stats.get('word_count', 0)}</h3>
                <p>Words Scraped</p>
            </div>
            """, unsafe_allow_html=True)
            
        with col_b:
            st.markdown(f"""
            <div class="metric-card">
                <h3>{stats.get('summary_words', 0)}</h3>
                <p>Summary Words</p>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("📈 Statistics will appear after your first analysis")

# Main action button
st.divider()

if st.button("🚀 Start AI Analysis Pipeline", type="primary", use_container_width=True):
    if not url:
        st.error("⚠️ Please enter a valid URL to analyze")
        st.stop()
    
    # Initialize progress tracking
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    try:
        # Phase 1: Web Scraping
        status_text.markdown("🔍 **Phase 1:** Extracting content from webpage...")
        progress_bar.progress(25)
        
        scraper_client = A2AClient(scraper_url)
        scrape_msg = Message(content=TextContent(text=url), role=MessageRole.USER)
        
        with st.spinner("Scraping webpage content..."):
            response = scraper_client.send_message(scrape_msg)
            time.sleep(1)  # Visual feedback
        
        scraped = response.content.text
        progress_bar.progress(50)
        
        # Phase 2: Content Analysis
        status_text.markdown("🧠 **Phase 2:** Analyzing content with AI...")
        
        summarizer_client = A2AClient(summarizer_url)
        summary_msg = Message(content=TextContent(text=scraped), role=MessageRole.USER)
        
        with st.spinner("Generating intelligent summary..."):
            summary_response = summarizer_client.send_message(summary_msg)
            time.sleep(1)  # Visual feedback
        
        summary = summary_response.content.text
        progress_bar.progress(100)
        
        # Success state
        status_text.markdown("✅ **Analysis Complete!** Results ready below.")
        
        # Store stats for sidebar
        st.session_state.last_analysis = {
            'word_count': len(scraped.split()),
            'summary_words': len(summary.split()),
            'url': url
        }
        
        st.balloons()
        
        # Results display
        st.markdown("---")
        
        # Tabbed results view
        tab1, tab2, tab3 = st.tabs(["📝 AI Summary", "🔍 Raw Content", "📊 Analysis Details"])
        
        with tab1:
            st.markdown("""
            <div class="success-card">
                <h3>🎯 AI-Generated Summary</h3>
                <p>Intelligent analysis focused on: """ + focus + """</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown(summary)
            
            # Download button for summary
            st.download_button(
                label="📥 Download Summary",
                data=summary,
                file_name=f"summary_{url.split('//')[-1].replace('/', '_')}.txt",
                mime="text/plain"
            )
        
        with tab2:
            st.subheader("🔍 Scraped Content Preview")
            
            # Extract title from scraped content
            lines = scraped.split('\n')
            title = lines[0] if lines and 'Title:' in lines[0] else "Content Preview"
            
            st.markdown(f"**Source:** {url}")
            st.markdown(f"**Page Title:** {title}")
            
            # Show content in expandable section
            with st.expander("View Full Scraped Content"):
                st.text_area("Content", scraped, height=400, disabled=True)
            
            # Show preview
            st.markdown("**Content Preview (first 1000 characters):**")
            st.write(scraped[:1000] + "..." if len(scraped) > 1000 else scraped)
        
        with tab3:
            st.subheader("📊 Analysis Metrics")
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Words Scraped", len(scraped.split()))
            with col2:
                st.metric("Summary Words", len(summary.split()))
            with col3:
                st.metric("Compression Ratio", f"{len(summary.split())/len(scraped.split())*100:.1f}%")
            with col4:
                st.metric("Analysis Type", task_type.replace('_', ' ').title())
            
            st.markdown("**Configuration Used:**")
            config_data = {
                'Task Type': task_type,
                'Focus Area': focus,
                'Max Words': max_words,
                'Source URL': url
            }
            
            for key, value in config_data.items():
                st.markdown(f"- **{key}:** {value}")
        
    except Exception as e:
        progress_bar.progress(0)
        status_text.markdown("")
        st.error(f"❌ **Error occurred:** {str(e)}")
        st.error("Please check that both agents are running and accessible.")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 1rem;">
    <p>🤖 Powered by AI Agents | Built with Streamlit</p>
</div>
""", unsafe_allow_html=True)






