#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="493"
SKILL_SLUG="ceo-culture-core-values-playbook"
REPO_URL="https://github.com/vbc-official/ceo-culture-core-values-playbook.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Câu chuyện & Triết lý của Nhà sáng lập" "Những phẩm chất gì đã giúp công ty vượt qua giai đoạn khó khăn và tạo nên thành công hiện tại."
  printf '  - %s: %s\n' "Chân dung nhân sự mẫu mực nhất (Culture Champions)" "2-3 nhân sự tiêu biểu nhất trong công ty (không nhất thiết là sếp) và các hành vi cụ thể của họ."
  printf '  - %s: %s\n' "Những hành vi không thể chấp nhận (Deal-breakers)" "Các thói quen xấu đang phá hoại môi trường làm việc mà CEO muốn chấm dứt."
  printf '  - %s: %s\n' "Quy trình Nhân sự hiện tại" "Mẫu phỏng vấn tuyển dụng, mẫu đánh giá định kỳ và chính sách khen thưởng hiện hành."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Tài liệu Culture Playbook (3-5 Giá trị cốt lõi kèm hành vi Nên làm / Không làm)."
  printf '%s\n' "2. [ ] Bộ câu hỏi phỏng vấn đánh giá mức độ phù hợp văn hóa (Culture Fit Interview Guide)."
  printf '%s\n' "3. [ ] Bảng đánh giá nhân sự 2 trục Hiệu suất - Văn hóa (People Analyzer)."
  printf '%s\n' "4. [ ] Kế hoạch truyền thông, nghi thức vinh danh và lộ trình làm gương của Ban lãnh đạo."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
