class SalesAnalytics:


    def __init__(self):
        self.total_sales = 0
        self.completed_sales = 0
        self.total_revenue = 0.0
        self.product_quantities = {}
        self.category_revenue = {}
        self.product_revenue = {}

    def add_sale(self, sale):
        self.total_sales += 1

        if sale.status == "completed":
            self.completed_sales += 1
            revenue = sale.quantity * sale.price
            self.total_revenue += revenue
            self.product_quantities[sale.product] = self.product_quantities.get(sale.product, 0) + sale.quantity
            self.category_revenue[sale.category] = self.category_revenue.get(sale.category, 0.0) + revenue
            self.product_revenue[sale.product] = self.product_revenue.get(sale.product, 0.0) + revenue

    def get_average_check(self):
        if self.completed_sales == 0:
            return 0.0
        return self.total_revenue / self.completed_sales


    def get_most_popular_product(self):
        if not self.product_quantities:
            return "None"
        return max(self.product_quantities, key=lambda key: self.product_quantities[key])


    def get_highest_revenue_category(self):
        if not self.category_revenue:
            return "None"
        return max(self.category_revenue, key=lambda key: self.category_revenue[key])


    def get_top_5_products(self):
        if not self.product_revenue:
            return []
        return sorted(self.product_revenue.items(), key=lambda item: item[1], reverse=True)[:5]

    def generate_report(self):

        lines = [
            "========== SALES ANALYTICS ==========",
            f"Total sales: {self.total_sales}",
            f"Total revenue: {self.total_revenue:.2f}",
            f"Average check: {self.get_average_check():.2f}",
            "",
            f"Most popular product: {self.get_most_popular_product()}",
            f"Highest revenue category: {self.get_highest_revenue_category()}",
            "",
            "Top 5 products:"
        ]
        for index, (product, revenue) in enumerate(self.get_top_5_products(), start=1):
            lines.append(f"{index}. {product} - {revenue:.2f}")
        lines.append("=====================================")
        return "\n".join(lines)