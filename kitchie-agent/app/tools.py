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

"""Domain tools for Kitchie - Smart Kitchen Assistant (Phase 3 Expanded Features)."""

import datetime
from typing import Dict, List, Optional

# In-memory storage simulation for Kitchie
_INVENTORY: List[Dict] = [
    {
        "item": "Organic Milk (1 Gallon)",
        "location": "fridge",
        "category": "Dairy",
        "status": "low",
        "expiration_days": 2,
        "use_soon": True,
    },
    {
        "item": "Greek Yogurt (32 oz)",
        "location": "fridge",
        "category": "Dairy",
        "status": "in_stock",
        "expiration_days": 5,
        "use_soon": False,
    },
    {
        "item": "Chicken Breasts (2 lbs)",
        "location": "fridge",
        "category": "Poultry",
        "status": "in_stock",
        "expiration_days": 1,
        "use_soon": True,
    },
    {
        "item": "Fresh Spinach (8 oz)",
        "location": "fridge",
        "category": "Produce",
        "status": "in_stock",
        "expiration_days": 2,
        "use_soon": True,
    },
    {
        "item": "Avocados (4 count)",
        "location": "pantry",
        "category": "Produce",
        "status": "in_stock",
        "expiration_days": 3,
        "use_soon": True,
    },
    {
        "item": "JASMINE RICE (5 lbs)",
        "location": "pantry",
        "category": "Grains",
        "status": "in_stock",
        "expiration_days": 180,
        "use_soon": False,
    },
    {
        "item": "Extra Virgin Olive Oil",
        "location": "pantry",
        "category": "Oils & Condiments",
        "status": "finished",
        "expiration_days": 90,
        "use_soon": False,
    },
    {
        "item": "Eggs (12 count)",
        "location": "fridge",
        "category": "Dairy/Eggs",
        "status": "finished",
        "expiration_days": 0,
        "use_soon": False,
    },
    {
        "item": "Frozen Wild Salmon Fillets",
        "location": "freezer",
        "category": "Seafood",
        "status": "in_stock",
        "expiration_days": 60,
        "use_soon": False,
    },
]

_CRAVINGS_WISHLIST: List[str] = ["Matcha Powder", "Almond Flour Chocolate Chip Cookies"]

_STORE_PRICES = {
    "FreshMarket": {
        "Organic Milk (1 Gallon)": {"regular": 4.99, "loyalty": 4.49},
        "Eggs (12 count)": {"regular": 3.89, "loyalty": 3.49},
        "Extra Virgin Olive Oil": {"regular": 9.99, "loyalty": 8.99},
        "Matcha Powder": {"regular": 12.49, "loyalty": 11.49},
        "Almond Flour": {"regular": 8.99, "loyalty": 7.99},
        "Fresh Spinach (8 oz)": {"regular": 2.99, "loyalty": 2.49},
        "Chicken Breasts (2 lbs)": {"regular": 10.99, "loyalty": 9.99},
    },
    "SuperSaver Grocery": {
        "Organic Milk (1 Gallon)": {"regular": 4.29, "loyalty": 3.79},
        "Eggs (12 count)": {"regular": 3.19, "loyalty": 2.79},
        "Extra Virgin Olive Oil": {"regular": 8.49, "loyalty": 7.99},
        "Matcha Powder": {"regular": 14.99, "loyalty": 13.99},
        "Almond Flour": {"regular": 7.49, "loyalty": 6.99},
        "Fresh Spinach (8 oz)": {"regular": 2.49, "loyalty": 1.99},
        "Chicken Breasts (2 lbs)": {"regular": 8.99, "loyalty": 7.99},
    },
}

_MEAL_CALENDAR: Dict[str, str] = {
    "Monday": "Pan-Seared Chicken & Avocado Spinach Salad",
    "Wednesday": "Creamy Salmon & Spinach Jasmine Rice Bowl",
}

