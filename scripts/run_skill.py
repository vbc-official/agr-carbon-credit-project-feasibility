#!/usr/bin/env python3
"""Python runner and input validator for agr-carbon-credit-project-feasibility."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "397",
  "slug": "agr-carbon-credit-project-feasibility",
  "title": "Đánh giá khả thi dự án tạo tín chỉ carbon nông lâm nghiệp",
  "description": "Hướng dẫn sàng lọc tính khả thi của dự án tạo tín chỉ carbon trong nông lâm nghiệp (trồng rừng, bảo vệ rừng, lúa giảm phát thải AWD, biochar, biogas) theo các tiêu chuẩn quốc tế (Verra VCS, Gold Standard) và khung pháp lý thị trường carbon Việt Nam.",
  "category": "Nông nghiệp, OCOP, HTX & ESG Xanh",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Loại hình & quy mô dự án",
      "detail": "Hoạt động tạo giảm phát thải/hấp thụ (trồng rừng mới, cải thiện quản lý rừng, tưới ngập khô xen kẽ AWD trên lúa, biochar), diện tích (ha) và thời gian thực hiện."
    },
    {
      "field": "Hiện trạng sử dụng đất trước dự án",
      "detail": "Lịch sử thảm thực vật/canh tác trong 10 năm qua (đất trống đồi trọc hay đất rừng tự nhiên) và tập quán canh tác hiện tại (Baseline)."
    },
    {
      "field": "Tư cách pháp lý & quyền đất",
      "detail": "Quyền sử dụng đất/rừng (Sổ đỏ, quyết định giao đất), khả năng cam kết duy trì dự án dài hạn (10-30 năm với lâm nghiệp)."
    },
    {
      "field": "Năng lực tài chính & MRV",
      "detail": "Nguồn vốn đầu tư ban đầu và khả năng thu thập dữ liệu đo đạc đồng ruộng/rừng định kỳ."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra điều kiện tiên quyết: Tính bổ sung (Additionality) và Ngày bắt đầu",
      "actions": [
        "Đánh giá xem dự án có thật sự cần doanh thu tín chỉ carbon để vượt qua rào cản tài chính/kỹ thuật hay không (nếu dự án đã có lãi cao hoặc bắt buộc phải làm theo luật thì không đạt tính bổ sung).",
        "Kiểm tra thời hạn đăng ký dự án: Các tiêu chuẩn như Verra VCS/Gold Standard yêu cầu dự án phải thông báo/đăng ký trong vòng một khoảng thời gian giới hạn (thường 2-3 năm) kể từ ngày bắt đầu triển khai thực tế."
      ]
    },
    {
      "stepTitle": "Lựa chọn Phương pháp luận (Methodology) và ước tính lượng tín chỉ",
      "actions": [
        "Chọn phương pháp luận phù hợp (ví dụ: tưới khô xen kẽ AWD giảm khí CH4 trên đất lúa; trồng rừng mới AR-ACM0003 / VM0047; hoặc sản xuất Biochar).",
        "Ước tính sơ bộ lượng giảm phát thải/hấp thụ hàng năm (tCO2e/ha/năm) và trừ đi phần đệm rủi ro (Buffer Pool, thường 10-20% với dự án rừng)."
      ]
    },
    {
      "stepTitle": "Phân tích bài toán kinh tế (Doanh thu tín chỉ vs Chi phí phát triển & MRV)",
      "actions": [
        "Dự toán trọn gói chi phí phát triển dự án carbon (viết PDD, thuê đơn vị thẩm định VVB cho Validation và Verification, phí mở tài khoản và phát hành trên Verra/Gold Standard - thường tốn từ vài chục nghìn đến hàng trăm nghìn USD).",
        "Tính ngưỡng hòa vốn diện tích: Đảm bảo tổng doanh thu tín chỉ trong 5-10 năm lớn hơn nhiều lần chi phí MRV cố định (nếu diện tích quá nhỏ, cần gom nhiều HTX thành mô hình gộp nhóm - Grouped Project)."
      ]
    },
    {
      "stepTitle": "Rà soát quyền sở hữu carbon và quy định chuyển nhượng tại Việt Nam",
      "actions": [
        "Xác lập thỏa thuận chia sẻ lợi ích (Benefit Sharing Plan) rõ ràng với các hộ nông dân/chủ rừng tham gia.",
        "Kiểm tra quy định pháp lý Việt Nam về việc xin phép/báo cáo Bộ TN&MT và Bộ NN&PTNT khi chuyển nhượng tín chỉ carbon ra nước ngoài (tránh xung đột với cam kết NDC quốc gia)."
      ]
    },
    {
      "stepTitle": "Lập Bản ý tưởng dự án (PIN - Project Idea Note) và lộ trình triển khai",
      "actions": [
        "Tổng hợp PIN gồm mô tả dự án, đường cơ sở (Baseline), phương pháp luận dự kiến, ước tính tCO2e, cơ cấu tài chính và đánh giá tác động cộng đồng/đa dạng sinh học.",
        "Đề xuất lộ trình tiếp theo: Khảo sát hiện trường -> Viết PDD -> Thẩm định (Validation) -> Giám sát & Phát hành tín chỉ."
      ]
    }
  ],
  "rules": [
    "Lượng tín chỉ ròng phát hành = `(Phát thải đường cơ sở - Phát thải dự án - Phát thải rò rỉ Leakage) x (1 - Tỷ lệ trích quỹ đệm Buffer)`.",
    "Ngưỡng quy mô kinh tế tham khảo: Dự án đơn lẻ thường cần tạo ra tối thiểu từ 10.000 - 20.000 tCO2e/năm trở lên mới đủ bù đắp chi phí tư vấn, thẩm định quốc tế (VVB) và phí sàn Verra/Gold Standard; quy mô nhỏ hơn nên đi theo mô hình Dự án nhóm (Grouped Project).",
    "Định mức giảm phát thải tham khảo: Trồng rừng gỗ lớn có thể hấp thụ ~5 - 15 tCO2e/ha/năm; Áp dụng tưới ngập khô xen kẽ (AWD) trên lúa giảm khoảng 2 - 4 tCO2e/ha/vụ."
  ],
  "pitfalls": [
    "Lầm tưởng rằng cứ có vài hecta vườn cây ăn quả hoặc rừng là có thể tự bán tín chỉ carbon lấy tiền ngay mà không biết chi phí thẩm định quốc tế rất đắt đỏ.",
    "Triển khai dự án đã 5-7 năm rồi mới đi làm hồ sơ carbon nên bị trượt điều kiện 'Ngày bắt đầu dự án' và 'Tính bổ sung'.",
    "Không lấy được sự đồng thuận bằng văn bản (FPIC) và cơ chế chia sẻ lợi ích minh bạch với nông dân/cộng đồng địa phương."
  ],
  "checklist": [
    "Bảng đánh giá sàng lọc 05 tiêu chí khả thi (Bổ sung, Quy mô, Dữ liệu nền, Pháp lý, Tài chính)",
    "Bảng ước tính sản lượng tín chỉ carbon (tCO2e) và Phân tích chi phí - lợi ích MRV",
    "Đề cương Bản ý tưởng dự án Carbon (PIN - Project Idea Note)",
    "Checklist các bước đăng ký và tuân thủ quy định thị trường carbon Việt Nam"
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
