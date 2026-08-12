$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $PSScriptRoot
npm --prefix "$Root\supersplat-editor" ci
npm --prefix "$Root\supersplat-editor" run build
Copy-Item "$Root\supersplat-editor\dist\index.html" "$Root\frontend\public\splat-editor\index.html" -Force
Copy-Item "$Root\supersplat-editor\dist\index.js" "$Root\frontend\public\splat-editor\index.js" -Force
Copy-Item "$Root\supersplat-editor\dist\index.css" "$Root\frontend\public\splat-editor\index.css" -Force
Copy-Item "$Root\supersplat-editor\dist\sw.js" "$Root\frontend\public\splat-editor\sw.js" -Force
Write-Host 'Modified SuperSplat deployed to frontend/public/splat-editor.'
