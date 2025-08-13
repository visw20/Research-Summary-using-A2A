# =============================
# FILE: app.py (Frontend)
# =============================

import streamlit as st
import pandas as pd
from datetime import datetime
from main import DataGatheringAgent, SummaryAgent, TaskConfig

st.set_page_config(page_title="Research + Summary App", page_icon="🤖", layout="wide")
st.title("🤖 Research + Summary Agent")

with st.sidebar:
    st.header("⚙️ Settings")
    # groq_api_key = st.text_input("Groq API Key", type="password", value=st.secrets.get("GROQ_API_KEY", ""))
    groq_api_key = st.secrets.get("GROQ_API_KEY") or os.getenv("GROQ_API_KEY")
    if not groq_api_key:
        st.error("Please enter your Groq API key")
        st.stop()

    task_type = st.selectbox("Task Type", ["general_summary", "news_analysis", "market_research", "tech_analysis", "competitor_analysis"])
    focus_type = st.selectbox("Focus", ["key_insights", "action_items", "trends", "technical", "summary"])
    # max_words = st.slider("Max Summary Words", 200, 2000, 1000)
    max_words = st.slider("Max Summary Words", 200, 5000, 1000, step=100)


agent_a = DataGatheringAgent()
agent_b = SummaryAgent(groq_api_key)

st.markdown("---")
tab1, tab2, tab3 = st.tabs(["🔍 Single URL", "📚 Batch URLs", "📊 Results"])

with tab1:
    st.header("Single URL Research")
    url = st.text_input("Enter URL to scrape:", placeholder="https://example.com")

    if st.button("🚀 Start Research"):
        if url:
            task_config = TaskConfig(type=task_type, focus=focus_type, max_words=max_words)
            
            with st.expander("📥 Agent A: Data Gathering", expanded=True):
                data = agent_a.scrape_website(url)
                if not data.error:
                    # Display as plain text
                    st.markdown(f"**Title:** {data.title}")
                    st.markdown(f"**URL:** {data.url}")
                    st.markdown(f"**Metadata:**")
                    st.markdown(f"- Word Count: {data.metadata.get('word_count', 'N/A')}")
                    st.markdown(f"- Link Count: {data.metadata.get('link_count', 'N/A')}")
                    st.markdown(f"- Image Count: {data.metadata.get('image_count', 'N/A')}")
                    st.markdown(f"- Domain: {data.metadata.get('domain', 'N/A')}")
                    st.markdown("**Content Preview:**")
                    st.text(data.content[:200] + "...")

            with st.expander("🤖 Agent B: Summary", expanded=True):
                summary = agent_b.generate_summary(data, task_config)
                st.markdown("### Summary:")
                st.markdown(summary)

                # Save to session state
                st.session_state.latest_summary = summary
                st.session_state.latest_data = data
        else:
            st.error("Please enter a valid URL")


with tab2:
    st.header("Batch URL Research")
    
    # Only Text Area input now
    raw = st.text_area("Enter URLs (one per line):", height=150)
    urls = [u.strip() for u in raw.split('\n') if u.strip()]

    if urls:
        st.info(f"Found {len(urls)} URLs")
        if st.button("🚀 Start Batch Research"):
            task_config = TaskConfig(type=task_type, focus=focus_type, max_words=max_words)

            with st.expander("📥 Agent A: Data Gathering", expanded=True):
                results = agent_a.scrape_multiple_urls(urls)

            with st.expander("🤖 Agent B: Summary", expanded=True):
                summary = agent_b.generate_summary(results, task_config)
                st.markdown("### Batch Summary:")
                st.markdown(summary)

                # Save results to session state
                st.session_state.latest_summary = summary
                st.session_state.latest_batch_data = results

with tab3:
    st.header("📊 Results & Analytics")
    if 'latest_summary' in st.session_state:
        st.subheader("Latest Summary")
        st.markdown(st.session_state.latest_summary)
        st.download_button("📄 Download Summary", st.session_state.latest_summary, file_name=f"summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md", mime="text/markdown")

    if 'latest_batch_data' in st.session_state:
        st.subheader("Batch Analytics")
        data = st.session_state.latest_batch_data
        good = [d for d in data if not d.error]
        bad = [d for d in data if d.error]

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total URLs", len(data))
        col2.metric("Success", len(good))
        col3.metric("Errors", len(bad))
        col4.metric("Success Rate", f"{len(good)/len(data)*100:.1f}%")

        df = pd.DataFrame([{
            'URL': d.url,
            'Title': d.title,
            'Status': 'OK' if not d.error else 'Error',
            'Words': d.metadata['word_count'] if not d.error else 0,
            'Links': d.metadata['link_count'] if not d.error else 0,
            'Images': d.metadata['image_count'] if not d.error else 0,
            'Error': d.error or ''
        } for d in data])

        st.dataframe(df, use_container_width=True)
    if 'latest_summary' not in st.session_state and 'latest_batch_data' not in st.session_state:
        st.info("No results yet. Run a research task first.")










