param(
    [string]$FunctionAppName,
    [string]$ResourceGroup = "image-search-rg"
)

if ([string]::IsNullOrWhiteSpace($FunctionAppName)) {
    throw "Function app name is required."
}

Push-Location $PSScriptRoot
try {
    func azure functionapp publish $FunctionAppName --python --publish-local-settings -i
} finally {
    Pop-Location
}
