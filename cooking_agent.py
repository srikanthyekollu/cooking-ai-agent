"""
Cooking AI Agent - Recipe Search and Ingredient Extraction
A console-based AI agent that helps with cooking-related tasks using GitHub Models
"""

import asyncio
import json
import os
import re
from typing import List, Dict, Any, Annotated
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, Confirm
from rich.markdown import Markdown

# Microsoft Agent Framework imports
from agent_framework import ChatAgent
from agent_framework.openai import OpenAIChatClient
from openai import AsyncOpenAI

# Load environment variables
load_dotenv()

# Initialize rich console for better formatting
console = Console()

class CookingAgent:
    """Main cooking AI agent class"""
    
    def __init__(self):
        self.agent = None
        self.thread = None
        self.recipe_database = []
        
    async def initialize(self):
        """Initialize the AI agent with GitHub models"""
        try:
            # Get GitHub token from environment
            github_token = os.getenv("GITHUB_TOKEN")
            if not github_token:
                console.print("[red]Error: GITHUB_TOKEN not found in .env file[/red]")
                console.print("Please add your GitHub Personal Access Token to the .env file")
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
            
            # Create the cooking agent with tools
            self.agent = ChatAgent(
                chat_client=chat_client,
                name="CookingAssistant",
                instructions=self._get_agent_instructions(),
                tools=self._get_agent_tools(),
            )
            
            # Create a new thread for conversation
            self.thread = self.agent.get_new_thread()
            
            console.print(f"[green]✓ Cooking AI Agent initialized successfully with {model_id}[/green]")
            return True
            
        except Exception as e:
            console.print(f"[red]Error initializing agent: {str(e)}[/red]")
            return False
    
    def _get_agent_instructions(self) -> str:
        """Get detailed instructions for the cooking agent"""
        return """You are a professional cooking assistant AI agent with expertise in:

1. **Recipe Search & Recommendations**: Help users find recipes based on ingredients, cuisine type, dietary restrictions, cooking time, or difficulty level.

2. **Ingredient Extraction & Analysis**: Extract ingredients from recipe text, analyze nutritional content, suggest substitutions, and create shopping lists.

3. **Cooking Guidance**: Provide step-by-step cooking instructions, tips, techniques, and troubleshooting advice.

4. **Meal Planning**: Assist with meal planning, portion calculations, and dietary considerations.

5. **Food Safety**: Provide food safety guidelines, storage tips, and expiration information.

**Communication Style**:
- Be friendly, helpful, and encouraging
- Provide clear, actionable advice
- Ask clarifying questions when needed
- Offer multiple options when possible
- Include helpful tips and variations

**Important Guidelines**:
- Always prioritize food safety
- Consider dietary restrictions and allergies
- Provide metric and imperial measurements when relevant
- Suggest ingredient substitutions for accessibility
- Encourage creativity while maintaining food safety standards

When using tools, provide context about what you're doing and why it's helpful for the user's cooking needs."""

    def _get_agent_tools(self) -> List:
        """Define tools/functions for the cooking agent"""
        return [
            self.search_recipes,
            self.extract_ingredients,
            self.analyze_nutrition,
            self.suggest_substitutions,
            self.create_shopping_list,
            self.get_cooking_tips,
            self.calculate_portions,
            self.check_dietary_compatibility
        ]
    
    # Tool Functions
    def search_recipes(
        self,
        query: Annotated[str, "Search query for recipes (ingredients, cuisine, dish name, etc.)"],
        cuisine: Annotated[str, "Cuisine type (optional): Italian, Chinese, Mexican, Indian, etc."] = "",
        dietary_restrictions: Annotated[str, "Dietary restrictions (optional): vegetarian, vegan, gluten-free, etc."] = "",
        max_cook_time: Annotated[int, "Maximum cooking time in minutes (optional)"] = 0,
    ) -> str:
        """Search for recipes based on criteria"""
        
        # Sample recipe database (in a real app, this would be a proper database or API)
        sample_recipes = [
            {
                "name": "Spaghetti Carbonara",
                "cuisine": "Italian",
                "cook_time": 20,
                "ingredients": ["spaghetti", "eggs", "bacon", "parmesan cheese", "black pepper"],
                "instructions": "1. Cook spaghetti al dente\n2. Fry bacon until crispy\n3. Whisk eggs with cheese\n4. Combine hot pasta with egg mixture\n5. Add bacon and serve",
                "dietary": [""]
            },
            {
                "name": "Vegetable Stir Fry",
                "cuisine": "Asian",
                "cook_time": 15,
                "ingredients": ["mixed vegetables", "soy sauce", "garlic", "ginger", "sesame oil", "rice"],
                "instructions": "1. Heat oil in wok\n2. Stir fry garlic and ginger\n3. Add vegetables\n4. Season with soy sauce\n5. Serve over rice",
                "dietary": ["vegetarian", "vegan"]
            },
            {
                "name": "Chicken Tacos",
                "cuisine": "Mexican",
                "cook_time": 25,
                "ingredients": ["chicken breast", "taco shells", "lettuce", "tomatoes", "cheese", "salsa"],
                "instructions": "1. Season and cook chicken\n2. Warm taco shells\n3. Shred lettuce and dice tomatoes\n4. Assemble tacos with toppings",
                "dietary": ["gluten-free option available"]
            },
            {
                "name": "Quinoa Buddha Bowl",
                "cuisine": "Healthy",
                "cook_time": 30,
                "ingredients": ["quinoa", "chickpeas", "avocado", "kale", "sweet potato", "tahini"],
                "instructions": "1. Cook quinoa\n2. Roast sweet potato and chickpeas\n3. Massage kale with olive oil\n4. Assemble bowl with tahini dressing",
                "dietary": ["vegetarian", "vegan", "gluten-free"]
            }
        ]
        
        # Filter recipes based on criteria
        filtered_recipes = []
        query_lower = query.lower()
        
        for recipe in sample_recipes:
            # Check if query matches name or ingredients
            name_match = query_lower in recipe["name"].lower()
            ingredient_match = any(query_lower in ingredient.lower() for ingredient in recipe["ingredients"])
            
            # Apply filters
            cuisine_match = not cuisine or cuisine.lower() in recipe["cuisine"].lower()
            time_match = not max_cook_time or recipe["cook_time"] <= max_cook_time
            dietary_match = not dietary_restrictions or any(dietary_restrictions.lower() in d.lower() for d in recipe["dietary"])
            
            if (name_match or ingredient_match) and cuisine_match and time_match and dietary_match:
                filtered_recipes.append(recipe)
        
        if not filtered_recipes:
            return f"No recipes found matching your criteria. Try a broader search or different ingredients."
        
        # Format results
        result = f"Found {len(filtered_recipes)} recipe(s):\n\n"
        for i, recipe in enumerate(filtered_recipes, 1):
            result += f"{i}. **{recipe['name']}** ({recipe['cuisine']})\n"
            result += f"   ⏰ Cook time: {recipe['cook_time']} minutes\n"
            result += f"   🥘 Ingredients: {', '.join(recipe['ingredients'])}\n"
            result += f"   📝 Instructions: {recipe['instructions']}\n"
            if recipe['dietary'] and recipe['dietary'][0]:
                result += f"   🌱 Dietary: {', '.join(recipe['dietary'])}\n"
            result += "\n"
        
        return result
    
    def extract_ingredients(
        self,
        recipe_text: Annotated[str, "Recipe text to extract ingredients from"]
    ) -> str:
        """Extract and categorize ingredients from recipe text"""
        
        # Simple ingredient extraction (in a real app, this would be more sophisticated)
        lines = recipe_text.split('\n')
        ingredients = []
        
        # Common ingredient keywords
        ingredient_keywords = [
            'cup', 'cups', 'tablespoon', 'tablespoons', 'teaspoon', 'teaspoons',
            'pound', 'pounds', 'ounce', 'ounces', 'gram', 'grams', 'kg', 'ml', 'liter',
            'tbsp', 'tsp', 'lb', 'oz', 'clove', 'cloves', 'bunch', 'piece', 'pieces'
        ]
        
        for line in lines:
            line = line.strip()
            # Look for lines that contain measurements or ingredient patterns
            if any(keyword in line.lower() for keyword in ingredient_keywords) or \
               re.search(r'\d+', line):  # Contains numbers
                if line and not line.startswith(('step', 'instruction', '1.', '2.', '3.')):
                    ingredients.append(line)
        
        if not ingredients:
            # Fallback: try to extract from any line that doesn't look like instructions
            for line in lines:
                line = line.strip()
                if line and len(line.split()) <= 6 and not line.startswith(('step', 'instruction')):
                    if not any(word in line.lower() for word in ['heat', 'cook', 'add', 'mix', 'stir', 'bake']):
                        ingredients.append(line)
        
        # Categorize ingredients
        categories = {
            "Proteins": [],
            "Vegetables": [],
            "Grains/Starches": [],
            "Dairy": [],
            "Spices/Seasonings": [],
            "Other": []
        }
        
        protein_keywords = ['chicken', 'beef', 'pork', 'fish', 'salmon', 'tuna', 'eggs', 'tofu', 'beans', 'lentils']
        vegetable_keywords = ['onion', 'garlic', 'tomato', 'carrot', 'potato', 'bell pepper', 'spinach', 'lettuce', 'broccoli']
        grain_keywords = ['rice', 'pasta', 'bread', 'flour', 'quinoa', 'oats', 'noodles']
        dairy_keywords = ['milk', 'cheese', 'butter', 'cream', 'yogurt']
        spice_keywords = ['salt', 'pepper', 'paprika', 'cumin', 'oregano', 'basil', 'thyme', 'garlic powder']
        
        for ingredient in ingredients:
            categorized = False
            ingredient_lower = ingredient.lower()
            
            for keyword in protein_keywords:
                if keyword in ingredient_lower:
                    categories["Proteins"].append(ingredient)
                    categorized = True
                    break
            
            if not categorized:
                for keyword in vegetable_keywords:
                    if keyword in ingredient_lower:
                        categories["Vegetables"].append(ingredient)
                        categorized = True
                        break
            
            if not categorized:
                for keyword in grain_keywords:
                    if keyword in ingredient_lower:
                        categories["Grains/Starches"].append(ingredient)
                        categorized = True
                        break
            
            if not categorized:
                for keyword in dairy_keywords:
                    if keyword in ingredient_lower:
                        categories["Dairy"].append(ingredient)
                        categorized = True
                        break
            
            if not categorized:
                for keyword in spice_keywords:
                    if keyword in ingredient_lower:
                        categories["Spices/Seasonings"].append(ingredient)
                        categorized = True
                        break
            
            if not categorized:
                categories["Other"].append(ingredient)
        
        # Format results
        result = "**Extracted Ingredients by Category:**\n\n"
        for category, items in categories.items():
            if items:
                result += f"**{category}:**\n"
                for item in items:
                    result += f"  • {item}\n"
                result += "\n"
        
        total_count = sum(len(items) for items in categories.values())
        result += f"**Total ingredients found: {total_count}**"
        
        return result
    
    def analyze_nutrition(
        self,
        ingredients: Annotated[str, "List of ingredients to analyze nutritionally"]
    ) -> str:
        """Provide basic nutritional analysis of ingredients"""
        
        # Simple nutritional categories (in a real app, this would use a nutrition API)
        nutrition_info = {
            "High Protein": ["chicken", "beef", "fish", "eggs", "tofu", "beans", "lentils", "quinoa"],
            "High Fiber": ["beans", "lentils", "broccoli", "spinach", "oats", "quinoa", "avocado"],
            "Healthy Fats": ["avocado", "olive oil", "nuts", "seeds", "salmon", "tuna"],
            "Complex Carbs": ["quinoa", "brown rice", "oats", "sweet potato", "whole wheat"],
            "Vitamins & Minerals": ["spinach", "kale", "broccoli", "bell peppers", "tomatoes", "carrots"]
        }
        
        ingredients_lower = ingredients.lower()
        found_benefits = {}
        
        for category, foods in nutrition_info.items():
            found_foods = [food for food in foods if food in ingredients_lower]
            if found_foods:
                found_benefits[category] = found_foods
        
        if not found_benefits:
            return "Unable to identify specific nutritional benefits from the provided ingredients. Consider adding more whole foods for better nutrition analysis."
        
        result = "**Nutritional Analysis:**\n\n"
        for benefit, foods in found_benefits.items():
            result += f"**{benefit}:** {', '.join(foods)}\n"
        
        result += "\n**Health Tips:**\n"
        result += "• Include a variety of colors for diverse nutrients\n"
        result += "• Balance proteins, carbs, and healthy fats\n"
        result += "• Choose whole foods over processed when possible\n"
        result += "• Consider portion sizes for balanced nutrition"
        
        return result
    
    def suggest_substitutions(
        self,
        ingredient: Annotated[str, "Ingredient to find substitutions for"],
        reason: Annotated[str, "Reason for substitution (allergy, dietary, availability, etc.)"] = ""
    ) -> str:
        """Suggest ingredient substitutions"""
        
        substitutions = {
            "eggs": {
                "vegan": ["1 flax egg (1 tbsp ground flaxseed + 3 tbsp water)", "1/4 cup applesauce", "1/4 cup mashed banana"],
                "allergy": ["aquafaba (chickpea liquid)", "commercial egg replacer", "1 tbsp vinegar + 1 tsp baking soda"],
                "general": ["yogurt", "buttermilk", "silken tofu"]
            },
            "butter": {
                "vegan": ["coconut oil", "vegan butter", "olive oil"],
                "health": ["avocado", "mashed banana", "applesauce"],
                "general": ["margarine", "vegetable oil", "ghee"]
            },
            "milk": {
                "lactose-free": ["almond milk", "oat milk", "soy milk", "coconut milk"],
                "vegan": ["plant-based milk alternatives", "cashew milk", "rice milk"],
                "general": ["evaporated milk + water", "powdered milk + water"]
            },
            "flour": {
                "gluten-free": ["almond flour", "rice flour", "coconut flour", "gluten-free flour blend"],
                "health": ["whole wheat flour", "oat flour", "quinoa flour"],
                "general": ["cake flour", "bread flour", "all-purpose flour"]
            },
            "sugar": {
                "health": ["honey", "maple syrup", "stevia", "monk fruit sweetener"],
                "natural": ["coconut sugar", "dates", "agave nectar"],
                "general": ["brown sugar", "powdered sugar", "corn syrup"]
            }
        }
        
        ingredient_lower = ingredient.lower()
        found_subs = None
        
        # Find matching ingredient
        for key in substitutions.keys():
            if key in ingredient_lower or ingredient_lower in key:
                found_subs = substitutions[key]
                break
        
        if not found_subs:
            return f"I don't have specific substitutions for '{ingredient}' in my database. Consider searching online for '{ingredient} substitutes' or asking for a more common ingredient."
        
        result = f"**Substitutions for {ingredient}:**\n\n"
        
        # If reason is specified, prioritize relevant substitutions
        if reason:
            reason_lower = reason.lower()
            if "vegan" in reason_lower and "vegan" in found_subs:
                result += f"**For vegan diet:**\n"
                for sub in found_subs["vegan"]:
                    result += f"  • {sub}\n"
                result += "\n"
            elif "allergy" in reason_lower and "allergy" in found_subs:
                result += f"**For allergies:**\n"
                for sub in found_subs["allergy"]:
                    result += f"  • {sub}\n"
                result += "\n"
            elif "health" in reason_lower and "health" in found_subs:
                result += f"**For healthier options:**\n"
                for sub in found_subs["health"]:
                    result += f"  • {sub}\n"
                result += "\n"
        
        # Show all categories
        for category, subs in found_subs.items():
            if not reason or category.lower() not in reason.lower():
                result += f"**{category.title()} alternatives:**\n"
                for sub in subs:
                    result += f"  • {sub}\n"
                result += "\n"
        
        result += "**Note:** Substitutions may affect texture, taste, or cooking time. Adjust as needed!"
        
        return result
    
    def create_shopping_list(
        self,
        ingredients: Annotated[str, "Ingredients to organize into a shopping list"]
    ) -> str:
        """Organize ingredients into a categorized shopping list"""
        
        # Parse ingredients
        ingredient_lines = [line.strip() for line in ingredients.split('\n') if line.strip()]
        
        # Shopping categories
        categories = {
            "Produce": ["tomato", "onion", "garlic", "lettuce", "spinach", "carrot", "potato", "bell pepper", "avocado", "lemon", "lime"],
            "Meat & Seafood": ["chicken", "beef", "pork", "fish", "salmon", "tuna", "shrimp"],
            "Dairy & Eggs": ["milk", "cheese", "butter", "yogurt", "eggs", "cream"],
            "Pantry & Dry Goods": ["flour", "sugar", "rice", "pasta", "beans", "lentils", "oil", "vinegar"],
            "Spices & Seasonings": ["salt", "pepper", "paprika", "cumin", "oregano", "basil", "thyme"],
            "Frozen": ["frozen vegetables", "frozen fruit", "ice cream"],
            "Bakery": ["bread", "tortillas", "bagels"],
            "Other": []
        }
        
        shopping_list = {category: [] for category in categories.keys()}
        
        for ingredient in ingredient_lines:
            ingredient_lower = ingredient.lower()
            categorized = False
            
            for category, keywords in categories.items():
                if category == "Other":
                    continue
                for keyword in keywords:
                    if keyword in ingredient_lower:
                        shopping_list[category].append(ingredient)
                        categorized = True
                        break
                if categorized:
                    break
            
            if not categorized:
                shopping_list["Other"].append(ingredient)
        
        # Format shopping list
        result = "**🛒 Shopping List by Store Section:**\n\n"
        
        for category, items in shopping_list.items():
            if items:
                result += f"**{category}:**\n"
                for item in items:
                    result += f"  ☐ {item}\n"
                result += "\n"
        
        total_items = sum(len(items) for items in shopping_list.values())
        result += f"**Total items: {total_items}**\n\n"
        result += "**Shopping Tips:**\n"
        result += "• Check your pantry before shopping\n"
        result += "• Buy produce that will be used first\n"
        result += "• Consider frozen alternatives for longer storage\n"
        result += "• Don't shop when hungry!"
        
        return result
    
    def get_cooking_tips(
        self,
        cooking_method: Annotated[str, "Cooking method or technique to get tips for"],
        difficulty: Annotated[str, "Difficulty level: beginner, intermediate, advanced"] = "beginner"
    ) -> str:
        """Provide cooking tips and techniques"""
        
        tips_database = {
            "sautéing": {
                "beginner": [
                    "Use medium-high heat and let the pan warm up first",
                    "Don't overcrowd the pan - cook in batches if needed",
                    "Keep ingredients moving with a spatula or wooden spoon",
                    "Add oil to hot pan, not cold pan"
                ],
                "advanced": [
                    "Control heat to prevent burning while developing flavor",
                    "Deglaze pan with wine or broth after sautéing",
                    "Use clarified butter for higher heat tolerance"
                ]
            },
            "roasting": {
                "beginner": [
                    "Preheat oven to ensure even cooking",
                    "Don't open oven door frequently - it lowers temperature",
                    "Use a meat thermometer for doneness",
                    "Let meat rest after roasting"
                ],
                "advanced": [
                    "Sear meat before roasting for better flavor",
                    "Use aromatics (herbs, garlic) in the roasting pan",
                    "Baste periodically for moisture and flavor"
                ]
            },
            "pasta": {
                "beginner": [
                    "Use plenty of salted water (like seawater)",
                    "Don't add oil to the water - it prevents sauce from sticking",
                    "Taste pasta 1-2 minutes before package time",
                    "Save pasta water for sauce"
                ],
                "advanced": [
                    "Finish pasta in the sauce pan for better integration",
                    "Use pasta water to adjust sauce consistency",
                    "Add cheese off heat to prevent clumping"
                ]
            }
        }
        
        method_lower = cooking_method.lower()
        found_tips = None
        method_name = ""
        
        for method, tips in tips_database.items():
            if method in method_lower or method_lower in method:
                found_tips = tips
                method_name = method
                break
        
        if not found_tips:
            return f"I don't have specific tips for '{cooking_method}' in my database. Try asking about common methods like sautéing, roasting, grilling, or baking."
        
        result = f"**🍳 Cooking Tips for {method_name.title()}:**\n\n"
        
        # Show beginner tips first
        if "beginner" in found_tips:
            result += "**Essential Tips:**\n"
            for tip in found_tips["beginner"]:
                result += f"  • {tip}\n"
            result += "\n"
        
        # Show advanced tips if requested or available
        if difficulty.lower() in ["intermediate", "advanced"] and "advanced" in found_tips:
            result += "**Advanced Techniques:**\n"
            for tip in found_tips["advanced"]:
                result += f"  • {tip}\n"
            result += "\n"
        
        result += "**General Cooking Principles:**\n"
        result += "  • Mise en place - prepare ingredients before cooking\n"
        result += "  • Taste as you go and adjust seasoning\n"
        result += "  • Don't be afraid to experiment and make mistakes\n"
        result += "  • Practice makes perfect!"
        
        return result
    
    def calculate_portions(
        self,
        recipe_servings: Annotated[int, "Original number of servings in the recipe"],
        desired_servings: Annotated[int, "Desired number of servings"],
        ingredient_amounts: Annotated[str, "List of ingredient amounts to scale"]
    ) -> str:
        """Calculate scaled ingredient amounts for different portion sizes"""
        
        if recipe_servings <= 0 or desired_servings <= 0:
            return "Please provide positive numbers for servings."
        
        scaling_factor = desired_servings / recipe_servings
        
        result = f"**Scaling recipe from {recipe_servings} to {desired_servings} servings**\n"
        result += f"**Scaling factor: {scaling_factor:.2f}x**\n\n"
        
        # Parse and scale ingredients
        ingredient_lines = [line.strip() for line in ingredient_amounts.split('\n') if line.strip()]
        
        result += "**Scaled Ingredients:**\n"
        
        for ingredient in ingredient_lines:
            # Try to find numbers in the ingredient
            numbers = re.findall(r'\d+(?:\.\d+)?(?:/\d+)?', ingredient)
            
            if numbers:
                scaled_ingredient = ingredient
                for number_str in numbers:
                    try:
                        # Handle fractions
                        if '/' in number_str:
                            parts = number_str.split('/')
                            original_value = float(parts[0]) / float(parts[1])
                        else:
                            original_value = float(number_str)
                        
                        scaled_value = original_value * scaling_factor
                        
                        # Format the scaled value nicely
                        if scaled_value == int(scaled_value):
                            scaled_str = str(int(scaled_value))
                        else:
                            scaled_str = f"{scaled_value:.2f}".rstrip('0').rstrip('.')
                        
                        scaled_ingredient = scaled_ingredient.replace(number_str, scaled_str, 1)
                        
                    except ValueError:
                        continue
                
                result += f"  • {scaled_ingredient}\n"
            else:
                result += f"  • {ingredient} (no scaling needed)\n"
        
        result += f"\n**Tips for scaling:**\n"
        result += f"  • Spices and seasonings: scale cautiously, taste and adjust\n"
        result += f"  • Baking: be precise with measurements for best results\n"
        result += f"  • Cooking time may need adjustment for larger/smaller batches\n"
        
        return result
    
    def check_dietary_compatibility(
        self,
        ingredients: Annotated[str, "List of ingredients to check"],
        dietary_restriction: Annotated[str, "Dietary restriction: vegetarian, vegan, gluten-free, dairy-free, etc."]
    ) -> str:
        """Check if ingredients are compatible with dietary restrictions"""
        
        # Dietary restriction databases
        restrictions = {
            "vegetarian": {
                "forbidden": ["chicken", "beef", "pork", "fish", "salmon", "tuna", "meat", "bacon", "ham"],
                "allowed": ["vegetables", "fruits", "dairy", "eggs", "grains", "legumes"]
            },
            "vegan": {
                "forbidden": ["chicken", "beef", "pork", "fish", "meat", "dairy", "milk", "cheese", "butter", "eggs", "honey"],
                "allowed": ["vegetables", "fruits", "grains", "legumes", "nuts", "seeds"]
            },
            "gluten-free": {
                "forbidden": ["wheat", "flour", "bread", "pasta", "barley", "rye", "oats", "beer"],
                "allowed": ["rice", "quinoa", "corn", "potatoes", "meat", "fish", "vegetables", "fruits"]
            },
            "dairy-free": {
                "forbidden": ["milk", "cheese", "butter", "cream", "yogurt", "ice cream"],
                "allowed": ["meat", "fish", "vegetables", "fruits", "grains", "legumes"]
            }
        }
        
        restriction_lower = dietary_restriction.lower()
        if restriction_lower not in restrictions:
            return f"I don't have information about '{dietary_restriction}' restrictions. Try: vegetarian, vegan, gluten-free, or dairy-free."
        
        restriction_data = restrictions[restriction_lower]
        ingredients_lower = ingredients.lower()
        
        # Check for forbidden ingredients
        forbidden_found = []
        for forbidden in restriction_data["forbidden"]:
            if forbidden in ingredients_lower:
                forbidden_found.append(forbidden)
        
        result = f"**Dietary Compatibility Check: {dietary_restriction.title()}**\n\n"
        
        if forbidden_found:
            result += f"❌ **Not compatible** - Found these restricted ingredients:\n"
            for item in forbidden_found:
                result += f"  • {item}\n"
            result += f"\n**Suggested alternatives:**\n"
            
            # Suggest alternatives based on restriction type
            if restriction_lower == "vegetarian":
                result += "  • Replace meat with: tofu, tempeh, legumes, mushrooms\n"
            elif restriction_lower == "vegan":
                result += "  • Replace meat with: tofu, tempeh, legumes, mushrooms\n"
                result += "  • Replace dairy with: plant-based alternatives\n"
                result += "  • Replace eggs with: flax eggs, aquafaba\n"
            elif restriction_lower == "gluten-free":
                result += "  • Replace wheat products with: rice, quinoa, gluten-free alternatives\n"
            elif restriction_lower == "dairy-free":
                result += "  • Replace dairy with: plant-based milk, vegan cheese, coconut cream\n"
        else:
            result += f"✅ **Compatible** - No restricted ingredients found!\n"
            result += f"This recipe appears to be {dietary_restriction.lower()}-friendly.\n"
        
        result += f"\n**Always double-check:**\n"
        result += f"  • Read all ingredient labels\n"
        result += f"  • Check for cross-contamination warnings\n"
        result += f"  • Verify processed foods are certified {dietary_restriction.lower()}\n"
        
        return result

    async def run_interactive_session(self):
        """Run the interactive console session"""
        
        # Welcome message
        console.print(Panel(
            "[bold green]🍳 Welcome to your Cooking AI Agent![/bold green]\n\n"
            "I can help you with:\n"
            "• Recipe search and recommendations\n"
            "• Ingredient extraction and analysis\n"
            "• Cooking tips and techniques\n"
            "• Dietary substitutions and compatibility\n"
            "• Meal planning and shopping lists\n\n"
            "Type 'help' for commands or just ask me anything about cooking!",
            title="Cooking Assistant",
            border_style="green"
        ))
        
        while True:
            try:
                # Get user input
                user_input = Prompt.ask("\n[bold cyan]You[/bold cyan]")
                
                if user_input.lower() in ['quit', 'exit', 'bye']:
                    console.print("[yellow]Thanks for cooking with me! Bon appétit! 👨‍🍳[/yellow]")
                    break
                
                if user_input.lower() == 'help':
                    self._show_help()
                    continue
                
                if user_input.lower() == 'clear':
                    os.system('cls' if os.name == 'nt' else 'clear')
                    continue
                
                # Show thinking indicator
                with console.status("[bold green]Cooking up a response..."):
                    # Get response from the agent
                    result = await self.agent.run(user_input, thread=self.thread)
                
                # Display agent response
                console.print(f"\n[bold green]🤖 Cooking Assistant:[/bold green]")
                console.print(Markdown(result.text))
                
            except KeyboardInterrupt:
                console.print("\n[yellow]Session interrupted. Type 'quit' to exit properly.[/yellow]")
            except Exception as e:
                console.print(f"[red]Error: {str(e)}[/red]")
    
    def _show_help(self):
        """Show help information"""
        help_table = Table(title="Cooking AI Agent Commands")
        help_table.add_column("Command", style="cyan")
        help_table.add_column("Description", style="white")
        
        help_table.add_row("help", "Show this help message")
        help_table.add_row("clear", "Clear the screen")
        help_table.add_row("quit/exit/bye", "Exit the application")
        
        console.print(help_table)
        
        console.print("\n[bold yellow]Example questions you can ask:[/bold yellow]")
        console.print("• 'Find me a quick pasta recipe'")
        console.print("• 'What can I cook with chicken and vegetables?'")
        console.print("• 'Extract ingredients from this recipe: [paste recipe]'")
        console.print("• 'How do I substitute eggs in baking?'")
        console.print("• 'Create a shopping list for chicken stir fry'")
        console.print("• 'Is this recipe vegan-friendly?'")
        console.print("• 'Give me tips for grilling chicken'")


async def main():
    """Main function to run the cooking agent"""
    
    console.print(Panel(
        "[bold blue]🍳 Cooking AI Agent[/bold blue]\n"
        "Powered by GitHub Models & Microsoft Agent Framework",
        title="Starting Up",
        border_style="blue"
    ))
    
    # Initialize the cooking agent
    cooking_agent = CookingAgent()
    
    if await cooking_agent.initialize():
        await cooking_agent.run_interactive_session()
    else:
        console.print("[red]Failed to initialize the cooking agent. Please check your configuration.[/red]")
        console.print("\n[yellow]Setup steps:[/yellow]")
        console.print("1. Get a GitHub Personal Access Token from https://github.com/settings/tokens")
        console.print("2. Add it to the .env file as GITHUB_TOKEN=your_token_here")
        console.print("3. Run: pip install agent-framework-azure-ai --pre")


if __name__ == "__main__":
    asyncio.run(main())