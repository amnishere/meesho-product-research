
from datetime import datetime, timezone
import json
from pathlib import Path

def create_product_record():
    return {
        "product_id": "sample_001",
        "catalog_name": "Unique Bathroom Shelves",
        "category": "Bathroom Storage",
        "material": "Plastic",
        "installation": "Wall Mount",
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

if __name__ == "__main__":
    record = create_product_record()

    output_dir = Path("data")
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "research_results.json"
    output_file.write_text(
        json.dumps([record], indent=4),
        encoding="utf-8"
    )

    print(f"Research saved to {output_file}")
    
