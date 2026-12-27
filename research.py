
from datetime import datetime, timezone
import json

def create_product_record():
    product = {
        "product_id": "sample_001",
        "catalog_name": "Unique Bathroom Shelves",
        "category": "Bathroom Storage",
        "material": "Plastic",
        "installation": "Wall Mount",
        "shape": "Rectangle",
        "quantity": "Pack Of 1",
        "dispatch": "1 Day",
        "price_inr": None,
        "rating": None,
        "review_count": None,
        "daily_sales_estimate": None,
        "daily_search_estimate": None,
        "demand_growth": None,
        "source": "Meesho",
        "source_url": "https://www.meesho.com/s/p/bd1oaa",
        "collected_at": datetime.now(timezone.utc).isoformat(),
        "data_status": "PARTIAL - awaiting verification"
    }

    return product


if __name__ == "__main__":
    record = create_product_record()
    print(json.dumps(record, indent=4))
  
