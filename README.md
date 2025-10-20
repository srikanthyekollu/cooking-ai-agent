# Cooking AI Agent

A powerful interactive cooking assistant that leverages GitHub Models and Microsoft Agent Framework to provide intelligent cooking assistance. Available as both a console application and a web interface.

## 🌐 Live Demo

**Web Version**: [Deploy on Render](https://render.com) - See deployment instructions below

## Features

🔍 **Recipe Search & Recommendations**
- Find recipes by ingredients, cuisine, dietary restrictions
- Filter by cooking time and difficulty level
- Get detailed cooking instructions

🥘 **Ingredient Extraction & Analysis**
- Extract ingredients from recipe text
- Categorize ingredients by type (proteins, vegetables, etc.)
- Analyze nutritional content and benefits

🔄 **Smart Substitutions**
- Find ingredient substitutions for allergies, dietary needs, or availability
- Get alternatives for vegan, gluten-free, and other dietary restrictions
- Understand substitution ratios and effects

📝 **Cooking Guidance**
- Get cooking tips and techniques for different methods
- Learn proper cooking temperatures and timing
- Troubleshoot common cooking problems

🛒 **Meal Planning Tools**
- Create organized shopping lists by store section
- Scale recipes for different serving sizes
- Check dietary compatibility of ingredients

## Prerequisites

1. **GitHub Personal Access Token**
   - Go to https://github.com/settings/tokens
   - Create a new token with appropriate permissions
   - Add it to your `.env` file

2. **Python 3.8+**
   - Required for async/await support

## Quick Setup

1. **Clone or download this project**
2. **Install dependencies:**
   ```bash
   # Install the Microsoft Agent Framework (preview)
   pip install agent-framework-azure-ai --pre
   
   # Install other requirements
   pip install -r requirements.txt
   ```

3. **Configure environment:**
   - Copy `.env.example` to `.env` (if available)
   - Add your GitHub token to `.env`:
     ```
     GITHUB_TOKEN=your_github_personal_access_token_here
     ```

4. **Run the setup script:**
   ```bash
   python setup.py
   ```

5. **Start the agent:**
   ```bash
   python cooking_agent.py
   # or use the launcher
   python run_agent.py
   ```

## Usage Examples

### Recipe Search
```
You: Find me a quick vegetarian pasta recipe
Agent: [Returns categorized recipes with ingredients and instructions]
```

### Ingredient Extraction
```
You: Extract ingredients from this recipe: "2 cups flour, 3 eggs, 1 cup milk..."
Agent: [Returns organized ingredient list by category]
```

### Substitutions
```
You: How do I substitute eggs in baking for a vegan diet?
Agent: [Provides multiple vegan egg alternatives with ratios]
```

### Shopping Lists
```
You: Create a shopping list for chicken stir fry
Agent: [Returns organized list by store sections]
```

### Cooking Tips
```
You: Give me tips for grilling chicken
Agent: [Provides beginner and advanced grilling techniques]
```

## Architecture

### AI Model
- **GitHub Models**: `openai/gpt-4.1-mini`
- **Endpoint**: `https://models.github.ai/inference`
- **Benefits**: Free tier, quick setup, excellent for cooking tasks

### Framework
- **Microsoft Agent Framework**: Robust agent orchestration
- **Tools System**: 8 specialized cooking tools
- **Thread Management**: Persistent conversation context

### Key Tools
1. `search_recipes()` - Recipe discovery and filtering
2. `extract_ingredients()` - Ingredient parsing and categorization
3. `analyze_nutrition()` - Nutritional analysis
4. `suggest_substitutions()` - Ingredient alternatives
5. `create_shopping_list()` - Organized shopping lists
6. `get_cooking_tips()` - Cooking techniques and advice
7. `calculate_portions()` - Recipe scaling
8. `check_dietary_compatibility()` - Dietary restriction checking

## Configuration

### Environment Variables (.env)
```bash
# Required
GITHUB_TOKEN=your_github_personal_access_token_here

# Optional
MODEL_ID=openai/gpt-4.1-mini

# Future integrations (optional)
SPOONACULAR_API_KEY=your_api_key_here
EDAMAM_API_KEY=your_api_key_here
```

### Model Options
The app supports any GitHub Models endpoint:
- `openai/gpt-4.1-mini` (recommended) - Cost-effective, great for cooking
- `openai/gpt-4.1` - More powerful, higher cost
- `openai/gpt-4o-mini` - Multimodal capabilities
- `microsoft/phi-4` - Lightweight option

## Commands

### Interactive Commands
- `help` - Show available commands
- `clear` - Clear the screen
- `quit/exit/bye` - Exit the application

### Example Queries
- "Find recipes with chicken and vegetables"
- "What can I substitute for butter in cookies?"
- "Create a shopping list for pasta carbonara"
- "How do I properly sauté vegetables?"
- "Scale this recipe from 4 to 8 servings"
- "Is this recipe gluten-free?"

## Troubleshooting

### Installation Issues
```bash
# If agent-framework installation fails
pip install agent-framework-azure-ai --pre --upgrade

# If rich installation fails
pip install rich --upgrade
```

### Authentication Issues
- Verify your GitHub token is valid
- Check token permissions (should allow model access)
- Ensure token is properly set in `.env` file

### Import Errors
```bash
# Run the setup script
python setup.py

# Or install manually
pip install -r requirements.txt
```

## 🚀 Deployment on Render

### Quick Deploy (One-Click)
1. Fork this repository to your GitHub account
2. Go to [Render.com](https://render.com) and sign up/login
3. Click "New" → "Web Service"
4. Connect your GitHub repo: `your-username/cooking-ai-agent`
5. Configure:
   - **Build Command**: `pip install -r requirements.txt && pip install agent-framework-azure-ai --pre`
   - **Start Command**: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0 --server.headless true`
   - **Environment Variables**:
     - `GITHUB_TOKEN` = your GitHub Personal Access Token
     - `MODEL_ID` = `openai/gpt-4.1-mini`
6. Click "Create Web Service"

### Manual Deploy Steps
```bash
# 1. Push to GitHub (if not done)
git add .
git commit -m "Add web deployment files"
git push origin main

# 2. Deploy to Render
# Use the render.yaml file for automatic configuration
```

### Environment Variables for Render
```
GITHUB_TOKEN=your_github_personal_access_token_here
MODEL_ID=openai/gpt-4.1-mini
PYTHON_VERSION=3.11.0
```

### 🌐 Access Your Deployed App
After deployment, your cooking agent will be available at:
`https://your-app-name.onrender.com`

## Development

### Adding New Tools
1. Create a new method in the `CookingAgent` class
2. Add proper type annotations for parameters
3. Include the method in `_get_agent_tools()`
4. Update agent instructions if needed

### Extending Recipe Database
- Replace sample recipes with real database/API integration
- Add recipe rating and review systems
- Include user preference learning

### Future Enhancements
- Voice interface integration
- Image recognition for ingredients
- Meal planning calendar
- Nutritional tracking
- Social recipe sharing

## License

This project uses:
- Microsoft Agent Framework (MIT License)
- OpenAI API through GitHub Models
- Rich library for terminal UI

## Support

For issues and questions:
1. Check the troubleshooting section
2. Verify your GitHub token setup
3. Ensure all dependencies are installed with `--pre` flag
4. Try running `python setup.py` again

## Contributing

Contributions welcome! Areas of interest:
- Recipe database integration
- Additional cooking tools
- UI/UX improvements
- Performance optimizations
- Test coverage

---

**Happy Cooking! 🍳👨‍🍳**