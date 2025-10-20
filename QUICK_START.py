"""
🍳 COOKING AI AGENT - QUICK START GUIDE
=====================================

Your cooking AI agent has been successfully created! Here's how to get started:

## STEP 1: Get Your GitHub Token
1. Go to: https://github.com/settings/tokens
2. Click "Generate new token" > "Generate new token (classic)"
3. Give it a name like "Cooking AI Agent"
4. Select these scopes:
   - ✅ repo (if you want to use it for private repos)
   - ✅ read:user
   - ✅ read:org (if applicable)
5. Click "Generate token"
6. COPY the token immediately (you can't see it again!)

## STEP 2: Update Your Environment
1. Open the file: .env
2. Replace "your_github_personal_access_token_here" with your actual token
3. Save the file

## STEP 3: Run the Agent
Choose one of these methods:

### Method 1: Simple Launcher
```bash
python run_agent.py
```

### Method 2: Direct Run
```bash
python cooking_agent.py
```

### Method 3: Test First
```bash
python test_setup.py  # Verify everything works
python cooking_agent.py  # Then run the agent
```

## WHAT YOU CAN DO:

🔍 **Recipe Search**
- "Find me a quick chicken recipe"
- "What can I cook with pasta and vegetables?"
- "Show me vegetarian recipes under 30 minutes"

🥘 **Ingredient Analysis**
- "Extract ingredients from this recipe: [paste recipe text]"
- "Analyze the nutrition in chicken, broccoli, and rice"

🔄 **Smart Substitutions**
- "How do I substitute eggs for vegan baking?"
- "What can I use instead of butter?"

🛒 **Meal Planning**
- "Create a shopping list for spaghetti carbonara"
- "Scale this recipe from 4 to 8 servings"

🍳 **Cooking Tips**
- "How do I properly grill chicken?"
- "Give me tips for sautéing vegetables"

## TROUBLESHOOTING:

❌ **Import Errors?**
```bash
pip install agent-framework-azure-ai --pre --upgrade
```

❌ **GitHub Token Issues?**
- Check the token is valid and has the right permissions
- Make sure there are no extra spaces in the .env file

❌ **Connection Problems?**
- Verify your internet connection
- Try a different GitHub token

## COMMANDS WHILE RUNNING:
- `help` - Show available commands
- `clear` - Clear the screen  
- `quit` or `exit` - Close the agent

## EXAMPLE SESSION:
```
You: Find me a quick pasta recipe
Agent: [Shows Italian recipes with cooking times and ingredients]

You: Extract ingredients from this recipe: "2 cups flour, 3 eggs..."
Agent: [Organizes ingredients by category]

You: How do I substitute eggs for vegan diet?
Agent: [Provides vegan egg alternatives with measurements]
```

## TECH STACK:
- 🤖 **AI Model**: OpenAI GPT-4.1-mini via GitHub Models
- 🛠️ **Framework**: Microsoft Agent Framework
- 🎨 **UI**: Rich library for beautiful console output
- 🔧 **Tools**: 8 specialized cooking functions

Ready to cook? Run `python run_agent.py` and start chatting! 🍳👨‍🍳
"""

print(__doc__)