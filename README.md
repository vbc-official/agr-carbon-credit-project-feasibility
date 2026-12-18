# Đánh giá khả thi dự án tạo tín chỉ carbon nông lâm nghiệp

> **Nhóm chuyên môn:** Nông nghiệp, OCOP, HTX & ESG Xanh | **Kho độc lập:** `vbc-official/agr-carbon-credit-project-feasibility` | **Giấy phép:** MIT

Hướng dẫn sàng lọc tính khả thi của dự án tạo tín chỉ carbon trong nông lâm nghiệp (trồng rừng, bảo vệ rừng, lúa giảm phát thải AWD, biochar, biogas) theo các tiêu chuẩn quốc tế (Verra VCS, Gold Standard) và khung pháp lý thị trường carbon Việt Nam.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Đánh giá khả thi dự án tạo tín chỉ carbon nông lâm nghiệp** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Chủ rừng, hợp tác xã trồng lúa diện tích lớn hoặc doanh nghiệp nông nghiệp muốn đánh giá xem dự án của mình có đủ điều kiện phát triển thành tín chỉ carbon để bán hay không.
- Cần kiểm tra 3 rào cản lớn nhất của dự án carbon: Tính bổ sung (Additionality), Quy mô diện tích tối thiểu để bù chi phí thẩm định (MRV), và Quyền sở hữu carbon.
- Chuẩn bị hồ sơ ý tưởng dự án (PIN - Project Idea Note) để tiếp cận các quỹ đầu tư hoặc đơn vị phát triển dự án carbon.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `agr-carbon-credit-project-feasibility` để thực hiện: Đánh giá khả thi dự án tạo tín chỉ carbon nông lâm nghiệp."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Đánh giá khả thi dự án tạo tín chỉ carbon nông lâm nghiệp."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Đánh giá khả thi dự án tạo tín chỉ carbon nông lâm nghiệp."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Nghị định 06/2022/NĐ-CP và các văn bản sửa đổi về tổ chức, phát triển thị trường carbon trong nước và trao đổi tín chỉ carbon quốc tế (Điều 6 Thỏa thuận Paris).
- Các tiêu chuẩn tín chỉ carbon tự nguyện quốc tế phổ biến: Verra VCS (Verified Carbon Standard - ví dụ VM0042 cho nông nghiệp, VM0047 cho trồng rừng) và Gold Standard.
- Luật Lâm nghiệp 2017 và các hướng dẫn của Bộ NN&PTNT về chuyển nhượng kết quả giảm phát thải từ rừng.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Loại hình & quy mô dự án** | Hoạt động tạo giảm phát thải/hấp thụ (trồng rừng mới, cải thiện quản lý rừng, tưới ngập khô xen kẽ AWD trên lúa, biochar), diện tích (ha) và thời gian thực hiện. |
| **Hiện trạng sử dụng đất trước dự án** | Lịch sử thảm thực vật/canh tác trong 10 năm qua (đất trống đồi trọc hay đất rừng tự nhiên) và tập quán canh tác hiện tại (Baseline). |
| **Tư cách pháp lý & quyền đất** | Quyền sử dụng đất/rừng (Sổ đỏ, quyết định giao đất), khả năng cam kết duy trì dự án dài hạn (10-30 năm với lâm nghiệp). |
| **Năng lực tài chính & MRV** | Nguồn vốn đầu tư ban đầu và khả năng thu thập dữ liệu đo đạc đồng ruộng/rừng định kỳ. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Loại hình & quy mô dự án": "<Hoạt động tạo giảm phát thải/hấp thụ (trồng rừng>",
  "Hiện trạng sử dụng đất trước dự án": "<Lịch sử thảm thực vật/canh tác trong 10 năm qua >",
  "Tư cách pháp lý & quyền đất": "<Quyền sử dụng đất/rừng (Sổ đỏ, quyết định giao đ>",
  "Năng lực tài chính & MRV": "<Nguồn vốn đầu tư ban đầu và khả năng thu thập dữ>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm tra điều kiện tiên quyết: Tính bổ sung (Additionality) và Ngày bắt đầu
  - Đánh giá xem dự án có thật sự cần doanh thu tín chỉ carbon để vượt qua rào cản tài chính/kỹ thuật hay không (nếu dự án đã có lãi cao hoặc bắt buộc phải làm theo luật thì không đạt tính bổ sung).
  - Kiểm tra thời hạn đăng ký dự án: Các tiêu chuẩn như Verra VCS/Gold Standard yêu cầu dự án phải thông báo/đăng ký trong vòng một khoảng thời gian giới hạn (thường 2-3 năm) kể từ ngày bắt đầu triển khai thực tế.

### Bước 2: Lựa chọn Phương pháp luận (Methodology) và ước tính lượng tín chỉ
  - Chọn phương pháp luận phù hợp (ví dụ: tưới khô xen kẽ AWD giảm khí CH4 trên đất lúa; trồng rừng mới AR-ACM0003 / VM0047; hoặc sản xuất Biochar).
  - Ước tính sơ bộ lượng giảm phát thải/hấp thụ hàng năm (tCO2e/ha/năm) và trừ đi phần đệm rủi ro (Buffer Pool, thường 10-20% với dự án rừng).

### Bước 3: Phân tích bài toán kinh tế (Doanh thu tín chỉ vs Chi phí phát triển & MRV)
  - Dự toán trọn gói chi phí phát triển dự án carbon (viết PDD, thuê đơn vị thẩm định VVB cho Validation và Verification, phí mở tài khoản và phát hành trên Verra/Gold Standard - thường tốn từ vài chục nghìn đến hàng trăm nghìn USD).
  - Tính ngưỡng hòa vốn diện tích: Đảm bảo tổng doanh thu tín chỉ trong 5-10 năm lớn hơn nhiều lần chi phí MRV cố định (nếu diện tích quá nhỏ, cần gom nhiều HTX thành mô hình gộp nhóm - Grouped Project).

### Bước 4: Rà soát quyền sở hữu carbon và quy định chuyển nhượng tại Việt Nam
  - Xác lập thỏa thuận chia sẻ lợi ích (Benefit Sharing Plan) rõ ràng với các hộ nông dân/chủ rừng tham gia.
  - Kiểm tra quy định pháp lý Việt Nam về việc xin phép/báo cáo Bộ TN&MT và Bộ NN&PTNT khi chuyển nhượng tín chỉ carbon ra nước ngoài (tránh xung đột với cam kết NDC quốc gia).

### Bước 5: Lập Bản ý tưởng dự án (PIN - Project Idea Note) và lộ trình triển khai
  - Tổng hợp PIN gồm mô tả dự án, đường cơ sở (Baseline), phương pháp luận dự kiến, ước tính tCO2e, cơ cấu tài chính và đánh giá tác động cộng đồng/đa dạng sinh học.
  - Đề xuất lộ trình tiếp theo: Khảo sát hiện trường -> Viết PDD -> Thẩm định (Validation) -> Giám sát & Phát hành tín chỉ.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Lượng tín chỉ ròng phát hành = `(Phát thải đường cơ sở - Phát thải dự án - Phát thải rò rỉ Leakage) x (1 - Tỷ lệ trích quỹ đệm Buffer)`.
- Ngưỡng quy mô kinh tế tham khảo: Dự án đơn lẻ thường cần tạo ra tối thiểu từ 10.000 - 20.000 tCO2e/năm trở lên mới đủ bù đắp chi phí tư vấn, thẩm định quốc tế (VVB) và phí sàn Verra/Gold Standard; quy mô nhỏ hơn nên đi theo mô hình Dự án nhóm (Grouped Project).
- Định mức giảm phát thải tham khảo: Trồng rừng gỗ lớn có thể hấp thụ ~5 - 15 tCO2e/ha/năm; Áp dụng tưới ngập khô xen kẽ (AWD) trên lúa giảm khoảng 2 - 4 tCO2e/ha/vụ.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Lầm tưởng rằng cứ có vài hecta vườn cây ăn quả hoặc rừng là có thể tự bán tín chỉ carbon lấy tiền ngay mà không biết chi phí thẩm định quốc tế rất đắt đỏ.
- [!] Triển khai dự án đã 5-7 năm rồi mới đi làm hồ sơ carbon nên bị trượt điều kiện 'Ngày bắt đầu dự án' và 'Tính bổ sung'.
- [!] Không lấy được sự đồng thuận bằng văn bản (FPIC) và cơ chế chia sẻ lợi ích minh bạch với nông dân/cộng đồng địa phương.

### Checklist đầu ra bắt buộc
- [ ] Bảng đánh giá sàng lọc 05 tiêu chí khả thi (Bổ sung, Quy mô, Dữ liệu nền, Pháp lý, Tài chính)
- [ ] Bảng ước tính sản lượng tín chỉ carbon (tCO2e) và Phân tích chi phí - lợi ích MRV
- [ ] Đề cương Bản ý tưởng dự án Carbon (PIN - Project Idea Note)
- [ ] Checklist các bước đăng ký và tuân thủ quy định thị trường carbon Việt Nam

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/agr-carbon-credit-project-feasibility.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\agr-carbon-credit-project-feasibility` (Windows) hoặc `~/.gemini/config/plugins/agr-carbon-credit-project-feasibility` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/agr-carbon-credit-project-feasibility/` vào `.agents/skills/agr-carbon-credit-project-feasibility` hoặc `.claude/skills/agr-carbon-credit-project-feasibility`.

### Cấu trúc tệp trong Repository
```text
agr-carbon-credit-project-feasibility/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/agr-carbon-credit-project-feasibility/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
