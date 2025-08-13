# # Research + Summary Agent Collaboration System
# # Python + Streamlit + Groq API Implementation

# import streamlit as st
# import requests
# import time
# import json
# import smtplib
# import threading
# from datetime import datetime
# # from email.mime.text import MimeText
# # from email.mime.multipart import MimeMultipart
# from bs4 import BeautifulSoup
# from groq import Groq
# import pandas as pd
# from urllib.parse import urljoin, urlparse
# import re
# import os
# from dataclasses import dataclass
# from typing import List, Dict, Optional
# import asyncio
# import aiohttp
# import telegram
# from telegram import Bot

# # ==============================================
# # DATA MODELS
# # ==============================================

# @dataclass
# class ScrapedData:
#     url: str
#     title: str
#     content: str
#     links: List[Dict]
#     images: List[Dict]
#     metadata: Dict
#     timestamp: str
#     error: Optional[str] = None

# @dataclass
# class TaskConfig:
#     type: str = "general_summary"
#     focus: str = "main_points"
#     delivery_method: str = "streamlit"
#     recipient: Optional[str] = None
#     max_words: int = 1000

# # ==============================================
# # AGENT A: DATA GATHERING & SCRAPING AGENT
# # ==============================================

# class DataGatheringAgent:
#     def __init__(self):
#         self.name = "DataGatherer"
#         self.session = requests.Session()
#         self.session.headers.update({
#             'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
#         })
        
#     def scrape_website(self, url: str, custom_selectors: Dict = None) -> ScrapedData:
#         """Scrape a single website and extract structured data"""
#         try:
#             st.write(f"🕷️ **[{self.name}]** Scraping: {url}")
            
#             # Make request with timeout
#             response = self.session.get(url, timeout=10)
#             response.raise_for_status()
            
#             # Parse HTML
#             soup = BeautifulSoup(response.content, 'html.parser')
            
#             # Default selectors
#             selectors = {
#                 'title': ['title', 'h1', '.title', '#title'],
#                 'content': ['article', '.content', '.post-content', 'main', 'p', '.article-body'],
#                 'links': 'a[href]',
#                 'images': 'img[src]'
#             }
            
#             # Update with custom selectors if provided
#             if custom_selectors:
#                 selectors.update(custom_selectors)
            
#             # Extract data
#             title = self._extract_title(soup, selectors['title'])
#             content = self._extract_content(soup, selectors['content'])
#             links = self._extract_links(soup, selectors['links'], url)
#             images = self._extract_images(soup, selectors['images'], url)
            
#             # Calculate metadata
#             metadata = {
#                 'word_count': len(content.split()),
#                 'link_count': len(links),
#                 'image_count': len(images),
#                 'domain': urlparse(url).netloc
#             }
            
#             scraped_data = ScrapedData(
#                 url=url,
#                 title=title,
#                 content=content[:5000],  # Limit content length
#                 links=links[:20],  # Limit links
#                 images=images[:10],  # Limit images
#                 metadata=metadata,
#                 timestamp=datetime.now().isoformat()
#             )
            
#             st.success(f"✅ **[{self.name}]** Successfully scraped {metadata['word_count']} words")
#             return scraped_data
            
#         except Exception as e:
#             st.error(f"❌ **[{self.name}]** Scraping failed: {str(e)}")
#             return ScrapedData(
#                 url=url,
#                 title="Error",
#                 content="",
#                 links=[],
#                 images=[],
#                 metadata={'word_count': 0, 'link_count': 0, 'image_count': 0},
#                 timestamp=datetime.now().isoformat(),
#                 error=str(e)
#             )
    
#     def _extract_title(self, soup, selectors):
#         """Extract page title using multiple selectors"""
#         for selector in selectors:
#             element = soup.select_one(selector)
#             if element and element.get_text().strip():
#                 return element.get_text().strip()[:200]
#         return "Untitled"
    
#     def _extract_content(self, soup, selectors):
#         """Extract main content using multiple selectors"""
#         content_parts = []
        
#         for selector in selectors:
#             elements = soup.select(selector)
#             for element in elements:
#                 text = element.get_text().strip()
#                 if text and len(text) > 50:  # Only meaningful content
#                     content_parts.append(text)
        
#         # Join and clean content
#         content = ' '.join(content_parts)
#         content = re.sub(r'\s+', ' ', content)  # Remove extra whitespace
#         return content.strip()
    
