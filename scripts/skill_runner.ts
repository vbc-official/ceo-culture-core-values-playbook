import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
