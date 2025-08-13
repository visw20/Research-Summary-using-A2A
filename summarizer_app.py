# # summarizer_app.py (Agent B)

# import streamlit as st
# import requests
# import json
# from main import SummaryAgent, TaskConfig

# st.set_page_config(page_title="Agent B - Summarizer", layout="wide")
# st.title("🤖 Agent B: Summarizer")

# groq_api_key = st.secrets.get("GROQ_API_KEY") or os.getenv("GROQ_API_KEY")
# agent_b = SummaryAgent(groq_api_key)


# url = st.text_input("Paste Agent A URL JSON endpoint (e.g., http://localhost:8501/json-output):")

# task_type = st.selectbox("Task Type", ["general_summary", "news_analysis"])
# focus_type = st.selectbox("Focus", ["key_insights", "action_items"])
# max_words = st.slider("Max Words", 200, 5000, 1000, step=100)

# if st.button("Generate Summary"):
#     try:
#         response = requests.get(url)
#         data = response.json()

#         # Create TaskConfig
#         config = TaskConfig(type=task_type, focus=focus_type, max_words=max_words)

#         # Call summary
#         summary = agent_b.generate_summary(data, config)
#         st.subheader("Summary:")
#         st.markdown(summary)

#     except Exception as e:
#         st.error(f"❌ Failed to fetch or summarize: {e}")










# summarizer_app.py (Agent B) - FIXED
# summarizer_app.py (Agent B) - Session State File Solution

# summarizer_app.py (Agent B) - Session State File Solution

# import streamlit as st
# import json
# import os
# import tempfile
# from main import SummaryAgent, TaskConfig

# # Create a simple data class to match what SummaryAgent expects
# class ScrapedData:
#     def __init__(self, data_dict):
#         self.url = data_dict.get('url', '')
#         self.title = data_dict.get('title', '')
#         self.content = data_dict.get('content', '')
#         self.metadata = data_dict.get('metadata', {})
#         self.timestamp = data_dict.get('timestamp', None)
#         self.error = None  # No error since we loaded successfully

# st.set_page_config(page_title="Agent B - Summarizer", layout="wide")
# st.title("🤖 Agent B: Summarizer")

# # Get API key
# groq_api_key = st.secrets.get("GROQ_API_KEY") or os.getenv("GROQ_API_KEY")
# if not groq_api_key:
#     st.error("❌ Groq API key missing.")
#     st.stop()

# agent_b = SummaryAgent(groq_api_key)

# # Path to shared data file
# SHARED_DATA_FILE = os.path.join(tempfile.gettempdir(), "agent_a_data.json")

# # Check if data is available
# if os.path.exists(SHARED_DATA_FILE):
#     try:
#         with open(SHARED_DATA_FILE, 'r', encoding='utf-8') as f:
#             available_data = json.load(f)
#         st.success("✅ Data available from Agent A")
#         st.write(f"**Available data:** {available_data.get('title', 'Unknown')}")
#         st.write(f"**URL:** {available_data.get('url', 'Unknown')}")
#         st.write(f"**Content length:** {len(available_data.get('content', ''))} characters")
#     except Exception as e:
#         st.error(f"❌ Error reading data file: {e}")
#         st.stop()
# else:
#     st.warning("⚠️ No data available from Agent A. Please run Agent A and scrape a website first.")
#     st.info(f"Looking for data file at: `{SHARED_DATA_FILE}`")
#     st.stop()

# # Configuration options
# st.markdown("### 🔧 Summary Configuration")
# task_type = st.selectbox("Task Type", ["general_summary", "news_analysis"])
# focus_type = st.selectbox("Focus", ["key_insights", "action_items"])
# max_words = st.slider("Max Words", 200, 5000, 1000, step=100)

# if st.button("Generate Summary", type="primary"):
#     try:
#         # Read fresh data from file
#         with open(SHARED_DATA_FILE, 'r', encoding='utf-8') as f:
#             data = json.load(f)
        
#         # Validate data structure
#         if not isinstance(data, dict) or 'content' not in data:
#             st.error("❌ Invalid data structure from Agent A")
#             st.stop()

#         # Show what we're summarizing
#         with st.expander("📄 Data being summarized"):
#             st.write(f"**Title:** {data.get('title', 'N/A')}")
#             st.write(f"**URL:** {data.get('url', 'N/A')}")
#             st.write(f"**Content preview:** {data.get('content', '')[:500]}...")

#         # Generate summary
#         with st.spinner("🤖 Generating summary..."):
#             config = TaskConfig(type=task_type, focus=focus_type, max_words=max_words)
            
#             # Convert dictionary to object with attributes (what SummaryAgent expects)
#             data_obj = ScrapedData(data)
            
#             # Now pass the object with attributes
#             summary = agent_b.generate_summary(data_obj, config)

#             st.markdown("### 📝 Generated Summary:")
#             st.markdown(summary)
            
