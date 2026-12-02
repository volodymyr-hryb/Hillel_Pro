from data_processing_engine.generators import read_sales
from data_processing_engine.models.sale import Sale
from data_processing_engine.services.analytics import SalesAnalytics

def main():
    analytics = SalesAnalytics()
    for batch in read_sales("data_processing_engine/data/sales.csv"):
        for row in batch:
            if len(row) != 6:
                Sale.total_attempts += 1
                continue
            try:
                sale = Sale(*row)
                analytics.add_sale(sale)
            except (ValueError, TypeError):
                continue

    report = analytics.generate_report()
    with open("reports/sales_report.txt", "w", encoding="utf-8") as file:
        file.write(report)

    print(report)
    print(f"\nTotal attempts: {Sale.total_attempts}")
    print(f"Valid sales: {Sale.valid_sales}")

if __name__ == "__main__":
    main()