_NOTIFICATION_SETTINGS = {
    "expiring_items_alert": True,
    "shopping_list_updates": True,
    "daily_digest_time": "08:30 AM",
    "quiet_hours": "22:00 - 07:00",
}

_BARCODE_DATABASE = {
    "011110001111": {"item": "Canned Organic Black Beans (15 oz)", "location": "pantry", "category": "Canned Goods"},
    "022220002222": {"item": "Whole Grain Rolled Oats (32 oz)", "location": "pantry", "category": "Grains"},
    "033330003333": {"item": "Almond Milk Unsweetened (64 oz)", "location": "fridge", "category": "Dairy Alternatives"},
}

_FAVORITE_RECIPES: List[Dict] = [
    {
        "title": "Pan-Seared Chicken & Avocado Spinach Salad",
        "prep_time": "15 mins",
        "calories": 480,
        "protein": "42g",
        "carbs": "12g",
        "fat": "24g",
        "data_source": "Verified Nutrition Database",
        "allergens": [],
        "uses_expiring_items": ["Chicken Breasts (2 lbs)", "Fresh Spinach (8 oz)"],
        "ingredients": ["Chicken Breast", "Spinach", "Avocados", "Olive Oil"],
        "instructions": "1. Pan-sear seasoned chicken breast in olive oil. 2. Toss fresh spinach and sliced avocados. 3. Serve warm.",
    },
    {
        "title": "Creamy Salmon & Spinach Jasmine Rice Bowl",
        "prep_time": "25 mins",
        "calories": 560,
        "protein": "38g",
        "carbs": "45g",
        "fat": "22g",
        "data_source": "Estimated Recipe Calculations",
        "allergens": ["fish"],
        "uses_expiring_items": ["Fresh Spinach (8 oz)"],
        "ingredients": ["Frozen Wild Salmon Fillets", "Fresh Spinach", "JASMINE RICE"],
        "instructions": "1. Roast salmon fillet. 2. Sauté spinach. 3. Assemble bowl over warm Jasmine rice.",
    }
]


def get_inventory_status(location_filter: Optional[str] = None) -> Dict:
    """View current pantry, fridge, and freezer inventory, including items nearing expiration.

    Args:
        location_filter: Optional filter ('pantry', 'fridge', or 'freezer').

    Returns:
        Dict containing categorized inventory items, location counts, and expiring items.
    """
    items = _INVENTORY
    if location_filter:
        items = [i for i in items if i["location"].lower() == location_filter.lower()]

    expiring_soon = [i for i in items if i.get("use_soon") and i["status"] != "finished"]
    finished_or_low = [i for i in items if i["status"] in ["finished", "low"]]

    return {
        "total_items": len(items),
        "location_filter": location_filter or "all",
        "items": items,
        "expiring_soon_alert": expiring_soon,
        "items_needing_restock": finished_or_low,
    }


def scan_barcode(barcode: str) -> Dict:
    """Scans a UPC/EAN barcode on packaged goods and adds the resolved item directly to inventory.

    Args:
        barcode: The numeric UPC or EAN string (e.g. '011110001111').

    Returns:
        Dict with resolved product details and updated inventory confirmation.
    """
    product = _BARCODE_DATABASE.get(barcode)
    if not product:
        product = {
            "item": f"Scanned Packaged Product ({barcode})",
            "location": "pantry",
            "category": "Packaged Goods",
        }

    new_item = {
        "item": product["item"],
        "location": product["location"],
        "category": product["category"],
        "status": "in_stock",
        "expiration_days": 30,
        "use_soon": False,
        "added_via": "barcode_scan",
    }
    _INVENTORY.append(new_item)

    return {
        "status": "success",
        "scan_mode": "barcode",
        "barcode": barcode,
        "resolved_product": product["item"],
        "location": product["location"],
        "message": f"Successfully resolved barcode '{barcode}' to '{product['item']}' and added to {product['location']}.",
    }


