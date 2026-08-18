$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $PSScriptRoot
npm --prefix "$Root\supersplat-editor" ci
npm --prefix "$Root\supersplat-editor" run build
node "$Root\supersplat-editor\scripts\deploy-local.mjs"
Write-Host 'Modified SuperSplat deployed to frontend/public/splat-editor.'
