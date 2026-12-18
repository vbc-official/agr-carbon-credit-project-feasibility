#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