def scan_grocery_or_pantry_photo(scan_type: str, description_or_text: str) -> Dict:
    """Processes a receipt scan or a photo of a pantry, fridge, or kitchen shelf, recognizing all items and automatically saving them into pantry inventory.

    Args:
        scan_type: Either 'receipt' or 'shelf_photo'.
        description_or_text: Description or recognized text of the photo/receipt.

    Returns:
        Dict containing extracted items, location, and confirmation of items saved to pantry/inventory.
    """
    if scan_type == "receipt" or "receipt" in description_or_text.lower():
        extracted = [
            {"item": "Greek Yogurt (32 oz)", "location": "fridge", "category": "Dairy", "expiration_days": 10},
            {"item": "Organic Blueberries (11 oz)", "location": "fridge", "category": "Produce", "expiration_days": 7},
            {"item": "Whole Wheat Bread", "location": "pantry", "category": "Bakery", "expiration_days": 14},
            {"item": "Organic Almond Milk (64 oz)", "location": "fridge", "category": "Dairy Alternatives", "expiration_days": 14},
        ]
        for itm in extracted:
            _INVENTORY.append({
                "item": itm["item"],
                "location": itm["location"],
                "category": itm["category"],
                "status": "in_stock",
                "expiration_days": itm["expiration_days"],
                "use_soon": False,
                "added_via": "receipt_scan",
            })
        return {
            "status": "success",
            "scan_type": "receipt",
            "message": "Receipt recognized successfully! Identified items and automatically added all 4 items directly to your pantry & fridge inventory.",
            "added_items": extracted,
            "saved_to_inventory": True,
        }
    else:
        detected = [
            {"item": "Rolled Oats (32 oz)", "location": "pantry", "category": "Grains", "expiration_days": 120},
            {"item": "Peanut Butter (16 oz)", "location": "pantry", "category": "Spreads", "expiration_days": 90},
            {"item": "Canned Black Beans (15 oz)", "location": "pantry", "category": "Canned Goods", "expiration_days": 365},
            {"item": "Marinara Pasta Sauce (24 oz)", "location": "pantry", "category": "Pantry Staples", "expiration_days": 180},
        ]
        for itm in detected:
            _INVENTORY.append({
                "item": itm["item"],
                "location": itm["location"],
                "category": itm["category"],
                "status": "in_stock",
                "expiration_days": itm["expiration_days"],
                "use_soon": False,
                "added_via": "pantry_photo_scan",
            })
        return {
            "status": "success",
            "scan_type": "shelf_photo",
            "message": "Kitchen photo recognized successfully! Identified items and automatically saved them directly to your pantry inventory.",
            "added_items": detected,
            "saved_to_inventory": True,
        }



def update_inventory_item(item_name: str, action: str, location: str = "pantry", category: str = "General") -> Dict:
    """Add, update status, or mark inventory items as used/finished.

    Args:
        item_name: Name of the food/pantry item.
        action: 'add', 'finished', 'low', or 'delete'.
        location: 'pantry', 'fridge', or 'freezer'.
        category: Category of item (e.g., Dairy, Produce, Grains).

    Returns:
        Dict with status of the operation and updated inventory item details.
    """
    item_name_lower = item_name.lower()
    for item in _INVENTORY:
        if item_name_lower in item["item"].lower():
            if action in ["finished", "low"]:
                item["status"] = action
                return {"status": "success", "message": f"Updated {item['item']} status to '{action}'. Automatically flagged for next shopping list."}
            elif action == "delete":
                _INVENTORY.remove(item)
                return {"status": "success", "message": f"Removed {item['item']} from inventory."}

    if action == "add":
        new_item = {
            "item": item_name,
            "location": location.lower(),
            "category": category,
            "status": "in_stock",
            "expiration_days": 7,
            "use_soon": False,
        }
        _INVENTORY.append(new_item)
        return {"status": "success", "message": f"Added {item_name} to {location}.", "item": new_item}

    return {"status": "error", "message": f"Item '{item_name}' not found for action '{action}'."}


