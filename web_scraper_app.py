# # web_scraper_app.py (Agent A)

# import streamlit as st
# from main import DataGatheringAgent

# st.set_page_config(page_title="Agent A - Web Scraper", layout="wide")
# st.title("🔍 Agent A: Web Scraper")

# agent = DataGatheringAgent()

# url = st.text_input("Enter URL to scrape:", placeholder="https://example.com")
# if st.button("Scrape"):
#     if url:
#         data = agent.scrape_website(url)
#         if not data.error:
#             st.success("✅ Scraping successful")
#             st.json({
#                 "url": data.url,
#                 "title": data.title,
#                 "metadata": data.metadata,
#                 "content": data.content[:1000]  # Truncate preview
#             })
#         else:
#             st.error(f"❌ Error: {data.error}")
#     else:
#         st.warning("Please enter a valid URL")






# web_scraper_app.py (Agent A) - FIXED

# web_scraper_app.py (Agent A) - Session State File Solution
# web_scraper_app.py (Agent A) - Session State File Solution

# import streamlit as st
# from main import DataGatheringAgent
# import json
# import os
# import tempfile
# import time

# st.set_page_config(page_title="Agent A - Web Scraper", layout="wide")
# st.title("🔍 Agent A: Web Scraper")

# agent = DataGatheringAgent()

# # Create a shared data file path
# SHARED_DATA_FILE = os.path.join(tempfile.gettempdir(), "agent_a_data.json")

# # Store the scraped result in session_state
# if "latest_data" not in st.session_state:
#     st.session_state.latest_data = None

# # Clear old data file when starting fresh (optional)
# if st.button("🗑️ Clear Previous Data", help="Remove old scraped data"):
#     if os.path.exists(SHARED_DATA_FILE):
#         os.remove(SHARED_DATA_FILE)
#         st.session_state.latest_data = None
#         st.success("✅ Previous data cleared!")
#         st.rerun()

# url = st.text_input("Enter URL to scrape:", placeholder="https://example.com")
# if st.button("Scrape"):
#     if url:
#         data = agent.scrape_website(url)
#         if not data.error:
#             scraped_data = {
#                 "url": data.url,
#                 "title": data.title,
#                 "metadata": data.metadata,
#                 "content": data.content,
#                 "timestamp": time.time()
#             }
            
#             st.session_state.latest_data = scraped_data
            
#             # Save to shared file for Agent B
#             try:
#                 with open(SHARED_DATA_FILE, 'w', encoding='utf-8') as f:
#                     json.dump(scraped_data, f, ensure_ascii=False, indent=2)
#                 st.success("✅ Scraping successful - Data saved for Agent B")
#             except Exception as e:
#                 st.error(f"❌ Failed to save data: {e}")

#             # Show result preview
#             st.markdown("### 📄 Scraped Data (Preview)")
#             st.write(f"**Title:** {data.title}")
#             st.write(f"**URL:** {data.url}")
#             st.write("**Metadata:**")
#             st.markdown(f"- Word Count: {data.metadata.get('word_count', 'N/A')}")
#             st.markdown(f"- Link Count: {data.metadata.get('link_count', 'N/A')}")
#             st.markdown(f"- Image Count: {data.metadata.get('image_count', 'N/A')}")
#             st.markdown(f"- Domain: {data.metadata.get('domain', 'N/A')}")

#             st.write("**Content Preview:**")
#             st.text(data.content[:1000] + "...")
            
#             # Show file path for Agent B
#             st.info(f"📁 Data file location: `{SHARED_DATA_FILE}`")
            
#         else:
#             st.error(f"❌ Error: {data.error}")
#     else:
#         st.warning("Please enter a valid URL")

# # Show current data status in sidebar
# if os.path.exists(SHARED_DATA_FILE):
#     try:
#         with open(SHARED_DATA_FILE, 'r', encoding='utf-8') as f:
#             file_data = json.load(f)
#         st.sidebar.success("✅ Data ready for Agent B")
#         st.sidebar.write(f"**Title:** {file_data.get('title', 'Unknown')[:50]}...")
#         st.sidebar.write(f"**Scraped:** {time.strftime('%H:%M:%S', time.localtime(file_data.get('timestamp', 0)))}")
        