# # #trying to do multi-agent orchestration pattern.
# # # app.py

# import streamlit as st
# import pandas as pd
# from datetime import datetime
# from main import DataGatheringAgent, SummaryAgent, TaskConfig

# st.set_page_config(page_title="Research + Summary App", layout="wide")
# st.title("🤖 Research + Summary Agent")

# with st.sidebar:
#     st.header("⚙️ Settings")
#     groq_api_key = st.text_input("Groq API Key", type="password", value=st.secrets.get("GROQ_API_KEY", ""))
#     if not groq_api_key:
#         st.error("Please enter your Groq API key")
#         st.stop()

#     task_type = st.selectbox("Task Type", ["general_summary", "news_analysis", "market_research", "tech_analysis", "competitor_analysis"])
#     focus_type = st.selectbox("Focus", ["key_insights", "action_items", "trends", "technical", "summary"])
#     max_words = st.slider("Max Summary Words", 200, 2000, 1000)

# agent_a = DataGatheringAgent()
# agent_b = SummaryAgent(groq_api_key)

# st.markdown("---")
# tab1, tab2, tab3 = st.tabs(["🔍 Single URL", "📚 Batch URLs", "📊 Results"])

# with tab1:
#     st.header("Single URL Research")
#     url = st.text_input("Enter URL to scrape:", placeholder="https://example.com")

#     if st.button("🚀 Start Research"):
#         if url:
#             task_config = TaskConfig(type=task_type, focus=focus_type, max_words=max_words)
#             with st.expander("📥 Agent A: Data Gathering", expanded=True):
#                 data = agent_a.scrape_website(url)
#                 if not data.error:
#                     st.markdown(f"**Title:** {data.title}")
#                     st.markdown(f"**URL:** {data.url}")
#                     st.markdown(f"**Word Count:** {data.metadata['word_count']}")
#                     st.markdown(f"**Links:** {data.metadata['link_count']}")
#                     st.markdown(f"**Images:** {data.metadata['image_count']}")
#                     st.markdown(f"**Domain:** {data.metadata['domain']}")
#                     st.markdown("**Content Preview:**")
#                     st.text(data.content[:500] + "...")

#             with st.expander("🤖 Agent B: Summary", expanded=True):
#                 summary = agent_b.generate_summary(data, task_config)
#                 st.markdown("### Summary")
#                 st.markdown(summary)

#                 st.session_state.latest_summary = summary
#                 st.session_state.latest_data = data
#         else:
#             st.error("Please enter a valid URL")

# with tab2:
#     st.header("Batch URL Research")
#     raw = st.text_area("Enter URLs (one per line):", height=150)
#     urls = [u.strip() for u in raw.split('\n') if u.strip()]

#     if urls:
#         st.info(f"Found {len(urls)} URLs")
#         if st.button("🚀 Start Batch Research"):
#             task_config = TaskConfig(type=task_type, focus=focus_type, max_words=max_words)
#             with st.expander("📥 Agent A: Data Gathering", expanded=True):
#                 results = agent_a.scrape_multiple_urls(urls)

#             with st.expander("🤖 Agent B: Summary", expanded=True):
#                 summary = agent_b.generate_summary(results, task_config)
#                 st.markdown("### Batch Summary")
#                 st.markdown(summary)

#                 st.session_state.latest_summary = summary
#                 st.session_state.latest_batch_data = results

# with tab3:
#     st.header("📊 Results & Analytics")
#     if 'latest_summary' in st.session_state:
#         st.subheader("Latest Summary")
#         st.markdown(st.session_state.latest_summary)
#         st.download_button("📄 Download Summary", st.session_state.latest_summary, file_name=f"summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md", mime="text/markdown")

#     if 'latest_batch_data' in st.session_state:
#         st.subheader("Batch Analytics")
#         data = st.session_state.latest_batch_data
#         good = [d for d in data if not d.error]
#         bad = [d for d in data if d.error]

#         col1, col2, col3, col4 = st.columns(4)
#         col1.metric("Total URLs", len(data))
#         col2.metric("Success", len(good))
#         col3.metric("Errors", len(bad))
#         col4.metric("Success Rate", f"{len(good)/len(data)*100:.1f}%")

#         df = pd.DataFrame([{
#             'URL': d.url,
#             'Title': d.title,
#             'Status': 'OK' if not d.error else 'Error',
#             'Words': d.metadata['word_count'] if not d.error else 0,
#             'Links': d.metadata['link_count'] if not d.error else 0,
#             'Images': d.metadata['image_count'] if not d.error else 0,
#             'Error': d.error or ''
#         } for d in data])
#         st.dataframe(df, use_container_width=True)

#     if 'latest_summary' not in st.session_state and 'latest_batch_data' not in st.session_state:
#         st.info("No results yet. Run a research task first.")













