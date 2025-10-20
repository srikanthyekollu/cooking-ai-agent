"""
Cooking AI Agent - Streamlit Web Version
Web interface for the Cooking AI Agent using Streamlit
"""

import asyncio
import os
import streamlit as st
from dotenv import load_dotenv

# Microsoft Agent Framework imports
from agent_framework import ChatAgent
from agent_framework.openai import OpenAIChatClient
from openai import AsyncOpenAI

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="🍳 Cooking AI Agent",
    page_icon="🍳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import the CookingAgent class from the console version
import sys
sys.path.append('.')
from cooking_agent import CookingAgent

class StreamlitCookingAgent:
    """Streamlit web version of the Cooking Agent"""
    
    def __init__(self):
        self.agent = None
        self.thread = None
        self.initialized = False
    
    async def initialize(self):
        """Initialize the AI agent"""
        if self.initialized:
            return True
            
        try:
            # Get GitHub token from environment or Streamlit secrets
            github_token = os.getenv("GITHUB_TOKEN") or st.secrets.get("GITHUB_TOKEN")
            if not github_token:
                st.error("GitHub token not found. Please configure GITHUB_TOKEN in environment variables or Streamlit secrets.")
                return False
                
            model_id = os.getenv("MODEL_ID", "openai/gpt-4.1-mini")
            
            # Initialize OpenAI client with GitHub models endpoint
            openai_client = AsyncOpenAI(
                base_url="https://models.github.ai/inference",
                api_key=github_token,
            )
            
            # Create chat client
            chat_client = OpenAIChatClient(
                async_client=openai_client,
                model_id=model_id
            )
            
            # Create the cooking agent instance to get tools
            cooking_agent_instance = CookingAgent()
            
            # Create the agent with tools
            self.agent = ChatAgent(
                chat_client=chat_client,
                name="CookingAssistant",
                instructions=cooking_agent_instance._get_agent_instructions(),
                tools=cooking_agent_instance._get_agent_tools(),
            )
            
            # Create a new thread for conversation
            self.thread = self.agent.get_new_thread()
            
            self.initialized = True
            return True
            
        except Exception as e:
            st.error(f"Error initializing agent: {str(e)}")
            return False

# Initialize session state
if "cooking_agent" not in st.session_state:
    st.session_state.cooking_agent = StreamlitCookingAgent()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "agent_initialized" not in st.session_state:
    st.session_state.agent_initialized = False

# Main app
def main():
    st.title("🍳 Cooking AI Agent")
    st.markdown("**Powered by GitHub Models & Microsoft Agent Framework**")
    
    # Sidebar with information
    with st.sidebar:
        st.header("🔧 Agent Info")
        if st.session_state.agent_initialized:
            st.success("✅ Agent Initialized")
            st.info("Model: GPT-4.1-mini")
            st.info("Provider: GitHub Models")
        else:
            st.warning("⚠️ Agent Not Initialized")
        
        st.header("🍳 What I Can Do")
        st.markdown("""
        • **Recipe Search** - Find recipes by ingredients, cuisine, dietary restrictions
        • **Ingredient Analysis** - Extract and categorize ingredients
        • **Smart Substitutions** - Find alternatives for allergies/dietary needs
        • **Cooking Tips** - Get techniques and advice
        • **Shopping Lists** - Organize ingredients by store section
        • **Portion Scaling** - Scale recipes up or down
        • **Nutrition Info** - Analyze nutritional content
        • **Dietary Compatibility** - Check vegan, gluten-free, etc.
        """)
        
        if st.button("🗑️ Clear Chat"):
            st.session_state.messages = []
            st.rerun()
    
    # Initialize agent if not done
    if not st.session_state.agent_initialized:
        with st.spinner("Initializing Cooking AI Agent..."):
            try:
                # Run async initialization
                if asyncio.run(st.session_state.cooking_agent.initialize()):
                    st.session_state.agent_initialized = True
                    st.success("🎉 Cooking AI Agent ready!")
                    st.rerun()
                else:
                    st.error("Failed to initialize agent. Please check your configuration.")
                    st.stop()
            except Exception as e:
                st.error(f"Initialization error: {str(e)}")
                st.stop()
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask me anything about cooking! 🍳"):
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Get AI response
        with st.chat_message("assistant"):
            with st.spinner("Cooking up a response..."):
                try:
                    # Run the agent
                    result = asyncio.run(
                        st.session_state.cooking_agent.agent.run(
                            prompt, 
                            thread=st.session_state.cooking_agent.thread
                        )
                    )
                    
                    response = result.text
                    st.markdown(response)
                    
                    # Add assistant message
                    st.session_state.messages.append({"role": "assistant", "content": response})
                    
                except Exception as e:
                    error_msg = f"Sorry, I encountered an error: {str(e)}"
                    st.error(error_msg)
                    st.session_state.messages.append({"role": "assistant", "content": error_msg})

    # Example prompts
    st.markdown("---")
    st.markdown("### 💡 Try these examples:")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔍 Find pasta recipes"):
            st.session_state.example_prompt = "Find me some quick pasta recipes"
            
    with col2:
        if st.button("🥘 Extract ingredients"):
            st.session_state.example_prompt = "Extract ingredients from this recipe: 2 cups flour, 3 eggs, 1 cup milk, salt, pepper"
            
    with col3:
        if st.button("🔄 Egg substitutes"):
            st.session_state.example_prompt = "What can I substitute for eggs in baking?"
    
    # Handle example prompts
    if hasattr(st.session_state, 'example_prompt'):
        prompt = st.session_state.example_prompt
        del st.session_state.example_prompt
        
        # Add to messages and process
        st.session_state.messages.append({"role": "user", "content": prompt})
        st.rerun()

if __name__ == "__main__":
    main()