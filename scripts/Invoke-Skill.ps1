<#
.SYNOPSIS
PowerShell runner for standalone skill repository agr-carbon-credit-project-feasibility.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/agr-carbon-credit-project-feasibility'
)

$ErrorActionPreference = 'Stop'
$SkillId = '397'
$SkillSlug = 'agr-carbon-credit-project-feasibility'
$RepoUrl = 'https://github.com/vbc-official/agr-carbon-credit-project-feasibility.git'

$RequiredInputs = @(
    @{ Field = 'Loại hình & quy mô dự án'; Detail = 'Hoạt động tạo giảm phát thải/hấp thụ (trồng rừng mới, cải thiện quản lý rừng, tưới ngập khô xen kẽ AWD trên lúa, biochar), diện tích (ha) và thời gian thực hiện.' },
    @{ Field = 'Hiện trạng sử dụng đất trước dự án'; Detail = 'Lịch sử thảm thực vật/canh tác trong 10 năm qua (đất trống đồi trọc hay đất rừng tự nhiên) và tập quán canh tác hiện tại (Baseline).' },
    @{ Field = 'Tư cách pháp lý & quyền đất'; Detail = 'Quyền sử dụng đất/rừng (Sổ đỏ, quyết định giao đất), khả năng cam kết duy trì dự án dài hạn (10-30 năm với lâm nghiệp).' },
    @{ Field = 'Năng lực tài chính & MRV'; Detail = 'Nguồn vốn đầu tư ban đầu và khả năng thu thập dữ liệu đo đạc đồng ruộng/rừng định kỳ.' }
)
$Checklist = @(
    'Bảng đánh giá sàng lọc 05 tiêu chí khả thi (Bổ sung, Quy mô, Dữ liệu nền, Pháp lý, Tài chính)',
    'Bảng ước tính sản lượng tín chỉ carbon (tCO2e) và Phân tích chi phí - lợi ích MRV',
    'Đề cương Bản ý tưởng dự án Carbon (PIN - Project Idea Note)',
    'Checklist các bước đăng ký và tuân thủ quy định thị trường carbon Việt Nam'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Đánh giá khả thi dự án tạo tín chỉ carbon nông lâm nghiệp'
            Category = 'Nông nghiệp, OCOP, HTX & ESG Xanh'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