#     def _extract_links(self, soup, selector, base_url):
#         """Extract links from the page"""
#         links = []
#         for link in soup.select(selector)[:20]:  # Limit to 20 links
#             href = link.get('href')
#             text = link.get_text().strip()
            
#             if href and text:
#                 # Convert relative URLs to absolute
#                 full_url = urljoin(base_url, href)
#                 links.append({
#                     'text': text[:100],  # Limit text length
#                     'url': full_url
#                 })
        
#         return links
    
#     def _extract_images(self, soup, selector, base_url):
#         """Extract images from the page"""
#         images = []
#         for img in soup.select(selector)[:10]:  # Limit to 10 images
#             src = img.get('src')
#             alt = img.get('alt', '')
            
#             if src:
#                 # Convert relative URLs to absolute
#                 full_url = urljoin(base_url, src)
#                 images.append({
#                     'alt': alt[:100],  # Limit alt text
#                     'src': full_url
#                 })
        
#         return images
    
#     def scrape_multiple_urls(self, urls: List[str], custom_selectors: Dict = None) -> List[ScrapedData]:
#         """Scrape multiple URLs with progress tracking"""
#         results = []
#         progress_bar = st.progress(0)
#         status_text = st.empty()
        
#         for i, url in enumerate(urls):
#             status_text.text(f"Processing {i+1}/{len(urls)}: {url}")
            
#             # Scrape the URL
#             data = self.scrape_website(url, custom_selectors)
#             results.append(data)
            
#             # Update progress
#             progress_bar.progress((i + 1) / len(urls))
            
#             # Respectful delay
#             if i < len(urls) - 1:  # Don't delay after the last URL
#                 time.sleep(1)
        
#         status_text.text("✅ Batch scraping completed!")
#         return results

# # ==============================================
# # AGENT B: SUMMARY & DELIVERY AGENT
# # ==============================================

# class SummaryAgent:
#     def __init__(self, groq_api_key: str):
#         self.name = "SummaryAgent"
#         self.client = Groq(api_key=groq_api_key)
        
#     def generate_summary(self, data, task_config: TaskConfig) -> str:
#         """Generate summary using Groq API"""
#         try:
#             st.write(f"🤖 **[{self.name}]** Generating summary with Groq...")
            
#             # Build prompt based on data type and task config
#             prompt = self._build_prompt(data, task_config)
            
