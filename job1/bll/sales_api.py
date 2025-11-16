from pathlib import Path
from job1.dal import local_disk, sales_api

def save_sales_to_local_disk(date: str, raw_dir: str) -> None:
    """
    Fetch sales data for given date and save to raw directory.
    """
    local_disk.prepare_directory(raw_dir)

    sales = sales_api.get_sales(date)

    file_path = Path(raw_dir) / f"sales_{date}.json"

    local_disk.save_to_disk(sales, file_path.as_posix())

    print(f"Sales data for {date} saved to {file_path}")
