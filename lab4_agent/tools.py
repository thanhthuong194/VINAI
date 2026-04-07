from langchain_core.tools import tool

# ======================================================================
# MOCK DATA - Dữ liệu giả lập hệ thống du lịch
# Lưu ý: Giá cả có logic (VD: Cuối tuần đắt hơn, hạng cao hơn đắt hơn)
# Sinh viên cần đọc hiểu data để debug test cases.
# ======================================================================    

FLIGHTS_DB = {
    ("Hà Nội", "Đà Nẵng"): [
        {"airline": "Vietnam Airlines", "departure": "06:00", "arrival": "07:20", "price": 1_450_000, "class": "economy"},
        {"airline": "Vietnam Airlines", "departure": "14:00", "arrival": "15:20", "price": 2_800_000, "class": "business"},
        {"airline": "VietJet Air", "departure": "08:30", "arrival": "09:50", "price": 890_000, "class": "economy"},
        {"airline": "Bamboo Airways", "departure": "11:00", "arrival": "12:20", "price": 1_200_000, "class": "economy"}
    ],
    ("Hà Nội", "Phú Quốc"): [
        {"airline": "Vietnam Airlines", "departure": "07:00", "arrival": "09:15", "price": 2_100_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "10:00", "arrival": "12:15", "price": 1_350_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "16:00", "arrival": "18:15", "price": 1_100_000, "class": "economy"}
    ],
    ("Hà Nội", "Hồ Chí Minh"): [
        {"airline": "Vietnam Airlines", "departure": "06:00", "arrival": "08:10", "price": 1_600_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "07:30", "arrival": "09:40", "price": 950_000, "class": "economy"},
        {"airline": "Bamboo Airways", "departure": "12:00", "arrival": "14:10", "price": 1_300_000, "class": "economy"},
        {"airline": "Vietnam Airlines", "departure": "18:00", "arrival": "20:10", "price": 3_200_000, "class": "business"}
    ],
    ("Hồ Chí Minh", "Đà Nẵng"): [
        {"airline": "Vietnam Airlines", "departure": "09:00", "arrival": "10:20", "price": 1_300_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "13:00", "arrival": "14:20", "price": 780_000, "class": "economy"}
    ],
    ("Hồ Chí Minh", "Phú Quốc"): [
        {"airline": "Vietnam Airlines", "departure": "08:00", "arrival": "09:00", "price": 1_100_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "15:00", "arrival": "16:00", "price": 650_000, "class": "economy"}
    ]
}

HOTELS_DB = {
    "Đà Nẵng": [
        {"name": "Mường Thanh Luxury", "stars": 5, "price_per_night": 1_800_000, "area": "Mỹ Khê", "rating": 4.5},
        {"name": "Sala Danang Beach", "stars": 4, "price_per_night": 1_200_000, "area": "Mỹ Khê", "rating": 4.3},
        {"name": "Fivitel Danang", "stars": 3, "price_per_night": 650_000, "area": "Sơn Trà", "rating": 4.1},
        {"name": "Memory Hotel", "stars": 2, "price_per_night": 250_000, "area": "Hải Châu", "rating": 4.6},
        {"name": "Christina's Homestay", "stars": 2, "price_per_night": 350_000, "area": "An Thượng", "rating": 4.7}
    ],
    "Phú Quốc": [
        {"name": "Vinpearl Resort", "stars": 5, "price_per_night": 3_500_000, "area": "Bãi Dài", "rating": 4.4},
        {"name": "Sol by Melina", "stars": 4, "price_per_night": 1_500_000, "area": "Bãi Trường", "rating": 4.2},
        {"name": "Lahana Resort", "stars": 3, "price_per_night": 800_000, "area": "Dương Đông", "rating": 4.0},
        {"name": "9Station Hotel", "stars": 2, "price_per_night": 200_000, "area": "Dương Đông", "rating": 4.5}
    ],
    "Hồ Chí Minh": [
        {"name": "Rex Hotel", "stars": 5, "price_per_night": 2_800_000, "area": "Quận 1", "rating": 4.3},
        {"name": "Liberty Central", "stars": 4, "price_per_night": 1_400_000, "area": "Quận 1", "rating": 4.1},
        {"name": "Cochin Zen Hotel", "stars": 3, "price_per_night": 550_000, "area": "Quận 3", "rating": 4.4},
        {"name": "The Common Room", "stars": 2, "price_per_night": 180_000, "area": "Quận 1", "rating": 4.6}
    ]
}