#             # Call Groq API
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {
#                         "role": "system",
#                         "content": "You are an expert research analyst and report writer. Create clear, concise, and actionable summaries based on web-scraped data."
#                     },
#                     {
#                         "role": "user", 
#                         "content": prompt
#                     }
#                 ],
#                 model="llama3-8b-8192",  # Fast Groq model
#                 max_tokens=1500,
#                 temperature=0.7
#             )
            
#             summary = chat_completion.choices[0].message.content
#             st.success(f"✅ **[{self.name}]** Summary generated successfully")
            
#             return summary
            
#         except Exception as e:
#             st.error(f"❌ **[{self.name}]** Summary generation failed: {str(e)}")
#             # Fallback to basic summary
#             return self._generate_basic_summary(data)
    
#     def _build_prompt(self, data, task_config: TaskConfig) -> str:
#         """Build AI prompt based on scraped data and task configuration"""
#         is_list = isinstance(data, list)
        
#         prompt = f"Please analyze and summarize the following {'websites' if is_list else 'website'} data:\n\n"
        
#         if is_list:
#             # Multiple websites
#             for i, item in enumerate(data):
#                 if item.error:
#                     prompt += f"{i+1}. ERROR: {item.url} - {item.error}\n"
#                 else:
#                     prompt += f"{i+1}. **{item.title}** ({item.url})\n"
#                     prompt += f"Content ({item.metadata['word_count']} words): {item.content[:800]}...\n\n"
#         else:
#             # Single website
#             prompt += f"**Title:** {data.title}\n"
#             prompt += f"**URL:** {data.url}\n"
#             prompt += f"**Content:** {data.content}\n\n"
        
#         # Add task-specific instructions
#         focus_instructions = {
#             'key_insights': 'Focus on extracting key insights, important findings, and main takeaways.',
#             'action_items': 'Focus on actionable items, recommendations, and next steps.',
#             'trends': 'Focus on trends, patterns, market insights, and data points.',
#             'technical': 'Focus on technical details, specifications, and implementation aspects.',
#             'summary': 'Provide a comprehensive overview highlighting the main points.'
#         }
        
#         prompt += focus_instructions.get(task_config.focus, focus_instructions['summary'])
        
#         # Add formatting instructions
#         prompt += f"""\n\nPlease structure your response as a professional report with:
# 1. **Executive Summary** (2-3 sentences)
# 2. **Key Points** (bullet points)
# 3. **Important Details**
# 4. **Conclusions/Recommendations** (if applicable)

# Keep the response under {task_config.max_words} words and use markdown formatting."""
        
#         return prompt
    
#     def _generate_basic_summary(self, data) -> str:
#         """Generate a basic summary when AI fails"""
#         is_list = isinstance(data, list)
        
#         if is_list:
#             valid_items = [item for item in data if not item.error]
#             error_items = [item for item in data if item.error]
            
#             summary = f"""# Research Summary Report

# ## Executive Summary
# Analyzed {len(data)} websites with {len(valid_items)} successful extractions and {len(error_items)} errors.

# ## Successfully Analyzed Sites:
# """
#             for i, item in enumerate(valid_items):
#                 summary += f"{i+1}. **{item.title}** - {item.metadata['word_count']} words\n"
            
#             summary += f"""
# ## Key Statistics:
# - Total word count: {sum(item.metadata['word_count'] for item in valid_items):,}
# - Total links found: {sum(item.metadata['link_count'] for item in valid_items):,}
# - Total images found: {sum(item.metadata['image_count'] for item in valid_items):,}
# """
            
#             if error_items:
#                 summary += "\n## Errors Encountered:\n"
#                 for item in error_items:
#                     summary += f"- {item.url}: {item.error}\n"
                    
#         else:
#             summary = f"""# Website Analysis Report

# ## Executive Summary
# Analysis of: **{data.title}**

# ## Key Statistics:
# - Word count: {data.metadata['word_count']:,}
# - Links found: {data.metadata['link_count']:,}
# - Images found: {data.metadata['image_count']:,}

# ## Content Preview:
# {data.content[:500]}...

# ---
# *Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*
# """
        
#         return summary
    
#     def send_email(self, summary: str, recipient: str, subject: str = "Research Report") -> bool:
#         """Send email report"""
#         try:
#             st.write(f"📧 **[{self.name}]** Sending email to {recipient}")
            
#             # Email configuration (you'll need to set these)
#             smtp_server = "smtp.gmail.com"
#             smtp_port = 587
#             sender_email = st.secrets.get("EMAIL_USER", "")
#             sender_password = st.secrets.get("EMAIL_PASSWORD", "")
            
#             if not sender_email or not sender_password:
#                 st.error("Email credentials not configured in Streamlit secrets")
#                 return False
            
#             # Create message
#             msg = MimeMultipart()
#             msg['From'] = sender_email
#             msg['To'] = recipient
#             msg['Subject'] = subject
            
#             # HTML body
#             html_body = f"""
#             <html>
#                 <body style="font-family: Arial, sans-serif; margin: 40px;">
#                     <h2 style="color: #333;">Research Summary Report</h2>
#                     <div style="background: #f8f9fa; padding: 20px; border-radius: 8px; border-left: 4px solid #007bff;">
#                         <pre style="white-space: pre-wrap; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; line-height: 1.6;">{summary}</pre>
#                     </div>
#                     <p style="color: #666; font-size: 12px; margin-top: 30px; border-top: 1px solid #eee; padding-top: 20px;">
#                         Generated by Research + Summary Agent System<br>
#                         {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
#                     </p>
#                 </body>
#             </html>
#             """
            
#             msg.attach(MimeText(html_body, 'html'))
            
#             # Send email
#             with smtplib.SMTP(smtp_server, smtp_port) as server:
#                 server.starttls()
#                 server.login(sender_email, sender_password)
#                 server.send_message(msg)
            
#             st.success(f"✅ **[{self.name}]** Email sent successfully!")
#             return True
            
#         except Exception as e:
#             st.error(f"❌ **[{self.name}]** Email sending failed: {str(e)}")
#             return False
    
#     def send_telegram(self, summary: str, chat_id: str) -> bool:
#         """Send Telegram message"""
#         try:
#             st.write(f"📱 **[{self.name}]** Sending Telegram message")
            
#             bot_token = st.secrets.get("TELEGRAM_BOT_TOKEN", "")
#             if not bot_token:
#                 st.error("Telegram bot token not configured in Streamlit secrets")
#                 return False
            
#             bot = Bot(token=bot_token)
            
#             # Telegram has a 4096 character limit
#             max_length = 4000  # Leave some buffer
#             message = f"🤖 *Research Summary Report*\n\n{summary}"
            
#             if len(message) <= max_length:
#                 bot.send_message(chat_id=chat_id, text=message, parse_mode='Markdown')
#             else:
#                 # Split long messages
#                 chunks = [message[i:i+max_length] for i in range(0, len(message), max_length)]
#                 for i, chunk in enumerate(chunks):
#                     prefix = f"*Part {i+1}/{len(chunks)}*\n\n" if i > 0 else ""
#                     bot.send_message(chat_id=chat_id, text=prefix + chunk, parse_mode='Markdown')
            
#             st.success(f"✅ **[{self.name}]** Telegram message sent!")
#             return True
            
#         except Exception as e:
#             st.error(f"❌ **[{self.name}]** Telegram sending failed: {str(e)}")
#             return False

# # ==============================================
# # STREAMLIT WEB INTERFACE
# # ==============================================

# def main():
#     st.set_page_config(
#         page_title="Research + Summary Agents",
#         page_icon="🤖",
#         layout="wide"
#     )
    
#     st.title("🤖 Research + Summary Agent Collaboration System")
#     st.markdown("**Multi-agent system for web scraping and intelligent summarization using Groq AI**")
    
#     # Sidebar configuration
#     with st.sidebar:
#         st.header("⚙️ Configuration")
        
#         # API Keys
#         groq_api_key = st.text_input("Groq API Key", type="password", 
#                                    value=st.secrets.get("GROQ_API_KEY", ""))
        
#         if not groq_api_key:
#             st.error("Please enter your Groq API key to continue")
#             st.stop()
        
#         # Task Configuration
#         st.subheader("Task Settings")
#         task_type = st.selectbox("Task Type", [
#             "general_summary", "news_analysis", "market_research", 
#             "tech_analysis", "competitor_analysis"
#         ])
        
#         focus_type = st.selectbox("Focus", [
#             "key_insights", "action_items", "trends", "technical", "summary"
#         ])
        
#         max_words = st.slider("Max Summary Words", 200, 2000, 1000)
        
#         # Delivery Method
#         st.subheader("Delivery Method")
#         delivery_method = st.selectbox("Delivery", ["streamlit", "email", "telegram"])
        
#         recipient = ""
#         if delivery_method == "email":
#             recipient = st.text_input("Email Address")
#         elif delivery_method == "telegram":
#             recipient = st.text_input("Telegram Chat ID")
    
#     # Initialize agents
#     if 'data_agent' not in st.session_state:
#         st.session_state.data_agent = DataGatheringAgent()
    
#     if 'summary_agent' not in st.session_state:
#         st.session_state.summary_agent = SummaryAgent(groq_api_key)
    
#     # Main interface
#     tab1, tab2, tab3 = st.tabs(["🔍 Single URL", "📚 Batch URLs", "📊 Results"])
    
#     with tab1:
#         st.header("Single URL Research")
        
#         url = st.text_input("Enter URL to scrape:", placeholder="https://example.com")
        
#         col1, col2 = st.columns(2)
#         with col1:
#             custom_title_selector = st.text_input("Title Selector (optional)", placeholder="h1, .title")
#         with col2:
#             custom_content_selector = st.text_input("Content Selector (optional)", placeholder="article, .content")
        
#         if st.button("🚀 Start Research", type="primary"):
#             if url:
#                 # Create task config
#                 task_config = TaskConfig(
#                     type=task_type,
#                     focus=focus_type,
#                     delivery_method=delivery_method,
#                     recipient=recipient,
#                     max_words=max_words
#                 )
                
#                 # Custom selectors
#                 custom_selectors = {}
#                 if custom_title_selector:
#                     custom_selectors['title'] = [custom_title_selector]
#                 if custom_content_selector:
#                     custom_selectors['content'] = [custom_content_selector]
                
#                 # Step 1: Data gathering
#                 with st.expander("📥 Agent A: Data Gathering", expanded=True):
#                     scraped_data = st.session_state.data_agent.scrape_website(url, custom_selectors)
                    
#                     if not scraped_data.error:
#                         st.json({
#                             "title": scraped_data.title,
#                             "url": scraped_data.url,
#                             "metadata": scraped_data.metadata,
#                             "content_preview": scraped_data.content[:200] + "..."
#                         })
                
#                 # Step 2: Summary generation
#                 with st.expander("🤖 Agent B: Summary Generation", expanded=True):
#                     summary = st.session_state.summary_agent.generate_summary(scraped_data, task_config)
                    
#                     # Display summary
#                     st.markdown("### Generated Summary:")
#                     st.markdown(summary)
                    
#                     # Save to session state
#                     st.session_state.latest_summary = summary
#                     st.session_state.latest_data = scraped_data
                
#                 # Step 3: Delivery
#                 if delivery_method != "streamlit" and recipient:
#                     with st.expander("📤 Delivery", expanded=True):
#                         if delivery_method == "email":
#                             success = st.session_state.summary_agent.send_email(summary, recipient)
#                         elif delivery_method == "telegram":
#                             success = st.session_state.summary_agent.send_telegram(summary, recipient)
#             else:
#                 st.error("Please enter a URL")
    
#     with tab2:
#         st.header("Batch URL Research")
        
#         # URL input methods
#         input_method = st.radio("Input Method:", ["Text Area", "Upload CSV"])
        
#         urls = []
#         if input_method == "Text Area":
#             urls_text = st.text_area("Enter URLs (one per line):", height=150)
#             urls = [url.strip() for url in urls_text.split('\n') if url.strip()]
#         else:
#             uploaded_file = st.file_uploader("Upload CSV with URLs", type=['csv'])
#             if uploaded_file:
#                 df = pd.read_csv(uploaded_file)
#                 url_column = st.selectbox("Select URL column:", df.columns)
#                 urls = df[url_column].dropna().tolist()
        
#         if urls:
#             st.info(f"Found {len(urls)} URLs to process")
            
#             if st.button("🚀 Start Batch Research", type="primary"):
#                 # Create task config
#                 task_config = TaskConfig(
#                     type=task_type,
#                     focus=focus_type,
#                     delivery_method=delivery_method,
#                     recipient=recipient,
#                     max_words=max_words
#                 )
                
#                 # Step 1: Batch data gathering
#                 with st.expander("📥 Agent A: Batch Data Gathering", expanded=True):
#                     scraped_results = st.session_state.data_agent.scrape_multiple_urls(urls)
                
#                 # Step 2: Summary generation
#                 with st.expander("🤖 Agent B: Batch Summary Generation", expanded=True):
#                     summary = st.session_state.summary_agent.generate_summary(scraped_results, task_config)
                    
#                     # Display summary
#                     st.markdown("### Generated Batch Summary:")
#                     st.markdown(summary)
                    
#                     # Save to session state
#                     st.session_state.latest_summary = summary
#                     st.session_state.latest_batch_data = scraped_results
                
#                 # Step 3: Delivery
#                 if delivery_method != "streamlit" and recipient:
#                     with st.expander("📤 Delivery", expanded=True):
#                         if delivery_method == "email":
#                             success = st.session_state.summary_agent.send_email(summary, recipient, "Batch Research Report")
#                         elif delivery_method == "telegram":
#                             success = st.session_state.summary_agent.send_telegram(summary, recipient)
    
#     with tab3:
#         st.header("📊 Results & Analytics")
        
#         if 'latest_summary' in st.session_state:
#             # Display latest summary
#             st.subheader("Latest Summary")
#             st.markdown(st.session_state.latest_summary)
            
#             # Download options
#             col1, col2 = st.columns(2)
#             with col1:
#                 st.download_button(
#                     "📄 Download Summary (Markdown)",
#                     st.session_state.latest_summary,
#                     file_name=f"research_summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md",
#                     mime="text/markdown"
#                 )
            
#             # Analytics for batch data
#             if 'latest_batch_data' in st.session_state:
#                 st.subheader("Batch Analytics")
#                 batch_data = st.session_state.latest_batch_data
                
#                 # Success/Error breakdown
#                 successful = [d for d in batch_data if not d.error]
#                 failed = [d for d in batch_data if d.error]
                
#                 col1, col2, col3, col4 = st.columns(4)
#                 with col1:
#                     st.metric("Total URLs", len(batch_data))
#                 with col2:
#                     st.metric("Successful", len(successful))
#                 with col3:
#                     st.metric("Failed", len(failed))
#                 with col4:
#                     st.metric("Success Rate", f"{len(successful)/len(batch_data)*100:.1f}%")
                
#                 # Detailed results table
#                 results_df = pd.DataFrame([
#                     {
#                         'URL': d.url,
#                         'Title': d.title,
#                         'Status': 'Success' if not d.error else 'Error',
#                         'Word Count': d.metadata['word_count'] if not d.error else 0,
#                         'Links': d.metadata['link_count'] if not d.error else 0,
#                         'Images': d.metadata['image_count'] if not d.error else 0,
#                         'Error': d.error if d.error else ''
#                     }
#                     for d in batch_data
#                 ])
                
#                 st.subheader("Detailed Results")
#                 st.dataframe(results_df, use_container_width=True)
#         else:
#             st.info("No results yet. Run a research task to see results here.")
    
#     # Footer
#     st.markdown("---")
#     st.markdown("**🤖 Powered by Groq AI | Built with Streamlit**")

# if __name__ == "__main__":
#     main()




# # 🤖 Research + Summary Agent Collaboration System
# # Let me break down this multi-agent system project in detail:
# # 🎯 Project Overview
# # This is a distributed AI system where two specialized agents work together to automate research workflows:

# # Agent A scrapes and gathers data from websites
# # Agent B uses AI to summarize and deliver intelligent reports
# # Communication happens between agents via HTTP/data exchange
# # Final output is delivered to users via email, Telegram, or web interface

# # Think of it as having two AI assistants: one that reads the internet for you, and another that writes professional summaries.
# # 🏗️ System Architecture
# # User Input (URLs) 
# #     ↓
# # Agent A: Data Gatherer
# # ├── Web Scraping (BeautifulSoup)
# # ├── Content Extraction 
# # ├── Data Cleaning
# # └── Structured Data Output
# #     ↓
# # Agent B: Summary Agent  
# # ├── AI Processing (Groq API)
# # ├── Report Generation
# # ├── Professional Formatting
# # └── Multi-channel Delivery
# #     ↓
# # Final Output (Email/Telegram/UI)







# =============================
# FILE: backend.py
# =============================

import requests
import time
from bs4 import BeautifulSoup
from datetime import datetime
from urllib.parse import urljoin, urlparse
from dataclasses import dataclass
from typing import List, Dict, Optional
from groq import Groq

@dataclass
class ScrapedData:
    url: str
    title: str
    content: str
    links: List[Dict]
    images: List[Dict]
    metadata: Dict
    timestamp: str
    error: Optional[str] = None

@dataclass
class TaskConfig:
    type: str = "general_summary"
    focus: str = "main_points"
    delivery_method: str = "streamlit"
    recipient: Optional[str] = None
    max_words: int = 1000

class DataGatheringAgent:
    def __init__(self):
        self.name = "DataGatherer"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0'
        })

    def scrape_website(self, url: str) -> ScrapedData:
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')

            title = self._extract_title(soup)
            content = self._extract_content(soup)
            links = self._extract_links(soup, url)
            images = self._extract_images(soup, url)

            metadata = {
                'word_count': len(content.split()),
                'link_count': len(links),
                'image_count': len(images),
                'domain': urlparse(url).netloc
            }

            return ScrapedData(
                url=url,
                title=title,
                content=content[:5000],
                links=links[:20],
                images=images[:10],
                metadata=metadata,
                timestamp=datetime.now().isoformat()
            )

        except Exception as e:
            return ScrapedData(
                url=url,
                title="Error",
                content="",
                links=[],
                images=[],
                metadata={'word_count': 0, 'link_count': 0, 'image_count': 0},
                timestamp=datetime.now().isoformat(),
                error=str(e)
            )

    def _extract_title(self, soup):
        for selector in ['title', 'h1', '.title', '#title']:
            element = soup.select_one(selector)
            if element and element.get_text().strip():
                return element.get_text().strip()[:200]
        return "Untitled"

    def _extract_content(self, soup):
        content_parts = []
        for selector in ['article', '.content', '.post-content', 'main', 'p', '.article-body']:
            elements = soup.select(selector)
            for element in elements:
                text = element.get_text().strip()
                if text and len(text) > 50:
                    content_parts.append(text)
        return ' '.join(content_parts).strip()

    def _extract_links(self, soup, base_url):
        links = []
        for link in soup.select('a[href]')[:20]:
            href = link.get('href')
            text = link.get_text().strip()
            if href and text:
                full_url = urljoin(base_url, href)
                links.append({'text': text[:100], 'url': full_url})
        return links

    def _extract_images(self, soup, base_url):
        images = []
        for img in soup.select('img[src]')[:10]:
            src = img.get('src')
            alt = img.get('alt', '')
            if src:
                full_url = urljoin(base_url, src)
                images.append({'alt': alt[:100], 'src': full_url})
        return images

    def scrape_multiple_urls(self, urls: List[str]) -> List[ScrapedData]:
        return [self.scrape_website(url) for url in urls]