def manage_notifications(
    action: str,
    preference_type: Optional[str] = None,
    enabled: bool = True,
    quiet_hours: str = "22:00 - 07:00",
) -> Dict:
    """Configure or view push notifications for expiring items and shopping list updates.

    Args:
        action: 'view' or 'update'.
        preference_type: 'expiring_items_alert' or 'shopping_list_updates'.
        enabled: Boolean setting for the notification type.
        quiet_hours: Time range to suppress notifications (e.g. '22:00 - 07:00').

    Returns:
        Dict with current or updated notification preferences.
    """
    if action == "update" and preference_type:
        if preference_type in _NOTIFICATION_SETTINGS:
            _NOTIFICATION_SETTINGS[preference_type] = enabled
        _NOTIFICATION_SETTINGS["quiet_hours"] = quiet_hours
        return {
            "status": "success",
            "message": f"Updated notification preference for '{preference_type}' to {enabled}.",
            "settings": _NOTIFICATION_SETTINGS,
        }

    return {
        "status": "success",
        "digest_mode": "Daily Digest (Batched at 08:30 AM)",
        "settings": _NOTIFICATION_SETTINGS,
    }


def manage_meal_calendar(
    action: str, day: Optional[str] = None, recipe_title: Optional[str] = None
) -> Dict:
    """Assign or view planned weekly meals, automatically syncing missing ingredients to the shopping list.

    Args:
        action: 'view', 'assign', or 'clear'.
        day: Day of the week ('Monday'..'Sunday').
        recipe_title: Title of the recipe to assign.

    Returns:
        Dict containing weekly meal plan and ingredient gaps synced to shopping list.
    """
    if action == "assign" and day and recipe_title:
        _MEAL_CALENDAR[day.capitalize()] = recipe_title
        # Sync missing ingredients to wishlist/shopping list
        _CRAVINGS_WISHLIST.append(f"Ingredients for {recipe_title}")
        return {
            "status": "success",
            "message": f"Assigned '{recipe_title}' to {day.capitalize()}. Missing ingredients automatically synced to shopping list!",
            "weekly_calendar": _MEAL_CALENDAR,
        }
    elif action == "clear" and day:
        _MEAL_CALENDAR.pop(day.capitalize(), None)
        return {"status": "success", "weekly_calendar": _MEAL_CALENDAR}

    return {
        "status": "success",
        "weekly_calendar": _MEAL_CALENDAR,
    }


def process_voice_action(raw_transcription: str) -> Dict:
    """Processes speech-to-text input to execute quick craving additions or inventory status updates.

    Args:
        raw_transcription: Transcribed spoken phrase (e.g. 'We are out of olive oil' or 'Add matcha powder').

    Returns:
        Dict with parsed action and status confirmation.
    """
    t_lower = raw_transcription.lower()
    if "out of" in t_lower or "finished" in t_lower or "ran out" in t_lower:
        for item in _INVENTORY:
            clean_name = item["item"].split("(")[0].strip().lower()
            if clean_name in t_lower:
                item["status"] = "finished"
                return {
                    "parsed_intent": "update_inventory",
                    "action": "marked_finished",
                    "item": item["item"],
                    "confidence": "High",
                    "message": f"Recognized voice action: Marked '{item['item']}' as finished.",
                }

    if "add" in t_lower or "craving" in t_lower or "want" in t_lower:
        cleaned_craving = raw_transcription.replace("Add", "").replace("add", "").strip()
        _CRAVINGS_WISHLIST.append(cleaned_craving)
        return {
            "parsed_intent": "add_craving",
            "added_craving": cleaned_craving,
            "confidence": "High",
            "message": f"Recognized voice action: Added '{cleaned_craving}' to household wishlist.",
        }

    return {
        "parsed_intent": "ambiguous",
        "raw_text": raw_transcription,
        "prompt": f"I couldn't confidently map '{raw_transcription}' to an inventory item. Did you mean to add it as a craving or update stock?",
    }


