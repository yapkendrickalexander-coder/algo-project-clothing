
from algorithms import (
    detect_old_stock,
    find_item_by_code,
    insertion_sort_items,
    linear_search_items,
)
from clothing import VALID_SIZES, ClothingItem, SeasonalClothing
from storage import load_inventory, save_inventory


def input_number(prompt, is_int=False, allow_zero=False):
    while True:
        try:
            value = int(input(prompt)) if is_int else float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
        else:
            if value > 0 or (allow_zero and value == 0):
                return value
            print("Number out of allowed range. Please Try again.")


def display_items(items, title):
    print(f"\n--- {title} ({len(items)} item(s)) ---")
    if not items:
        print("No items found.")
        return
    for i, item in enumerate(items, start=1):
        print(f"{i:>2}. {item.get_summary()}")


def handle_add_item(inventory):
    item_type = input("Type (1 = Regular, 2 = Seasonal): ").strip()
    if item_type not in ("1", "2"):
        print("Invalid type.")
        return

    code = input("Item Code (e.g., SH007): ").strip().upper()
    if not code or find_item_by_code(inventory, code) is not None:
        print("Code is empty or already exists.")
        return

    name = input("Clothing Name: ").strip()
    category = input("Category (Shirt / Pants / Dress / etc.): ").strip()

    while True:
        size = input(f"Size ({', '.join(VALID_SIZES)}): ").strip().upper()
        if size in VALID_SIZES:
            break
        print(f"Invalid size. Choose from: {', '.join(VALID_SIZES)}")

    stock = input_number("Stock Quantity: ", is_int=True, allow_zero=True)
    cost = input_number("Cost Price (IDR): ")
    margin = input_number("Profit Margin (%): ")
    days = input_number("Days Stored: ", is_int=True, allow_zero=True)

    if item_type == "2":
        season = input("Season Name: ").strip() or "Previous Season"
        item = SeasonalClothing(code, name, category, size, stock, cost, margin, days, season)
    else:
        item = ClothingItem(code, name, category, size, stock, cost, margin, days)

    inventory.append(item)
    save_inventory(inventory)
    print(f"Added '{item.name}' (Selling Price: IDR {item.calculate_selling_price():,.0f}).")


def handle_view_and_sort(inventory):
    if not inventory:
        print("\nInventory is empty. Please add items first (Menu 1).")
        return

    print("\nSort by: 1=Oldest Days | 2=Lowest Price | 3=Lowest Stock | 4=Default")
    choice = input("Choose (1-4): ").strip()

    if choice == "1":
        items = insertion_sort_items(inventory, "days_in_stock", descending=True)
        display_items(items, "Stock Sorted by Days Stored (Oldest First)")
    elif choice == "2":
        items = insertion_sort_items(inventory, "selling_price", descending=False)
        display_items(items, "Stock Sorted by Selling Price (Lowest First)")
    elif choice == "3":
        items = insertion_sort_items(inventory, "stock", descending=False)
        display_items(items, "Stock Sorted by Stock (Lowest First)")
    else:
        display_items(inventory, "All Clothing Stock")


def handle_search(inventory):
    keyword = input("Enter code or name keyword: ").strip()
    results = linear_search_items(inventory, keyword)
    display_items(results, f"Search Results for '{keyword}'")


def handle_update(inventory):
    code = input("Enter Item Code to update: ").strip()
    item = find_item_by_code(inventory, code)
    if item is None:
        print(f"Item '{code.upper()}' not found.")
        return

    print(f"Found: {item.get_summary()}")
    action = input("Update (1=Cost Price, 2=Stock): ").strip()

    if action == "1":
        old_sell = item.calculate_selling_price()
        new_cost = input_number("New Cost Price (IDR): ")
        if item.update_cost_price(new_cost):
            save_inventory(inventory)
            print(f"Updated! Selling Price: IDR {old_sell:,.0f} -> "
                  f"IDR {item.calculate_selling_price():,.0f}")
    elif action == "2":
        new_stock = input_number("New Stock Quantity: ", is_int=True, allow_zero=True)
        if item.update_stock(new_stock):
            save_inventory(inventory)
            print(f"Stock updated to {item.get_stock()} pcs.")
    else:
        print("Invalid option.")


def handle_detect_old_stock(inventory):
    old_items = detect_old_stock(inventory)
    print(f"\n--- Old Stock Discount Recommendations ({len(old_items)} item(s)) ---")
    if not old_items:
        print("No old items need discounting right now.")
        return

    for i, item in enumerate(old_items, start=1):
        tag = f"Seasonal ({item.season})" if isinstance(item, SeasonalClothing) else "Regular"
        print(
            f"{i:>2}. {item.item_code} | {item.name:<22} | {tag:<25} | "
            f"Stock:{item.get_stock():<3} | Days:{item.days_in_stock:<3} | "
            f"IDR {item.calculate_selling_price():>8,.0f} -> "
            f"Disc {item.calculate_discount_percent()}%: "
            f"IDR {item.calculate_discounted_price():>8,.0f}"
        )


def main():
    inventory = load_inventory()
    active = True

    while active:
        print("\n=== ADULT CLOTHING STORE INVENTORY ===")
        print("1. Add New Item")
        print("2. View & Sort Stock")
        print("3. Search Item")
        print("4. Update Cost Price / Stock")
        print("5. Detect Old Stock & Discounts")
        print("0. Save & Exit")
        choice = input("Select (0-5): ").strip()

        if choice == "1":
            handle_add_item(inventory)
        elif choice == "2":
            handle_view_and_sort(inventory)
        elif choice == "3":
            handle_search(inventory)
        elif choice == "4":
            handle_update(inventory)
        elif choice == "5":
            handle_detect_old_stock(inventory)
        elif choice == "0":
            save_inventory(inventory)
            print("Saved. Goodbye!")
            active = False
        else:
            print("Invalid Choice. Please choose 0-5.")


if __name__ == "__main__":
    main()