#         # Add button to clear data in sidebar
#         if st.sidebar.button("🗑️ Clear Data"):
#             os.remove(SHARED_DATA_FILE)
#             st.session_state.latest_data = None
#             st.rerun()
#     except:
#         st.sidebar.warning("⚠️ Data file corrupted")
#         if st.sidebar.button("🔧 Fix corrupted file"):
#             os.remove(SHARED_DATA_FILE)
#             st.rerun()
# else:
#     st.sidebar.info("ℹ️ No data available - scrape a website first")








#ok

# import streamlit as st
# import requests
# from bs4 import BeautifulSoup
# import json
# import os
# import tempfile
# import time

# # === Define Agent A class ===
# class DataGatheringAgent:
#     def scrape_website(self, url):
#         try:
#             response = requests.get(url, timeout=10)
#             soup = BeautifulSoup(response.text, 'html.parser')

#             text = ' '.join([p.get_text() for p in soup.find_all('p')])
#             metadata = {
#                 "word_count": len(text.split()),
#                 "link_count": len(soup.find_all('a')),
#                 "image_count": len(soup.find_all('img')),
#                 "domain": requests.utils.urlparse(url).netloc
#             }

#             return type("ScrapedResult", (), {
#                 "url": url,
#                 "title": soup.title.string if soup.title else "No Title",
#                 "metadata": metadata,
#                 "content": text,
#                 "error": None
#             })()
#         except Exception as e:
#             return type("ScrapedResult", (), {"error": str(e)})

# # === UI ===
# st.set_page_config(page_title="Agent A - Web Scraper", layout="wide")
# st.title("🔍 Agent A: Web Scraper")

# agent = DataGatheringAgent()
# SHARED_DATA_FILE = os.path.join(tempfile.gettempdir(), "agent_a_data.json")

# if "latest_data" not in st.session_state:
#     st.session_state.latest_data = None

# if st.button("🗑️ Clear Previous Data"):
#     if os.path.exists(SHARED_DATA_FILE):
#         os.remove(SHARED_DATA_FILE)
#         st.session_state.latest_data = None
#         st.success("✅ Previous data cleared!")
#         st.rerun()

# url = st.text_input("Enter URL to scrape:", placeholder="https://example.com")
# if st.button("Scrape"):
#     if url:
#         data = agent.scrape_website(url)
#         if not data.error:
#             scraped_data = {
#                 "url": data.url,
#                 "title": data.title,
#                 "metadata": data.metadata,
#                 "content": data.content,
#                 "timestamp": time.time()
#             }

#             st.session_state.latest_data = scraped_data

#             try:
#                 with open(SHARED_DATA_FILE, 'w', encoding='utf-8') as f:
#                     json.dump(scraped_data, f, ensure_ascii=False, indent=2)
#                 st.success("✅ Scraping successful - Data saved for Agent B")
#             except Exception as e:
#                 st.error(f"❌ Failed to save data: {e}")

#             st.markdown("### 📄 Scraped Data (Preview)")
#             st.write(f"**Title:** {data.title}")
#             st.write(f"**URL:** {data.url}")
#             st.markdown(f"- Word Count: {data.metadata.get('word_count', 'N/A')}")
#             st.markdown(f"- Link Count: {data.metadata.get('link_count', 'N/A')}")
#             st.markdown(f"- Image Count: {data.metadata.get('image_count', 'N/A')}")
#             st.markdown(f"- Domain: {data.metadata.get('domain', 'N/A')}")
#             st.text(data.content[:1000] + "...")

#             st.info(f"📁 Data file location: `{SHARED_DATA_FILE}`")
#         else:
#             st.error(f"❌ Error: {data.error}")
#     else:
#         st.warning("Please enter a valid URL")

