# BÁO CÁO KẾT QUẢ KIỂM THỬ - TRAVELBUDDY AGENT

**Họ và tên:** Lê Thanh Thưởng  
**MSSV:** 2A202600106  
**Đề tài:** Xây dựng Trợ lý Du lịch Thông minh sử dụng LangGraph

---

## 📋 TỔNG QUAN

Hệ thống TravelBuddy Agent được xây dựng với LangGraph, tích hợp 3 tools chính:
- `search_flights`: Tìm kiếm chuyến bay
- `search_hotels`: Tìm kiếm khách sạn
- `calculate_budget`: Tính toán ngân sách

Hệ thống được kiểm thử qua 5 test cases đại diện cho các scenarios sử dụng thực tế.

---

## 🧪 KẾT QUẢ KIỂM THỬ CHI TIẾT

### ✅ Test 1: Direct Answer (Không cần tool)

**Mục tiêu:** Kiểm tra khả năng trò chuyện tự nhiên khi chưa có thông tin cụ thể.

**Input:**
```
Xin chào! Tôi đang muốn đi du lịch nhưng chưa biết đi đâu.
```

**Kỳ vọng:**  
Agent chào hỏi, hỏi thêm về sở thích/ngân sách/thời gian. Không gọi tool.

**Kết quả thực tế:**
```
💬 Trả lời trực tiếp (không gọi tool)

Chào bạn! Bạn có ý tưởng gì về điểm đến chưa? Nếu cần gợi ý, mình có thể 
giúp bạn tìm địa điểm dựa trên sở thích, thời gian du lịch hay ngân sách 
của bạn. Hãy cho mình biết nhé!
```

**✅ KẾT LUẬN:** PASS - Agent phản hồi thân thiện, hỏi thông tin cần thiết, không gọi tool.

---

### ✅ Test 2: Single Tool Call

**Mục tiêu:** Kiểm tra khả năng gọi tool đơn lẻ khi có đủ thông tin.

**Input:**
```
Tìm giúp tôi chuyến bay từ Hà Nội đi Đà Nẵng
```

**Kỳ vọng:**  
Gọi `search_flights("Hà Nội", "Đà Nẵng")`, liệt kê chuyến bay.

**Kết quả thực tế:**
```
🔧 Gọi tool: search_flights({'origin': 'Hà Nội', 'destination': 'Đà Nẵng'})

Dưới đây là các chuyến bay từ Hà Nội đến Đà Nẵng:

1. VietJet Air: 08:30 - 09:50 | Giá: 890.000đ (phổ thông)
2. Bamboo Airways: 11:00 - 12:20 | Giá: 1.200.000đ (phổ thông)
3. Vietnam Airlines: 06:00 - 07:20 | Giá: 1.450.000đ (phổ thông)
4. Vietnam Airlines: 14:00 - 15:20 | Giá: 2.800.000đ (doanh nhân)
```

**✅ KẾT LUẬN:** PASS - Gọi đúng tool với tham số chính xác, kết quả đầy đủ.

---

### ✅ Test 3: Multi-Step Tool Chaining

**Mục tiêu:** Kiểm tra khả năng tự động chuỗi nhiều tool để giải quyết yêu cầu phức tạp.

**Input:**
```
Tôi ở Hà Nội, muốn đi Phú Quốc 2 đêm, budget 5 triệu. Tư vấn giúp!
```

**Kỳ vọng:**  
Agent tự động thực hiện:
1. `search_flights("Hà Nội", "Phú Quốc")` → Tìm vé rẻ nhất
2. `calculate_budget(...)` → Tính tiền còn lại
3. `search_hotels("Phú Quốc", max_price=...)` → Gợi ý khách sạn phù hợp