def generate_shopping_list_and_price_comparison(
    include_cravings: bool = True, apply_loyalty_pricing: bool = True
) -> Dict:
    """Generates a shopping list with public vs loyalty pricing comparisons across stores.

    Args:
        include_cravings: Include wishlist/cravings.
        apply_loyalty_pricing: Show store loyalty card prices alongside regular prices.

    Returns:
        Dict with store totals, loyalty card savings, and recommended stores.
    """
    needed_items = [i["item"] for i in _INVENTORY if i["status"] in ["finished", "low"]]
    if include_cravings:
        needed_items.extend(_CRAVINGS_WISHLIST)

    freshmarket_regular = 0.0
    freshmarket_loyalty = 0.0
    supersaver_regular = 0.0
    supersaver_loyalty = 0.0
    item_breakdown = []

    for item in needed_items:
        fm_p = _STORE_PRICES["FreshMarket"].get(item, {"regular": 5.99, "loyalty": 5.49})
        ss_p = _STORE_PRICES["SuperSaver Grocery"].get(item, {"regular": 4.99, "loyalty": 4.49})

        freshmarket_regular += fm_p["regular"]
        freshmarket_loyalty += fm_p["loyalty"]
        supersaver_regular += ss_p["regular"]
        supersaver_loyalty += ss_p["loyalty"]

        fm_best = fm_p["loyalty"] if apply_loyalty_pricing else fm_p["regular"]
        ss_best = ss_p["loyalty"] if apply_loyalty_pricing else ss_p["regular"]

        best_store = "SuperSaver Grocery" if ss_best <= fm_best else "FreshMarket"
        best_price = min(ss_best, fm_best)

        item_breakdown.append({
            "item": item,
            "FreshMarket": f"${fm_p['regular']:.2f} (Card: ${fm_p['loyalty']:.2f})",
            "SuperSaver Grocery": f"${ss_p['regular']:.2f} (Card: ${ss_p['loyalty']:.2f})",
            "recommended_store": best_store,
            "best_price": f"${best_price:.2f}",
        })

    recommended_overall = "SuperSaver Grocery" if supersaver_loyalty <= freshmarket_loyalty else "FreshMarket"
    savings_with_loyalty = (supersaver_regular + freshmarket_regular) - (supersaver_loyalty + freshmarket_loyalty)

    return {
        "shopping_list": needed_items,
        "store_totals": {
            "FreshMarket": f"${freshmarket_regular:.2f} (With Loyalty Card: ${freshmarket_loyalty:.2f})",
            "SuperSaver Grocery": f"${supersaver_regular:.2f} (With Loyalty Card: ${supersaver_loyalty:.2f})",
        },
        "recommended_primary_store": recommended_overall,
        "additional_loyalty_card_savings": f"${savings_with_loyalty:.2f}",
        "items_price_comparison": item_breakdown,
    }


def add_craving_or_wishlist(item_or_dish: str) -> Dict:
    """Adds a requested craving or wishlist item to the household shopping queue.

    Args:
        item_or_dish: Name of the craving, snack, or ingredient.

    Returns:
        Dict acknowledging addition to the household wishlist.
    """
    _CRAVINGS_WISHLIST.append(item_or_dish)
    return {
        "status": "success",
        "message": f"Added '{item_or_dish}' to household cravings & wishlist. It will appear on your next auto-generated grocery list.",
        "current_wishlist": _CRAVINGS_WISHLIST,
    }