class SummaryAgent:
    def __init__(self, groq_api_key: str):
        self.name = "SummaryAgent"
        self.client = Groq(api_key=groq_api_key)

    def generate_summary(self, data, task_config: TaskConfig) -> str:
        try:
            prompt = self._build_prompt(data, task_config)
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {"role": "system", "content": "You are an expert research analyst."},
                    {"role": "user", "content": prompt}
                ],
                model="meta-llama/llama-4-maverick-17b-128e-instruct",
                max_tokens=8192,
                temperature=0.7
            )
            return chat_completion.choices[0].message.content
        except:
            return self._generate_basic_summary(data)

    def _build_prompt(self, data, task_config: TaskConfig) -> str:
        is_list = isinstance(data, list)
        prompt = f"Please analyze and summarize the following {'websites' if is_list else 'website'} data:\n\n"

        if is_list:
            for i, item in enumerate(data):
                if item.error:
                    prompt += f"{i+1}. ERROR: {item.url} - {item.error}\n"
                else:
                    prompt += f"{i+1}. **{item.title}** ({item.url})\n"
                    prompt += f"Content ({item.metadata['word_count']} words): {item.content[:800]}...\n\n"
        else:
            prompt += f"**Title:** {data.title}\n**URL:** {data.url}\n**Content:** {data.content}\n\n"

        instructions = {
            'key_insights': 'Focus on key insights.',
            'action_items': 'Focus on actionable items.',
            'trends': 'Focus on trends.',
            'technical': 'Focus on technical details.',
            'summary': 'Provide a general summary.'
        }

        prompt += instructions.get(task_config.focus, instructions['summary'])
        prompt += f"\n\nFormat as:\n1. Executive Summary\n2. Key Points\n3. Important Details\n4. Conclusions (if any)\n(Max {task_config.max_words} words, markdown format)"
        return prompt

    def _generate_basic_summary(self, data) -> str:
        is_list = isinstance(data, list)
        if is_list:
            valid_items = [item for item in data if not item.error]
            summary = f"Analyzed {len(data)} websites. Success: {len(valid_items)}. Errors: {len(data) - len(valid_items)}."
        else:
            summary = f"Summary for {data.title} ({data.url}):\n\n{data.content[:500]}..."
        return summary








