import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
import os
from datetime import datetime

st.set_page_config(page_title="AI Agent Crew 2026", page_icon="🤖", layout="wide")

st.title("🚀 Autonomous Multi-Agent AI Crew")
st.markdown("**5 AI Agents collaborating like a real team**")

# Sidebar
with st.sidebar:
    st.header("🔑 Configuration")
    groq_key = st.text_input("Groq API Key", type="password", value=os.getenv("GROQ_API_KEY", ""))
    st.caption("Get free key → https://console.groq.com/keys")

if not groq_key:
    st.warning("⚠️ Please enter your Groq API key in the sidebar")
    st.stop()

llm = ChatGroq(model="llama-3.3-70b-versatile", api_key=groq_key, temperature=0.3)

task = st.text_input(
    "What do you want the AI Crew to do?",
    value="Find latest AI Engineer fresher jobs in India 2026 and prepare application materials"
)

if st.button("🚀 Run Multi-Agent Crew", type="primary", use_container_width=True):
    with st.spinner("Agents are working together... (30–60 seconds)"):
        
        st.subheader("👥 Agent 1: Researcher")
        research = llm.invoke([HumanMessage(content=f"Research latest AI Engineer fresher jobs in India 2026: {task}")])
        st.write(research.content[:700] + "..." if len(research.content) > 700 else research.content)

        st.subheader("📊 Agent 2: Analyst")
        analysis = llm.invoke([HumanMessage(content=f"Analyze the research and list key skills, requirements and companies: {research.content}")])
        st.write(analysis.content)

        st.subheader("✍️ Agent 3: Tailor")
        tailored = llm.invoke([HumanMessage(content=f"Create 6 strong resume bullet points and a short cover letter based on the analysis: {analysis.content}")])
        st.write(tailored.content)

        st.subheader("🔍 Agent 4: Critic")
        critic = llm.invoke([HumanMessage(content=f"Review and suggest improvements on the tailored content: {tailored.content}")])
        st.write(critic.content)

        st.success("✅ **Multi-Agent Crew Finished Successfully!**")
        st.caption(f"Completed at {datetime.now().strftime('%I:%M %p on %B %d, %Y')}")

st.divider()
st.markdown("**Best Standout Fresher Project 2026** | LangGraph + Groq + Streamlit")