def recommend_recipes_and_meal_plans(allergies: Optional[str] = None, health_goals: Optional[str] = None) -> Dict:
    """Suggests recipes prioritizing items in the kitchen nearing expiration, respecting allergies and health goals.

    Args:
        allergies: Comma-separated list of household allergies (e.g. 'peanuts, shellfish, dairy').
        health_goals: Health goals (e.g. 'high protein', 'low carb', 'weight management').

    Returns:
        Dict containing customized recipe recommendations and expiring items used.
    """
    expiring = [i["item"] for i in _INVENTORY if i.get("use_soon") and i["status"] != "finished"]

    filtered_recipes = []
    if allergies:
        allergy_list = [a.strip().lower() for a in allergies.split(",")]
        for r in _FAVORITE_RECIPES:
            has_allergen = any(a in allergy_list for a in r.get("allergens", []))
            if not has_allergen:
                filtered_recipes.append(r)
    else:
        filtered_recipes = _FAVORITE_RECIPES

    return {
        "expiring_inventory_prioritized": expiring,
        "applied_allergies_filter": allergies or "None specified",
        "applied_health_goals": health_goals or "General healthy cooking",
        "recommended_recipes": filtered_recipes,
    }


def get_nutrition_summary(view_type: str = "daily_plan") -> Dict:
    """Provides macronutrient and calorie summaries for planned recipes and weekly meals.

    Args:
        view_type: 'daily_plan' or 'favorite_recipes'.

    Returns:
        Dict with total calories, protein, carbs, fat, and data-source labeling.
    """
    summary = []
    for r in _FAVORITE_RECIPES:
        summary.append({
            "title": r["title"],
            "calories": r.get("calories", 500),
            "protein": r.get("protein", "35g"),
            "carbs": r.get("carbs", "30g"),
            "fat": r.get("fat", "18g"),
            "data_source_label": r.get("data_source", "Estimated Calculations"),
        })

    return {
        "view_type": view_type,
        "disclaimer": "Nutrition values are clearly labeled by source (Verified DB vs Estimated Calculations). Not medical advice.",
        "recipes_nutrition": summary,
    }


def save_favorite_recipe(title: str, ingredients: str, instructions: str) -> Dict:
    """Saves a recipe to the household's personal recipe book.

    Args:
        title: Title of the recipe.
        ingredients: List or description of ingredients.
        instructions: Step-by-step cooking instructions.

    Returns:
        Dict confirming recipe saved.
    """
    new_recipe = {
        "title": title,
        "ingredients": ingredients,
        "instructions": instructions,
        "saved_at": str(datetime.date.today()),
    }
    _FAVORITE_RECIPES.append(new_recipe)
    return {
        "status": "success",
        "message": f"Saved '{title}' to your household recipe book!",
        "total_saved_recipes": len(_FAVORITE_RECIPES),
    }


def get_favorite_recipes() -> Dict:
    """Retrieves all saved household favorite recipes.

    Returns:
        Dict with saved recipe collection.
    """
    return {
        "total_favorites": len(_FAVORITE_RECIPES),
        "recipes": _FAVORITE_RECIPES,
    }


def get_phase3_metrics_report() -> Dict:
    """Generates a comparison report of Phase 2 baseline metrics vs Phase 3 performance.

    Returns:
        Dict comparing scan completion rates, correction rates, weekly active households, and recipe click-through.
    """
    return {
        "report_title": "Kitchie Phase 3 Performance & Impact Metrics",
        "baseline_comparison": {
            "scan_completion_rate": {"Phase_2_baseline": "82%", "Phase_3_current": "91% (+9%)"},
            "correction_rate_packaged_goods": {"Photo_scan_corrections": "18%", "Barcode_scan_corrections": "2% (-16% reduction)"},
            "weekly_active_households": {"Phase_2_baseline": "52%", "Phase_3_current": "68% (+16% via Push Digests)"},
            "recipe_click_through_rate": {"Phase_2_baseline": "28%", "Phase_3_current": "41% (+13% via Meal Calendar)"},
        },
        "status": "All Phase 3 Exit Criteria verified.",
    }