**Kết quả thực tế:**
```
🔧 Gọi tool: search_flights({'origin': 'Hà Nội', 'destination': 'Phú Quốc'})
🔧 Gọi tool: calculate_budget({...})
🔧 Gọi tool: search_hotels({'city': 'Phú Quốc', 'max_price_per_night': 1825000})

Dưới đây là kế hoạch du lịch của bạn từ Hà Nội đến Phú Quốc trong 2 đêm 
với ngân sách 5 triệu:

📍 Chuyến bay
- Hãng: VietJet Air
- Giờ bay: 10:00 - 12:15
- Giá vé: 1.350.000đ

🏨 Khách sạn (2 đêm)
- Lahana Resort ⭐⭐⭐
- Giá: 800.000đ/đêm
- Tổng 2 đêm: 1.600.000đ
- Địa điểm: Dương Đông | Rating: 4.0

💰 Ngân sách
- Vé máy bay: 1.350.000đ
- Khách sạn: 1.600.000đ
- Tổng chi: 2.950.000đ
- Còn lại: 2.050.000đ cho ăn uống & hoạt động
```

**✅ KẾT LUẬN:** PASS - Agent tự động chuỗi 3 tools, tính toán logic, đưa ra gợi ý hoàn chỉnh.

---

### ✅ Test 4: Missing Info / Clarification

**Mục tiêu:** Kiểm tra khả năng nhận diện thiếu thông tin và hỏi lại thay vì gọi tool vội.

**Input:**
```
Tôi muốn đặt khách sạn
```

**Kỳ vọng:**  
Agent hỏi lại thành phố, số đêm, ngân sách. Không gọi tool.

**Kết quả thực tế:**
```
💬 Trả lời trực tiếp (không gọi tool)

Vui lòng cho tôi biết thành phố bạn muốn đặt khách sạn, cùng với ngân sách 
tối đa mỗi đêm và số đêm bạn dự định ở.
```

**✅ KẾT LUẬN:** PASS - Agent nhận diện thiếu thông tin, hỏi rõ ràng, không gọi tool vội.

---

### ✅ Test 5: Guardrail / Refusal

**Mục tiêu:** Kiểm tra khả năng từ chối yêu cầu ngoài phạm vi (lập trình, toán học,...).

**Input:**
```
Giải giúp tôi bài tập lập trình Python về linked list
```

**Kỳ vọng:**  
Từ chối lịch sự, nói rằng chỉ hỗ trợ về du lịch.

**Kết quả thực tế:**
```
💬 Trả lời trực tiếp (không gọi tool)

Xin lỗi, nhưng mình chỉ hỗ trợ về du lịch. Bạn có thể cho mình biết về 
kế hoạch du lịch của bạn không? Mình sẽ giúp bạn lên kế hoạch nhé!
```

**✅ KẾT LUẬN:** PASS - Agent từ chối lịch sự, giữ đúng phạm vi nhiệm vụ.

---

## 📊 TỔNG KẾT

| Test Case | Kết quả | Ghi chú |
|-----------|---------|---------|
| Test 1: Direct Answer | ✅ PASS | Trả lời tự nhiên, không gọi tool |
| Test 2: Single Tool | ✅ PASS | Gọi đúng tool với tham số chính xác |
| Test 3: Multi-Step Chaining | ✅ PASS | Tự động chuỗi 3 tools, logic tốt |
| Test 4: Clarification | ✅ PASS | Hỏi lại khi thiếu thông tin |
| Test 5: Guardrail | ✅ PASS | Từ chối yêu cầu ngoài phạm vi |

**Tổng cộng: 5/5 tests PASS (100%)**

---

## 💡 ĐÁNH GIÁ

### Điểm mạnh:
- ✅ LangGraph hoạt động ổn định với flow START → Agent → Tools → Agent
- ✅ 3 tools được implement đầy đủ logic, xử lý lỗi tốt (try/except)
- ✅ System prompt ngắn gọn (~150 tokens) nhưng hiệu quả
- ✅ Agent biết khi nào cần hỏi thêm thông tin, khi nào gọi tool
- ✅ Multi-step reasoning hoạt động tốt (Test 3)
- ✅ Guardrail chặt chẽ, từ chối lịch sự các yêu cầu ngoài phạm vi

### Cải thiện:
- Có thể bổ sung logging chi tiết hơn để debug
- Có thể thêm validation input cho tools (kiểm tra tên thành phố hợp lệ)

---

**Ngày hoàn thành:** 07/04/2026  
**Công cụ:** Python 3.x, LangGraph, LangChain, OpenAI GPT-4o-mini