class Sale:
    total_attempts = 0
    valid_sales = 0

    def __init__(self, self_id, product, category, quantity, price, status):

        Sale.total_attempts += 1

        if self_id is None or str(self_id).strip() == "":
            raise ValueError("Поле 'id' не може бути пустим")
        else:
            self.id = int(str(self_id).strip())

        if product is None or str(product).strip() == "":
            raise ValueError("Поле 'product' не може бути пустим")
        else:
            self.product = str(product).strip()

        if category is None or str(category).strip() == "":
            raise ValueError("Поле 'category' не може бути пустим")
        else:
            self.category = str(category).strip()

        if quantity is None or str(quantity).strip() == "" or isinstance(quantity, float):
            raise ValueError("Поле 'quantity' не може бути пустим")
        else:
            quantity = int(str(quantity).strip())
            if quantity <= 0:
                raise ValueError("Кількість повинна бути більше нуля")
            else:
                self.quantity = quantity

        if price is None or str(price).strip() == "":
            raise ValueError("Поле 'price' не може бути пустим")
        else:
            price = float(str(price).strip())
            if price <= 0:
                raise ValueError("Ціна повинна бути більше нуля")
            else:
                self.price = price

        if status is None or str(status).strip() == "":
            raise ValueError("Поле 'status' не може бути пустим")
        else:
            status = str(status).strip()
            if status not in ["completed", "cancelled", "pending"]:
                raise ValueError("Поле 'status' може приймати значення 'completed', 'cancelled' або 'pending'")
            else:
                self.status = status

        Sale.valid_sales += 1