#             # Option to save summary
#             if st.button("💾 Save Summary"):
#                 summary_file = os.path.join(tempfile.gettempdir(), "agent_b_summary.txt")
#                 with open(summary_file, 'w', encoding='utf-8') as f:
#                     f.write(f"Summary of: {data.get('title', 'Unknown')}\n")
#                     f.write(f"URL: {data.get('url', 'Unknown')}\n")
#                     f.write(f"Generated by Agent B\n")
#                     f.write("="*50 + "\n\n")
#                     f.write(summary)
#                 st.success(f"Summary saved to: {summary_file}")

#     except Exception as e:
#         st.error(f"❌ Summary generation failed: {e}")
#         st.write("**Error details:**", str(e))

# # Refresh button to check for new data
# if st.button("🔄 Refresh Data"):
#     st.rerun()





#ok

# import streamlit as st
# import json
# import os
# import tempfile
# import openai  # Used for Groq-compatible clients

# # === Summary Tools ===
# class TaskConfig:
#     def __init__(self, type="general_summary", focus="key_insights", max_words=1000):
#         self.type = type
#         self.focus = focus
#         self.max_words = max_words

# class SummaryAgent:
#     def __init__(self, api_key: str):
#         self.client = openai.OpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")

#     def _build_prompt(self, data, task_config: TaskConfig) -> str:
#         return (
#             f"Summarize the content from the URL: {data.url}\n\n"
#             f"Title: {data.title}\n\n"
#             f"Content:\n{data.content}\n\n"
#             f"Task Type: {task_config.type}\n"
#             f"Focus: {task_config.focus}\n"
#             f"Limit the output to {task_config.max_words} words.\n"
#         )

#     def generate_summary(self, data, task_config: TaskConfig) -> str:
#         try:
#             prompt = self._build_prompt(data, task_config)

#             # Estimate number of tokens in the prompt (approx. 1.3 tokens per word)
#             prompt_token_estimate = int(len(prompt.split()) * 1.3)

#             # Max tokens the model supports is 8192 total (prompt + completion)
#             available_tokens = 8192 - prompt_token_estimate

#             # Safe cap on max_tokens (can't exceed available, and not too huge)
#             max_tokens = min(available_tokens, task_config.max_words * 2, 2048)

#             response = self.client.chat.completions.create(
#                 model="meta-llama/llama-4-maverick-17b-128e-instruct",
#                 messages=[
#                     {"role": "system", "content": "You are an expert research analyst."},
#                     {"role": "user", "content": prompt}
#                 ],
#                 max_tokens=max_tokens,
#                 temperature=0.7
#             )

#             return response.choices[0].message.content

#         except Exception as e:
#             return f"❌ Failed to generate summary: {e}"


# # === UI ===
# class ScrapedData:
#     def __init__(self, data_dict):
#         self.url = data_dict.get('url', '')
#         self.title = data_dict.get('title', '')
#         self.content = data_dict.get('content', '')
#         self.metadata = data_dict.get('metadata', {})
#         self.timestamp = data_dict.get('timestamp', None)
#         self.error = None

# st.set_page_config(page_title="Agent B - Summarizer", layout="wide")
# st.title("🤖 Agent B: Summarizer")

# groq_api_key = st.secrets.get("GROQ_API_KEY") or os.getenv("GROQ_API_KEY")
# if not groq_api_key:
#     st.error("❌ Groq API key missing.")
#     st.stop()

# agent_b = SummaryAgent(groq_api_key)
# SHARED_DATA_FILE = os.path.join(tempfile.gettempdir(), "agent_a_data.json")

# # Load data
# if os.path.exists(SHARED_DATA_FILE):
#     with open(SHARED_DATA_FILE, 'r', encoding='utf-8') as f:
#         available_data = json.load(f)
#     st.success("✅ Data available from Agent A")
#     st.write(f"**Available data:** {available_data.get('title', 'Unknown')}")
#     st.write(f"**URL:** {available_data.get('url', 'Unknown')}")
#     st.write(f"**Content length:** {len(available_data.get('content', ''))} characters")
# else:
#     st.warning("⚠️ No data available from Agent A.")
#     st.stop()

# st.markdown("### 🔧 Summary Configuration")
# task_type = st.selectbox("Task Type", ["general_summary", "news_analysis"])
# focus_type = st.selectbox("Focus", ["key_insights", "action_items"])
# max_words = st.slider("Max Words", 200, 5000, 1000, step=100)

# if st.button("Generate Summary", type="primary"):
#     try:
#         with open(SHARED_DATA_FILE, 'r', encoding='utf-8') as f:
#             data = json.load(f)

#         st.write("📄 Preview:")
#         st.code(data.get("content", "")[:500] + "...")

#         config = TaskConfig(type=task_type, focus=focus_type, max_words=max_words)
#         data_obj = ScrapedData(data)

