from storage.disk_manager import caculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date 

raw_files = [
    {"filename": "pod_ep1.mp3", "size_bytes": 4500, "duration_sec": 180, "upload_at": "2026-06-10"}, # Hợp lệ
    {"filename": "movie_trailer.mp4", "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"}, # Sai ngày (Tháng 6 chỉ có 30 ngày -> ValueError)
    {"filename": "clip_short.mp4", "size_bytes": 8200, "duration_sec": 15, "upload_at": "2026-05-15"} # Hợp lệ
]
safe_create_dir("media_vault")
for  media_file in raw_files: 
    print(f"[TỆP TIN: {media_file['filename']}]")
    disk_blocks = caculate_disk_blocks(media_file["size_bytes"])
    
    upload_date = parse_and_inspect_date(media_file["upload_at"])
    
    if(upload_date is None):
        print(f"🔴 THẤT BẠI (Lỗi: Định dạng ngày upload '{media_file["upload_at"]}' không tồn tại)")
        print()
        continue 
    extensiton = (media_file["filename"].split(".")[-1].lower())
    
    
    if extensiton == "mp3":
        media_type = "Audio"
    elif extensiton == "mp4":
        media_type = "Video"
    else:
        media_type = "Unknown"
        
    print(f"Danh lượng thực tế: {media_file["size_bytes"]}")
    print(f"Số khối phân vùng: (4KB Block) {disk_blocks} Blocks")
    print(f"Trạng thái phân loại: 🟢 HỢP LỆ (Lưu trữ vào thư mục '{media_type}')")
    print()
""" 
    PHÂN TÍCH LỖI 
    FROM DATETIME IMPORT * 
    NẾU TRONG MÃ NGUỒN CÓ MỘT BIẾN GLOBAL TÊN LÀ TIME 120 
    THÌ KHI TA THỰC HIỆN IMPORT Ở TRÊN SẼ LÀ LỖI KHI IMPORT SẼ CÓ BIẾN TRÙNG VỚI BIẾN  
    TRONG DATETIME TỪ ĐỐ DẪN ĐẾN  XUNG ĐỘT TÊN 
    
    PHẦN 2: HÀM CÓ THỂ THAY THẾ ĐƯỢC OS.MKDIR() LÀ
    OS.MAKEDIRS(): CÓ THỂ TẠO  ĐƯỢC NHIỀU CẤP  
    
    PHẦN 3: 
    Bai02/
    │
    ├── main.py
    │
    ├── media_vault/
    │
    ├── storage/
    │   ├── __init__.py
    │   ├── disk_manager.py
    │   └── io_helper.py
    │
    └── analytics/
        ├── __init__.py
        └── time_validator.py
"""