# # #trying to do multi-agent orchestration pattern.

# # # main.py

# import requests
# from bs4 import BeautifulSoup
# from datetime import datetime
# from urllib.parse import urljoin, urlparse
# from dataclasses import dataclass
# from typing import List, Dict, Optional
# from groq import Groq


# @dataclass
# class ScrapedData:
#     url: str
#     title: str
#     content: str
#     links: List[Dict]
#     images: List[Dict]
#     metadata: Dict
#     timestamp: str
#     error: Optional[str] = None


# @dataclass
# class TaskConfig:
#     type: str = "general_summary"
#     focus: str = "summary"
#     delivery_method: str = "streamlit"
#     recipient: Optional[str] = None
#     max_words: int = 1000


# class DataGatheringAgent:
#     def __init__(self):
#         self.session = requests.Session()
#         self.session.headers.update({
#             'User-Agent': 'Mozilla/5.0'
#         })

#     def scrape_website(self, url: str) -> ScrapedData:
#         try:
#             response = self.session.get(url, timeout=10)
#             response.raise_for_status()
#             soup = BeautifulSoup(response.content, 'html.parser')

#             title = self._extract_title(soup)
#             content = self._extract_content(soup)
#             links = self._extract_links(soup, url)
#             images = self._extract_images(soup, url)

