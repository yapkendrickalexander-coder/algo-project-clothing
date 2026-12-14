

VALID_SIZES = ("S", "M", "L", "XL", "XXL")


class ClothingItem:
    """Represent a regular adult clothing item."""

    def __init__(self, item_code, name, category, size, stock, cost_price,
                 margin_percent, days_in_stock):
        self.item_code = item_code.strip().upper()
        self.name = name.strip().title()
        self.category = category.strip().title()
        self.size = size.strip().upper()
        self._stock = max(0, int(stock))
        self._cost_price = float(cost_price)
        self.margin_percent = float(margin_percent)
        self.days_in_stock = max(0, int(days_in_stock))

    def get_stock(self):
        return self._stock

    def get_cost_price(self):
        return self._cost_price

    def update_stock(self, new_stock):
        if new_stock < 0:
            return False
        self._stock = int(new_stock)
        return True

    def update_cost_price(self, new_cost):
        if new_cost <= 0:
            return False
        self._cost_price = float(new_cost)
        return True

    def calculate_selling_price(self):
        return round(self._cost_price * (1 + self.margin_percent / 100), 2)

    def calculate_discount_percent(self):
        if self._stock <= 0:
            return 0
        if self.days_in_stock >= 180:
            return 30
        elif self.days_in_stock >= 90:
            return 15
        return 0

    def calculate_discounted_price(self):
        sell_price = self.calculate_selling_price()
        discount = self.calculate_discount_percent()
        return round(sell_price * (1 - discount / 100), 2)

    def to_dict(self):
        return {
            "type": "regular",
            "item_code": self.item_code,
            "name": self.name,
            "category": self.category,
            "size": self.size,
            "stock": self._stock,
            "cost_price": self._cost_price,
            "margin_percent": self.margin_percent,
            "days_in_stock": self.days_in_stock,
        }

    def get_summary(self):
        return (
            f"{self.item_code:<6} | {self.name:<22} | {self.category:<9} | "
            f"{self.size:<3} | Stock:{self._stock:<3} | "
            f"Cost:IDR {self._cost_price:>8,.0f} | "
            f"Sell:IDR {self.calculate_selling_price():>8,.0f} | "
            f"Days:{self.days_in_stock:<3} | Disc:{self.calculate_discount_percent():>2}%"
        )


class SeasonalClothing(ClothingItem):

    def __init__(self, item_code, name, category, size, stock, cost_price,
                 margin_percent, days_in_stock, season):
        super().__init__(item_code, name, category, size, stock, cost_price,
                         margin_percent, days_in_stock)
        self.season = season.strip().title()

    def calculate_discount_percent(self):
        if self._stock <= 0:
            return 0
        if self.days_in_stock >= 120:
            return 40
        elif self.days_in_stock >= 60:
            return 25
        return 0

    def to_dict(self):
        data = super().to_dict()
        data["type"] = "seasonal"
        data["season"] = self.season
        return data

    def get_summary(self):
        return f"{super().get_summary()} | [{self.season}]"
