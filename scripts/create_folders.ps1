# Creates the recommended APP 2 collection folder structure
param(
    [string]$Root = "$env:USERPROFILE\Documents\Collections",
    [string]$Topic = "ExampleTopic"
)

$date = Get-Date -Format "yyyy-MM-dd"
$base = Join-Path $Root "Topics\$Topic\$date"

$subs = @("web", "pdfs", "images", "videos", "data", "notes")
foreach ($s in $subs) {
    $path = Join-Path $base $s
    New-Item -ItemType Directory -Force -Path $path | Out-Null
}

Write-Host "Created structure under: $base"