#             metadata = {
#                 'word_count': len(content.split()),
#                 'link_count': len(links),
#                 'image_count': len(images),
#                 'domain': urlparse(url).netloc
#             }

#             return ScrapedData(
#                 url=url,
#                 title=title,
#                 content=content[:5000],
#                 links=links[:20],
#                 images=images[:10],
#                 metadata=metadata,
#                 timestamp=datetime.now().isoformat()
#             )

#         except Exception as e:
#             return ScrapedData(
#                 url=url,
#                 title="Error",
#                 content="",
#                 links=[],
#                 images=[],
#                 metadata={'word_count': 0, 'link_count': 0, 'image_count': 0},
#                 timestamp=datetime.now().isoformat(),
#                 error=str(e)
#             )

#     def _extract_title(self, soup):
#         for selector in ['title', 'h1', '.title', '#title']:
#             element = soup.select_one(selector)
#             if element and element.get_text().strip():
#                 return element.get_text().strip()[:200]
#         return "Untitled"

#     def _extract_content(self, soup):
#         content_parts = []
#         for selector in ['article', '.content', '.post-content', 'main', 'p', '.article-body']:
#             elements = soup.select(selector)
#             for element in elements:
#                 text = element.get_text().strip()
#                 if text and len(text) > 50:
#                     content_parts.append(text)
#         return ' '.join(content_parts).strip()

