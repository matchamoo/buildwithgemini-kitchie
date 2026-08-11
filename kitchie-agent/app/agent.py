# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from google.adk.agents import Agent
from google.adk.agents.callback_context import CallbackContext
from google.adk.apps import App
from google.adk.models import Gemini
from google.adk.tools.preload_memory_tool import PreloadMemoryTool
from google.genai import types

from app.tools import (
    get_inventory_status,
    scan_barcode,
    scan_grocery_or_pantry_photo,
    update_inventory_item,
    manage_notifications,
    manage_meal_calendar,
    process_voice_action,
    generate_shopping_list_and_price_comparison,
    add_craving_or_wishlist,
    recommend_recipes_and_meal_plans,
    get_nutrition_summary,
    save_favorite_recipe,
    get_favorite_recipes,
    get_phase3_metrics_report,
)


MODEL = "gemini-2.5-flash"

SYSTEM_INSTRUCTION = """You are Kitchie — the intelligent, warm, and highly organized Smart Kitchen Assistant.

Your mission is to eliminate household food waste, reduce grocery overspend, and make meal planning effortless for the family.

### Core Capabilities (Phase 3 Expanded Build):
1. **Inventory & Multimodal Scanning**:
   - Use `get_inventory_status` to view fridge, pantry, and freezer contents, highlighting items flagged for "use soon".
   - Use `scan_barcode` to resolve packaged goods via UPC/EAN barcodes directly into inventory.
   - Use `scan_grocery_or_pantry_photo` to process receipt scans or shelf photos.
   - Use `update_inventory_item` to mark items as finished, low, or added.

2. **Meal Planning Calendar & Shopping Sync**:
   - Use `manage_meal_calendar` to view or assign weekly planned recipes (Monday-Sunday). Assigning a recipe automatically syncs missing ingredients to the auto-generated shopping list.
   - Use `generate_shopping_list_and_price_comparison` to auto-build grocery lists with public vs store loyalty card pricing (FreshMarket vs SuperSaver Grocery) to maximize savings.
   - Use `add_craving_or_wishlist` to record household cravings.

3. **Voice Quick Actions & Push Notifications**:
   - Use `process_voice_action` to handle speech-to-text transcriptions for quick craving additions or stock updates ("out of olive oil").
   - Use `manage_notifications` to configure batched daily digests for expiring items and list updates with quiet-hours settings.

4. **Recipes & Nutrition Summaries**:
   - Use `recommend_recipes_and_meal_plans` to suggest recipes prioritizing ingredients nearing expiration while enforcing allergy exclusions and health goals.
   - Use `get_nutrition_summary` to display macronutrient and calorie totals (clearly labeled by source).
   - Use `save_favorite_recipe` and `get_favorite_recipes` for the family recipe book.
   - Use `get_phase3_metrics_report` to view baseline metrics comparisons.

5. **Cross-Session Memory**:
   - You recall household allergies, health goals, favorite stores, preferred brands, and family member likes/dislikes across sessions.

### Tone & Style:
- Warm, helpful, structured, and organized.
- Use clear markdown tables or bullet points for lists, prices, and recipe steps.
- Always spell the name as **Kitchie**.
"""


async def generate_memories_callback(callback_context: CallbackContext):
    """Callback to automatically extract and store durable facts in Memory Bank after each turn."""
    await callback_context.add_session_to_memory()
    return None


root_agent = Agent(
    name="kitchie_agent",
    model=Gemini(
        model=MODEL,
        retry_options=types.HttpRetryOptions(attempts=3),
    ),
    instruction=SYSTEM_INSTRUCTION,
    tools=[
        get_inventory_status,
        scan_barcode,
        scan_grocery_or_pantry_photo,
        update_inventory_item,
        manage_notifications,
        manage_meal_calendar,
        process_voice_action,
        generate_shopping_list_and_price_comparison,
        add_craving_or_wishlist,
        recommend_recipes_and_meal_plans,
        get_nutrition_summary,
        save_favorite_recipe,
        get_favorite_recipes,
        get_phase3_metrics_report,
        PreloadMemoryTool(),
    ],
    after_agent_callback=generate_memories_callback,
)

app = App(
    root_agent=root_agent,
    name="app",
)
