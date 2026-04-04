param(
    [string]$TemplatePath = "local.settings.json.template",
    [string]$OutputPath = "local.settings.json"
)

if (-not (Test-Path $TemplatePath)) {
    throw "Template not found: $TemplatePath"
}

Copy-Item -Path $TemplatePath -Destination $OutputPath -Force
Write-Host "Created $OutputPath from $TemplatePath"
