from datetime import datetime

def parse_and_inspect_date(date_str):
    try:
        return datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        print(f"ngày không hợp lệ: {date_str}")
        return None 