# # Sidebar: status
# if os.path.exists(SHARED_DATA_FILE):
#     with open(SHARED_DATA_FILE, 'r', encoding='utf-8') as f:
#         file_data = json.load(f)
#     st.sidebar.success("✅ Data ready for Agent B")
#     st.sidebar.write(f"**Title:** {file_data.get('title', 'Unknown')[:50]}...")
#     st.sidebar.write(f"**Scraped:** {time.strftime('%H:%M:%S', time.localtime(file_data.get('timestamp', 0)))}")
#     if st.sidebar.button("🗑️ Clear Data"):
#         os.remove(SHARED_DATA_FILE)
#         st.session_state.latest_data = None
#         st.rerun()
# else:
#     st.sidebar.info("ℹ️ No data available - scrape a website first")




#implemented  python_a2a

# import requests
# from bs4 import BeautifulSoup
# from python_a2a import A2AServer, Message, TextContent, MessageRole, run_server

# class DataGatheringAgent:
#     def scrape(self, url):
#         try:
#             r = requests.get(url, timeout=10)
#             soup = BeautifulSoup(r.text, 'html.parser')
#             content = ' '.join([p.get_text() for p in soup.find_all('p')])
#             metadata = {
#                 "word_count": len(content.split()),
#                 "link_count": len(soup.find_all('a')),
#                 "image_count": len(soup.find_all('img')),
#                 "domain": requests.utils.urlparse(url).netloc
#             }
#             return {
#                 "url": url,
#                 "title": soup.title.string if soup.title else "No Title",
#                 "content": content,
#                 "metadata": metadata
#             }
#         except Exception as e:
#             return {"error": str(e)}

# class ScraperAgent(A2AServer):
#     def __init__(self):
#         super().__init__(name="WebScraper", description="Scrapes plain text content from URLs.")
#         self.scraper = DataGatheringAgent()

#     def handle_message(self, message: Message) -> Message:
#         url = message.content.text
#         data = self.scraper.scrape(url)
#         text = data.get("content", "")
#         response_text = f"Title: {data.get('title', '')}\n\nContent Preview:\n{text[:2000]}"
#         return Message(
#             content=TextContent(text=response_text),
#             role=MessageRole.AGENT,
#             parent_message_id=message.message_id,
#             conversation_id=message.conversation_id
#         )

# if __name__ == "__main__":
#     agent = ScraperAgent()
#     # run_server(agent, host="0.0.0.0", port=8601)
#     run_server(agent, host="127.0.0.1", port=8789)






#ok

import requests
from bs4 import BeautifulSoup
from python_a2a import A2AServer, Message, TextContent, MessageRole, run_server

class DataGatheringAgent:
    def scrape(self, url):
        try:
            r = requests.get(url, timeout=10)
            soup = BeautifulSoup(r.text, 'html.parser')
            content = ' '.join([p.get_text() for p in soup.find_all('p')])
            metadata = {
                "word_count": len(content.split()),
                "link_count": len(soup.find_all('a')),
                "image_count": len(soup.find_all('img')),
                "domain": requests.utils.urlparse(url).netloc
            }
            return {
                "url": url,
                "title": soup.title.string if soup.title else "No Title",
                "content": content,
                "metadata": metadata
            }
        except Exception as e:
            return {"error": str(e)}

class ScraperAgent(A2AServer):
    def __init__(self):
        super().__init__(name="WebScraper", description="Scrapes plain text content from URLs.")
        self.scraper = DataGatheringAgent()

    def handle_message(self, message: Message) -> Message:
        url = message.content.text
        print(f"📩 Received scraping request for URL: {url}")

        data = self.scraper.scrape(url)
        text = data.get("content", "")
        title = data.get("title", "")

        print(f"✅ Scraping complete. Title: {title}, Words: {len(text.split())}")

        # response_text = f"Title: {title}\n\nContent Preview:\n{text[:2000]}"
        response_text = f"Title: {title}\n\n{text}"

        print("📤 Sending scraped content back to central agent.")

        return Message(
            content=TextContent(text=response_text),
            role=MessageRole.AGENT,
            parent_message_id=message.message_id,
            conversation_id=message.conversation_id
        )


if __name__ == "__main__":
    agent = ScraperAgent()
    # run_server(agent, host="0.0.0.0", port=8601)
    run_server(agent, host="127.0.0.1", port=8789)

