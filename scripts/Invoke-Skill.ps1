<#
.SYNOPSIS
PowerShell runner for standalone skill repository ceo-culture-core-values-playbook.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ceo-culture-core-values-playbook'
)

$ErrorActionPreference = 'Stop'
$SkillId = '493'
$SkillSlug = 'ceo-culture-core-values-playbook'
$RepoUrl = 'https://github.com/vbc-official/ceo-culture-core-values-playbook.git'

$RequiredInputs = @(
    @{ Field = 'Câu chuyện & Triết lý của Nhà sáng lập'; Detail = 'Những phẩm chất gì đã giúp công ty vượt qua giai đoạn khó khăn và tạo nên thành công hiện tại.' },
    @{ Field = 'Chân dung nhân sự mẫu mực nhất (Culture Champions)'; Detail = '2-3 nhân sự tiêu biểu nhất trong công ty (không nhất thiết là sếp) và các hành vi cụ thể của họ.' },
    @{ Field = 'Những hành vi không thể chấp nhận (Deal-breakers)'; Detail = 'Các thói quen xấu đang phá hoại môi trường làm việc mà CEO muốn chấm dứt.' },
    @{ Field = 'Quy trình Nhân sự hiện tại'; Detail = 'Mẫu phỏng vấn tuyển dụng, mẫu đánh giá định kỳ và chính sách khen thưởng hiện hành.' }
)
$Checklist = @(
    'Tài liệu Culture Playbook (3-5 Giá trị cốt lõi kèm hành vi Nên làm / Không làm).',
    'Bộ câu hỏi phỏng vấn đánh giá mức độ phù hợp văn hóa (Culture Fit Interview Guide).',
    'Bảng đánh giá nhân sự 2 trục Hiệu suất - Văn hóa (People Analyzer).',
    'Kế hoạch truyền thông, nghi thức vinh danh và lộ trình làm gương của Ban lãnh đạo.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Xây dựng Văn hóa doanh nghiệp, giá trị cốt lõi và hành vi chuẩn mực'
            Category = 'Chiến lược CEO, Quản trị & Khởi nghiệp'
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