#         with st.spinner("🤖 Generating summary..."):
#             summary = agent_b.generate_summary(data_obj, config)

#         st.markdown("### 📝 Generated Summary:")
#         st.markdown(summary)

#     except Exception as e:
#         st.error(f"❌ Summary generation failed: {e}")





#ok
#implemented  python_a2a

# import os
# import openai
# import streamlit as st
# from python_a2a import A2AClient, Message, TextContent, MessageRole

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

# st.set_page_config(page_title="Agent B - Summarizer", layout="wide")
# st.title("🤖 Agent B: Summarizer")

# api_key = st.secrets.get("GROQ_API_KEY") or os.getenv("GROQ_API_KEY")
# if not api_key:
#     st.error("API key missing.")
#     st.stop()

# agent = SummaryAgent(api_key)
# # a2a_url = st.text_input("Scraper Agent URL", value="http://localhost:8601/a2a")
# a2a_url = st.text_input("Scraper Agent URL", value="http://localhost:8789/a2a")

# task_type = st.selectbox("Task Type", ["general_summary", "news_analysis"])
# focus = st.selectbox("Focus", ["key_insights", "action_items"])
# max_words = st.slider("Max Words", 200, 5000, 1000, step=100)

# url = st.text_input("URL to summarize", "")

# if st.button("Scrape & Summarize"):
#     if not url:
#         st.warning("Please enter a URL to scrape.")
#         st.stop()

#     client = A2AClient(a2a_url)
#     msg = Message(content=TextContent(text=url), role=MessageRole.USER)
#     resp = client.send_message(msg)
#     scraped = resp.content.text

#     st.subheader("🔍 Scraped Content Preview")
#     st.write(scraped[:500] + "...")

#     config = TaskConfig(type=task_type, focus=focus, max_words=max_words)
#     with st.spinner("Generating summary..."):
#         summary = agent.generate_summary(scraped, config)
#     st.header("📝 Summary")
#     st.write(summary)






#ok

import os
import openai
from python_a2a import A2AServer, Message, TextContent, MessageRole, run_server
from dotenv import load_dotenv
load_dotenv()

class TaskConfig:
    def __init__(self, type="general_summary", focus="key_insights", max_words=1000):
        self.type = type
        self.focus = focus
        self.max_words = max_words

class SummaryAgent(A2AServer):
    def __init__(self):
        super().__init__(name="SummarizerAgent", description="Summarizes scraped text content.")
        self.api_key = os.environ.get("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("GROQ_API_KEY not set.")
        self.client = openai.OpenAI(api_key=self.api_key, base_url="https://api.groq.com/openai/v1")

    # def build_prompt(self, scraped: str, config: TaskConfig):
    #     return (
    #         f"You are an expert analyst. Summarize the following content with focus on “{config.focus}”.\n\n"
    #         f"Content:\n{scraped}\n\nLimit summary to approx {config.max_words} words."
    #     )
    
    def build_prompt(self, scraped: str, config: TaskConfig):
        return (
            f"You are an expert analyst. Provide a comprehensive and detailed summary of the following content with focus on \"{config.focus}\".\n\n"
            f"Content:\n{scraped}\n\nProvide approximately {config.max_words} words. Be thorough and include all important details."
        )

    def generate_summary(self, scraped_text, config: TaskConfig):
        prompt = self.build_prompt(scraped_text, config)
        prompt_tokens = int(len(prompt.split()) * 1.3)
        # max_tokens = min(8192 - prompt_tokens, config.max_words * 2, 2048)
        max_tokens = min(8192 - prompt_tokens, config.max_words * 2)
        response = self.client.chat.completions.create(
            model="meta-llama/llama-4-maverick-17b-128e-instruct",
            messages=[
                {"role": "system", "content": "You are an expert research analyst."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=max_tokens,
            temperature=0.7
        )
        return response.choices[0].message.content

    def handle_message(self, message: Message) -> Message:
        full_text = message.content.text.strip()
        lines = full_text.split("\n")

        # Strip out the 'Title:' line if it exists
        if lines and lines[0].lower().startswith("title:"):
            raw_text = "\n".join(lines[1:]).strip()
        else:
            raw_text = full_text

        print(f"📩 Received summarization request. Content size: {len(raw_text.split())} words")

        config = TaskConfig(
            type="general_summary",
            focus="key_insights",
            max_words=5000
        )

        summary = self.generate_summary(raw_text, config)

        print(f"✅ Summary generated. Length: {len(summary.split())} words")
        print("📤 Sending summary back to central agent.")

        return Message(
            role=MessageRole.AGENT,
            content=TextContent(text=summary),
            parent_message_id=message.message_id,
            conversation_id=message.conversation_id
        )


if __name__ == "__main__":
    agent = SummaryAgent()
    run_server(agent, host="127.0.0.1", port=8788)  # You can change port if needed





