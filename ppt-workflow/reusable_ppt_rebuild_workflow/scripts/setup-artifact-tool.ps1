param(
  [Parameter(Mandatory = $true)]
  [string]$Workspace,

  [string]$ArtifactToolSource = "<artifact-tool-path>"
)

$ErrorActionPreference = "Stop"

$workspacePath = [System.IO.Path]::GetFullPath($Workspace)
New-Item -ItemType Directory -Force $workspacePath | Out-Null
New-Item -ItemType Directory -Force (Join-Path $workspacePath "assets"), (Join-Path $workspacePath "preview"), (Join-Path $workspacePath "qa") | Out-Null

$packageJson = Join-Path $workspacePath "package.json"
if (-not (Test-Path -LiteralPath $packageJson)) {
  Set-Content -LiteralPath $packageJson -Value '{ "private": true, "type": "module" }' -Encoding UTF8
}

$oaiDir = Join-Path $workspacePath "node_modules\@oai"
New-Item -ItemType Directory -Force $oaiDir | Out-Null

$link = Join-Path $oaiDir "artifact-tool"
if (-not (Test-Path -LiteralPath $link)) {
  New-Item -ItemType Junction -Path $link -Target $ArtifactToolSource | Out-Null
}

[pscustomobject]@{
  Workspace = $workspacePath
  PackageJson = $packageJson
  ArtifactTool = $link
  Ready = $true
} | ConvertTo-Json -Compress
