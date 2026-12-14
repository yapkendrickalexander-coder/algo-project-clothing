"""Core searching, sorting, and old-stock detection algorithms."""


def linear_search_items(items, keyword):
    """Search clothing items by partial code or name (Linear Search)."""
    key = keyword.strip().lower()
    results = []
    for item in items:
        if key in item.item_code.lower() or key in item.name.lower():
            results.append(item)
    return results


def find_item_by_code(items, item_code):
    """Find one clothing item by exact code, or return None."""
    target = item_code.strip().upper()
    for item in items:
        if item.item_code == target:
            return item
    return None


def get_sort_value(item, sort_key):
    """Return the attribute value used for sorting comparisons."""
    if sort_key == "days_in_stock":
        return item.days_in_stock
    elif sort_key == "selling_price":
        return item.calculate_selling_price()
    return item.get_stock()


def insertion_sort_items(items, sort_key="days_in_stock", descending=True):
    """Sort clothing items into a new list using Insertion Sort."""
    sorted_items = items[:]
    for i in range(1, len(sorted_items)):
        current = sorted_items[i]
        current_val = get_sort_value(current, sort_key)
        j = i - 1

        while j >= 0:
            compare_val = get_sort_value(sorted_items[j], sort_key)
            if (descending and compare_val < current_val) or (
                not descending and compare_val > current_val
            ):
                sorted_items[j + 1] = sorted_items[j]
                j -= 1
            else:
                break

        sorted_items[j + 1] = current
    return sorted_items


def detect_old_stock(items):
    """Return in-stock items eligible for discounts, sorted oldest first."""
    old_items = []
    for item in items:
        if item.get_stock() > 0 and item.calculate_discount_percent() > 0:
            old_items.append(item)
    return insertion_sort_items(old_items, "days_in_stock", descending=True)