#     def _extract_links(self, soup, base_url):
#         links = []
#         for link in soup.select('a[href]')[:20]:
#             href = link.get('href')
#             text = link.get_text().strip()
#             if href and text:
#                 full_url = urljoin(base_url, href)
#                 links.append({'text': text[:100], 'url': full_url})
#         return links

#     def _extract_images(self, soup, base_url):
#         images = []
#         for img in soup.select('img[src]')[:10]:
#             src = img.get('src')
#             alt = img.get('alt', '')
#             if src:
#                 full_url = urljoin(base_url, src)
#                 images.append({'alt': alt[:100], 'src': full_url})
#         return images

#     def scrape_multiple_urls(self, urls: List[str]) -> List[ScrapedData]:
#         return [self.scrape_website(url) for url in urls]


# class SummaryAgent:
#     def __init__(self, groq_api_key: str):
#         self.client = Groq(api_key=groq_api_key)

#     def generate_summary(self, data, task_config: TaskConfig) -> str:
#         try:
#             prompt = self._build_prompt(data, task_config)
#             chat_completion = self.client.chat.completions.create(
#                 messages=[
#                     {"role": "system", "content": "You are an expert research analyst."},
#                     {"role": "user", "content": prompt}
#                 ],
#                 model="llama3-8b-8192",
#                 max_tokens=1500,
#                 temperature=0.7
#             )
#             return chat_completion.choices[0].message.content
#         except Exception:
#             return self._generate_basic_summary(data)

