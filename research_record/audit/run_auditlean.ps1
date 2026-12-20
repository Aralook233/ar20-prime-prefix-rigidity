$ErrorActionPreference = 'Continue'
$root = 'F:\GoldBach\markel-lean'
$audit = Join-Path $root 'ar20_work\audit'
$outdir = Join-Path $audit 'olean'
Set-Location $root
$env:LEAN_PATH = $outdir + ';' + $env:LEAN_PATH
foreach ($f in @('axioms_audit.lean','extra_theorems.lean')) {
  $src = Join-Path $audit $f
  $outlog = Join-Path $audit ([System.IO.Path]::GetFileNameWithoutExtension($f) + '.out')
  if (Test-Path $outlog) { Remove-Item $outlog }
  & lean -DautoImplicit=false -DrelaxedAutoImplicit=false $src *> $outlog
  $code = $LASTEXITCODE
  Write-Output ("AUDITLEAN {0} exit={1}" -f $f, $code)
  if ($code -ne 0) { Get-Content $outlog | Select-Object -Last 30 }
}