@tool
def search_flights(origin: str, destination: str) -> str:
    """ 
    Tìm kiếm các chuyến bay giữa hai thành phố.
    Tham số:
    - origin: Thành phố khởi hành (VD: 'Hà Nội',...)
    - destination: Thành phố đến (VD: 'Đà Nẵng',...)
    Trả về danh sách chuyến bay với hãng, giờ bay, giá vé.
    """
    try:
        flights = FLIGHTS_DB.get((origin, destination))
        reverse = False
        
        if not flights:
            flights = FLIGHTS_DB.get((destination, origin))
            reverse = True
        
        if not flights:
            return f"Không tìm thấy chuyến bay từ {origin} đến {destination}."
        
        direction = f"{destination} → {origin}" if reverse else f"{origin} → {destination}"
        result = [f"✈️ Chuyến bay {direction}:"]
        
        for f in sorted(flights, key=lambda x: x["price"]):
            price_fmt = f"{f['price']:,}".replace(",", ".")
            result.append(
                f"• {f['airline']} | {f['departure']}-{f['arrival']} | {price_fmt}đ ({f['class']})"
            )
        
        return "\n".join(result)
    except Exception as e:
        return f"Lỗi tra cứu chuyến bay: {str(e)}"

@tool
def search_hotels(city: str, max_price_per_night: int = 99999999) -> str:
    """
    Tìm kiếm khách sạn tại một thành phố, có thể lọc theo giá tối đa mỗi đêm.
    Tham số:
    - city: tên thành phố (VD: 'Đà Nẵng',...)
    - max_price_per_night: giá tối đa mỗi đêm (VND), mặc định không giới hạn
    Trả về danh sách khách sạn phù hợp với tên, số sao, giá, khu vực, rating.
    """
    try:
        hotels = HOTELS_DB.get(city)
        
        if not hotels:
            return f"Không tìm thấy thông tin khách sạn tại {city}."
        
        filtered = [h for h in hotels if h["price_per_night"] <= max_price_per_night]
        
        if not filtered:
            price_fmt = f"{max_price_per_night:,}".replace(",", ".")
            return f"Không tìm thấy khách sạn tại {city} với giá dưới {price_fmt}đ/đêm. Hãy thử tăng ngân sách."
        
        filtered.sort(key=lambda x: x["rating"], reverse=True)
        
        result = [f"🏨 Khách sạn tại {city}:"]
        for h in filtered:
            price_fmt = f"{h['price_per_night']:,}".replace(",", ".")
            stars = "⭐" * h["stars"]
            result.append(
                f"• {h['name']} {stars} | {price_fmt}đ/đêm | {h['area']} | Rating: {h['rating']}"
            )
        
        return "\n".join(result)
    except Exception as e:
        return f"Lỗi tra cứu khách sạn: {str(e)}"

@tool
def calculate_budget(total_budget: int, expenses: str) -> str:
    """
    Tính toán ngân sách còn lại sau khi trừ đi các khoản chi phí.
    Tham số:
    - total_budget: tổng ngân sách ban đầu (VND)
    - expenses: chuỗi mô tả các khoản chi, mỗi khoản cách nhau bởi dấu phẩy, định dạng 'tên_khoản: số_tiền'
    Trả về bảng chi tiết các khoản chi và số tiền còn lại.
    """
    try:
        expense_dict = {}
        for item in expenses.split(","):
            item = item.strip()
            if not item:
                continue
            if ":" not in item:
                return f"Lỗi format: '{item}' thiếu dấu ':'. Định dạng đúng: 'tên_khoản: số_tiền'"
            
            name, amount_str = item.split(":", 1)
            name = name.strip()
            amount_str = amount_str.strip().replace(".", "").replace("đ", "").replace(" ", "")
            
            try:
                amount = int(amount_str)
            except ValueError:
                return f"Lỗi format: '{amount_str}' không phải số hợp lệ."
            
            expense_dict[name] = amount
        
        total_expense = sum(expense_dict.values())
        remaining = total_budget - total_expense
        
        def fmt(n: int) -> str:
            return f"{n:,}".replace(",", ".")
        
        result = ["📊 Bảng chi phí:"]
        for name, amount in expense_dict.items():
            result.append(f"• {name}: {fmt(amount)}đ")
        
        result.append("---")
        result.append(f"Tổng chi: {fmt(total_expense)}đ")
        result.append(f"Ngân sách: {fmt(total_budget)}đ")
        
        if remaining >= 0:
            result.append(f"✅ Còn lại: {fmt(remaining)}đ")
        else:
            result.append(f"⚠️ Vượt ngân sách {fmt(abs(remaining))}đ! Cần điều chỉnh.")
        
        return "\n".join(result)
    except Exception as e:
        return f"Lỗi tính ngân sách: {str(e)}"

# Note:
# - search_flights: phải xử lý tuple key, thử tra chiều ngược lại
# - search_hotels: phải lọc + sắp xếp, không chỉ lookup
# - calculate_budget: phải parse chuỗi, xử lý format lỗi, tính toán thực sự
# - 3 tools có MỐI LIÊN HỆ: Kết quả flights -> input cho budget -> quyết định cho hotels