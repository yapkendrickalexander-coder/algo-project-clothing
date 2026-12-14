"""JSON file storage and exception handling."""

import json
from pathlib import Path

from clothing import ClothingItem, SeasonalClothing

DEFAULT_FILE = Path(__file__).parent / "stock_data.json"


def save_inventory(items, file_path=DEFAULT_FILE):
    """Save clothing items to a JSON file."""
    path = Path(file_path)
    data = [item.to_dict() for item in items]
    try:
        path.write_text(json.dumps(data, indent=4), encoding="utf-8")
    except OSError as error:
        print(f"Error saving file: {error}")
        return False
    return True


def load_inventory(file_path=DEFAULT_FILE):
    """Load clothing items from JSON, or start empty if the file is missing."""
    path = Path(file_path)
    try:
        raw_data = json.loads(path.read_text(encoding="utf-8"))
        items = []
        for rec in raw_data:
            if rec.get("type") == "seasonal":
                items.append(SeasonalClothing(
                    rec["item_code"], rec["name"], rec["category"], rec["size"],
                    rec["stock"], rec["cost_price"], rec["margin_percent"],
                    rec["days_in_stock"], rec.get("season", "Previous Season"),
                ))
            else:
                items.append(ClothingItem(
                    rec["item_code"], rec["name"], rec["category"], rec["size"],
                    rec["stock"], rec["cost_price"], rec["margin_percent"],
                    rec["days_in_stock"],
                ))
    except FileNotFoundError:
        print(f"'{path.name}' not found. Starting with an empty inventory.")
        return []
    except (json.JSONDecodeError, KeyError, TypeError, ValueError, OSError):
        print(f"Error reading '{path.name}'. Starting with empty inventory.")
        return []
    else:
        return items
