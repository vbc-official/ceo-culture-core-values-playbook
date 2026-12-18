# Xây dựng Văn hóa doanh nghiệp, giá trị cốt lõi và hành vi chuẩn mực

> **Nhóm chuyên môn:** Chiến lược CEO, Quản trị & Khởi nghiệp | **Kho độc lập:** `vbc-official/ceo-culture-core-values-playbook` | **Giấy phép:** MIT

Chuyển hóa các khẩu hiệu văn hóa chung chung thành Bộ giá trị cốt lõi gắn với hành vi quan sát được (Observable Behaviors), tích hợp trực tiếp vào quy trình tuyển dụng, đánh giá, khen thưởng và sa thải nhân sự.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Xây dựng Văn hóa doanh nghiệp, giá trị cốt lõi và hành vi chuẩn mực** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Công ty có bộ giá trị cốt lõi treo tường (ví dụ: Tận tâm, Sáng tạo, Trung thực) nhưng nhân viên không nhớ và không áp dụng vào công việc.
- Khi mở rộng quy mô nhanh, văn hóa ban đầu của nhóm sáng lập bị pha loãng, xuất hiện tình trạng cục bộ, nói xấu sau lưng hoặc đổ lỗi.
- CEO muốn dùng văn hóa làm bộ lọc tự nhiên để thu hút người phù hợp và loại bỏ người lệch chuẩn.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ceo-culture-core-values-playbook` để thực hiện: Xây dựng Văn hóa doanh nghiệp, giá trị cốt lõi và hành vi chuẩn mực."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Xây dựng Văn hóa doanh nghiệp, giá trị cốt lõi và hành vi chuẩn mực."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Xây dựng Văn hóa doanh nghiệp, giá trị cốt lõi và hành vi chuẩn mực."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Khung văn hóa doanh nghiệp Edgar Schein (Artifacts - Espoused Values - Underlying Assumptions) và mô hình EOS Core Values.
- Nguyên tắc chuyển hóa Giá trị thành Hành vi cụ thể (Behaviorally Anchored Rating Scales - BARS).
- Nội quy lao động doanh nghiệp và Bộ quy tắc ứng xử (Code of Conduct) phù hợp Bộ luật Lao động 2019.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Câu chuyện & Triết lý của Nhà sáng lập** | Những phẩm chất gì đã giúp công ty vượt qua giai đoạn khó khăn và tạo nên thành công hiện tại. |
| **Chân dung nhân sự mẫu mực nhất (Culture Champions)** | 2-3 nhân sự tiêu biểu nhất trong công ty (không nhất thiết là sếp) và các hành vi cụ thể của họ. |
| **Những hành vi không thể chấp nhận (Deal-breakers)** | Các thói quen xấu đang phá hoại môi trường làm việc mà CEO muốn chấm dứt. |
| **Quy trình Nhân sự hiện tại** | Mẫu phỏng vấn tuyển dụng, mẫu đánh giá định kỳ và chính sách khen thưởng hiện hành. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Câu chuyện & Triết lý của Nhà sáng lập": "<Những phẩm chất gì đã giúp công ty vượt qua giai>",
  "Chân dung nhân sự mẫu mực nhất (Culture Champions)": "<2-3 nhân sự tiêu biểu nhất trong công ty (không >",
  "Những hành vi không thể chấp nhận (Deal-breakers)": "<Các thói quen xấu đang phá hoại môi trường làm v>",
  "Quy trình Nhân sự hiện tại": "<Mẫu phỏng vấn tuyển dụng, mẫu đánh giá định kỳ v>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Khai phá và chắt lọc 3-5 Giá trị cốt lõi thực chất
  - Phân tích đặc điểm chung của những nhân sự xuất sắc nhất (những người bạn muốn nhân bản ra toàn công ty) để tìm ra 3-5 giá trị thật, không sao chép sáo rỗng.
  - Loại bỏ các từ khóa hiển nhiên (ví dụ: 'Tuân thủ pháp luật', 'Đúng giờ' là nghĩa vụ cơ bản chứ không phải giá trị tạo bản sắc).

### Bước 2: Định nghĩa mỗi Giá trị bằng Hành vi cụ thể (Nên làm & Cấm làm)
  - Viết rõ cho mỗi giá trị: (1) Định nghĩa ngắn gọn, (2) 3-4 hành vi biểu hiện cụ thể khi làm đúng, (3) 2-3 hành vi lệch chuẩn không chấp nhận.
  - Đảm bảo mọi nhân viên đọc vào đều hiểu ngay trong tình huống thực tế (giao tiếp nội bộ, xử lý lỗi với khách hàng) thì phải hành xử thế nào.

### Bước 3: Tích hợp Giá trị cốt lõi vào Tuyển dụng và Hội nhập (Onboarding)
  - Soạn bộ 2-3 câu hỏi phỏng vấn hành vi (Behavioral Interview Questions) cho từng giá trị cốt lõi; áp dụng quyền phủ quyết (Veto) nếu ứng viên giỏi chuyên môn nhưng lệch văn hóa.
  - Đưa câu chuyện văn hóa và bài kiểm tra tình huống thực tế vào tuần hội nhập đầu tiên của nhân sự mới.

### Bước 4: Gắn Văn hóa vào Đánh giá định kỳ, Khen thưởng và Kỷ luật (People Analyzer)
  - Sử dụng công cụ People Analyzer đánh giá nhân sự theo 2 trục: Đạt Giá trị cốt lõi (GWC/Core Values) và Đạt Hiệu suất công việc (KPI/OKR).
  - Xây dựng nghi thức ghi nhận hàng tuần/tháng (Kudos/Shout-out) vinh danh đúng những hành vi sống theo giá trị cốt lõi; xử lý dứt điểm trường hợp 'ngôi sao độc hại' (năng lực cao nhưng phá vỡ văn hóa).

### Bước 5: Làm gương từ Ban lãnh đạo và Truyền thông qua câu chuyện thật
  - CEO và Ban giám đốc cam kết tuân thủ giá trị cốt lõi đầu tiên, đặc biệt khi phải đánh đổi lợi ích ngắn hạn (ví dụ: từ chối hợp đồng/khách hàng không phù hợp chuẩn mực).
  - Thu thập và kể lại các câu chuyện thực tế hàng tháng để giữ văn hóa sống động.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Giới hạn vàng: Chỉ chọn từ 3 đến 5 Giá trị cốt lõi; nhiều hơn 5 sẽ không ai nhớ nổi.
- Công thức đánh giá Nhân sự toàn diện = Hiệu suất (Performance) x Văn hóa (Core Values Fit); bất kỳ nhân sự nào vi phạm giá trị cốt lõi nghiêm trọng đều không giữ lại dù doanh số cao.
- Quy tắc 20 lần lặp lại: Một giá trị cốt lõi cần được lãnh đạo nhắc lại, khen thưởng và minh họa bằng câu chuyện thật ít nhất 20 lần trước khi thấm vào tổ chức.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Tự ngồi trong phòng kín nghĩ ra những từ ngữ hoa mỹ trên giấy rồi thuê thiết kế in lên tường mà không liên hệ với thực tế vận hành.
- [!] Dung túng cho nhân sự bán hàng giỏi hoặc sếp lâu năm vi phạm giá trị cốt lõi (Toxic High Performers), làm mất niềm tin của toàn bộ nhân viên còn lại.
- [!] Không gắn văn hóa vào quy trình phỏng vấn và đánh giá 6 tháng/năm.

### Checklist đầu ra bắt buộc
- [ ] Tài liệu Culture Playbook (3-5 Giá trị cốt lõi kèm hành vi Nên làm / Không làm).
- [ ] Bộ câu hỏi phỏng vấn đánh giá mức độ phù hợp văn hóa (Culture Fit Interview Guide).
- [ ] Bảng đánh giá nhân sự 2 trục Hiệu suất - Văn hóa (People Analyzer).
- [ ] Kế hoạch truyền thông, nghi thức vinh danh và lộ trình làm gương của Ban lãnh đạo.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ceo-culture-core-values-playbook.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ceo-culture-core-values-playbook` (Windows) hoặc `~/.gemini/config/plugins/ceo-culture-core-values-playbook` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ceo-culture-core-values-playbook/` vào `.agents/skills/ceo-culture-core-values-playbook` hoặc `.claude/skills/ceo-culture-core-values-playbook`.

### Cấu trúc tệp trong Repository
```text
ceo-culture-core-values-playbook/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ceo-culture-core-values-playbook/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
