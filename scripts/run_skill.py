#!/usr/bin/env python3
"""Python runner and input validator for ceo-culture-core-values-playbook."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "493",
  "slug": "ceo-culture-core-values-playbook",
  "title": "Xây dựng Văn hóa doanh nghiệp, giá trị cốt lõi và hành vi chuẩn mực",
  "description": "Chuyển hóa các khẩu hiệu văn hóa chung chung thành Bộ giá trị cốt lõi gắn với hành vi quan sát được (Observable Behaviors), tích hợp trực tiếp vào quy trình tuyển dụng, đánh giá, khen thưởng và sa thải nhân sự.",
  "category": "Chiến lược CEO, Quản trị & Khởi nghiệp",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Câu chuyện & Triết lý của Nhà sáng lập",
      "detail": "Những phẩm chất gì đã giúp công ty vượt qua giai đoạn khó khăn và tạo nên thành công hiện tại."
    },
    {
      "field": "Chân dung nhân sự mẫu mực nhất (Culture Champions)",
      "detail": "2-3 nhân sự tiêu biểu nhất trong công ty (không nhất thiết là sếp) và các hành vi cụ thể của họ."
    },
    {
      "field": "Những hành vi không thể chấp nhận (Deal-breakers)",
      "detail": "Các thói quen xấu đang phá hoại môi trường làm việc mà CEO muốn chấm dứt."
    },
    {
      "field": "Quy trình Nhân sự hiện tại",
      "detail": "Mẫu phỏng vấn tuyển dụng, mẫu đánh giá định kỳ và chính sách khen thưởng hiện hành."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Khai phá và chắt lọc 3-5 Giá trị cốt lõi thực chất",
      "actions": [
        "Phân tích đặc điểm chung của những nhân sự xuất sắc nhất (những người bạn muốn nhân bản ra toàn công ty) để tìm ra 3-5 giá trị thật, không sao chép sáo rỗng.",
        "Loại bỏ các từ khóa hiển nhiên (ví dụ: 'Tuân thủ pháp luật', 'Đúng giờ' là nghĩa vụ cơ bản chứ không phải giá trị tạo bản sắc)."
      ]
    },
    {
      "stepTitle": "Định nghĩa mỗi Giá trị bằng Hành vi cụ thể (Nên làm & Cấm làm)",
      "actions": [
        "Viết rõ cho mỗi giá trị: (1) Định nghĩa ngắn gọn, (2) 3-4 hành vi biểu hiện cụ thể khi làm đúng, (3) 2-3 hành vi lệch chuẩn không chấp nhận.",
        "Đảm bảo mọi nhân viên đọc vào đều hiểu ngay trong tình huống thực tế (giao tiếp nội bộ, xử lý lỗi với khách hàng) thì phải hành xử thế nào."
      ]
    },
    {
      "stepTitle": "Tích hợp Giá trị cốt lõi vào Tuyển dụng và Hội nhập (Onboarding)",
      "actions": [
        "Soạn bộ 2-3 câu hỏi phỏng vấn hành vi (Behavioral Interview Questions) cho từng giá trị cốt lõi; áp dụng quyền phủ quyết (Veto) nếu ứng viên giỏi chuyên môn nhưng lệch văn hóa.",
        "Đưa câu chuyện văn hóa và bài kiểm tra tình huống thực tế vào tuần hội nhập đầu tiên của nhân sự mới."
      ]
    },
    {
      "stepTitle": "Gắn Văn hóa vào Đánh giá định kỳ, Khen thưởng và Kỷ luật (People Analyzer)",
      "actions": [
        "Sử dụng công cụ People Analyzer đánh giá nhân sự theo 2 trục: Đạt Giá trị cốt lõi (GWC/Core Values) và Đạt Hiệu suất công việc (KPI/OKR).",
        "Xây dựng nghi thức ghi nhận hàng tuần/tháng (Kudos/Shout-out) vinh danh đúng những hành vi sống theo giá trị cốt lõi; xử lý dứt điểm trường hợp 'ngôi sao độc hại' (năng lực cao nhưng phá vỡ văn hóa)."
      ]
    },
    {
      "stepTitle": "Làm gương từ Ban lãnh đạo và Truyền thông qua câu chuyện thật",
      "actions": [
        "CEO và Ban giám đốc cam kết tuân thủ giá trị cốt lõi đầu tiên, đặc biệt khi phải đánh đổi lợi ích ngắn hạn (ví dụ: từ chối hợp đồng/khách hàng không phù hợp chuẩn mực).",
        "Thu thập và kể lại các câu chuyện thực tế hàng tháng để giữ văn hóa sống động."
      ]
    }
  ],
  "rules": [
    "Giới hạn vàng: Chỉ chọn từ 3 đến 5 Giá trị cốt lõi; nhiều hơn 5 sẽ không ai nhớ nổi.",
    "Công thức đánh giá Nhân sự toàn diện = Hiệu suất (Performance) x Văn hóa (Core Values Fit); bất kỳ nhân sự nào vi phạm giá trị cốt lõi nghiêm trọng đều không giữ lại dù doanh số cao.",
    "Quy tắc 20 lần lặp lại: Một giá trị cốt lõi cần được lãnh đạo nhắc lại, khen thưởng và minh họa bằng câu chuyện thật ít nhất 20 lần trước khi thấm vào tổ chức."
  ],
  "pitfalls": [
    "Tự ngồi trong phòng kín nghĩ ra những từ ngữ hoa mỹ trên giấy rồi thuê thiết kế in lên tường mà không liên hệ với thực tế vận hành.",
    "Dung túng cho nhân sự bán hàng giỏi hoặc sếp lâu năm vi phạm giá trị cốt lõi (Toxic High Performers), làm mất niềm tin của toàn bộ nhân viên còn lại.",
    "Không gắn văn hóa vào quy trình phỏng vấn và đánh giá 6 tháng/năm."
  ],
  "checklist": [
    "Tài liệu Culture Playbook (3-5 Giá trị cốt lõi kèm hành vi Nên làm / Không làm).",
    "Bộ câu hỏi phỏng vấn đánh giá mức độ phù hợp văn hóa (Culture Fit Interview Guide).",
    "Bảng đánh giá nhân sự 2 trục Hiệu suất - Văn hóa (People Analyzer).",
    "Kế hoạch truyền thông, nghi thức vinh danh và lộ trình làm gương của Ban lãnh đạo."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