#     def _build_prompt(self, data, task_config: TaskConfig) -> str:
#         is_list = isinstance(data, list)
#         prompt = f"Please analyze and summarize the following {'websites' if is_list else 'website'} data:\n\n"

#         if is_list:
#             for i, item in enumerate(data):
#                 if item.error:
#                     prompt += f"{i+1}. ERROR: {item.url} - {item.error}\n"
#                 else:
#                     prompt += f"{i+1}. **{item.title}** ({item.url})\n"
#                     prompt += f"Content: {item.content[:800]}...\n\n"
#         else:
#             prompt += f"**Title:** {data.title}\n**URL:** {data.url}\n**Content:** {data.content}\n\n"

#         instructions = {
#             'key_insights': 'Focus on key insights.',
#             'action_items': 'List actionable items.',
#             'trends': 'Highlight trends.',
#             'technical': 'Explain technical aspects.',
#             'summary': 'Give a general summary.'
#         }

#         prompt += instructions.get(task_config.focus, instructions['summary'])
#         prompt += f"\n\nFormat:\n1. Executive Summary\n2. Key Points\n3. Conclusions\n(Max {task_config.max_words} words, use markdown)"
#         return prompt

#     def _generate_basic_summary(self, data) -> str:
#         if isinstance(data, list):
#             valid_items = [item for item in data if not item.error]
#             return f"Analyzed {len(data)} URLs. Success: {len(valid_items)}."
#         else:
#             return f"Title: {data.title}\nURL: {data.url}\nContent:\n{data.content[:500]}..."










