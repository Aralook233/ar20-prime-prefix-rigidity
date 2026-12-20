$ErrorActionPreference = 'Continue'
$root = 'F:\GoldBach\markel-lean'
$audit = Join-Path $root 'ar20_work\audit'
$outdir = Join-Path $audit 'olean'
Set-Location $root
# Call the elan `lean` shim DIRECTLY (no nested `lake env`), so the audit
# olean directory stays at the FRONT of LEAN_PATH and is preferred over the
# pre-existing .lake/build/lib/lean oleans for every import.
$env:LEAN_PATH = $outdir + ';' + $env:LEAN_PATH
Write-Output ("LEAN_PATH first entry: " + ($env:LEAN_PATH -split ';')[0])
$log = Join-Path $audit 'rebuild_chain_fresh.log'
if (Test-Path $log) { Remove-Item $log }
Add-Content $log ("LEAN_PATH first entry: " + ($env:LEAN_PATH -split ';')[0])
$files = @('Ar20Reduction.lean','Ar20M9.lean','Ar20Bridge.lean','Ar20Gcd.lean','Ar20Final.lean','Ar20Kernel.lean','Ar20Mod3.lean','Ar20LowWindowConditional.lean','Ar20Dir15Block.lean','Ar20Endpoint.lean','Ar20FiniteBase.lean','Ar20PrimeComplete.lean')
foreach ($f in $files) {
  $name = [System.IO.Path]::GetFileNameWithoutExtension($f)
  $src = Join-Path $root $f
  $out = Join-Path $outdir ($name + '.olean')
  Add-Content $log ("===== BEGIN {0} at {1} =====" -f $f, (Get-Date -Format o))
  $sw = [System.Diagnostics.Stopwatch]::StartNew()
  & lean -DautoImplicit=false -DrelaxedAutoImplicit=false -o $out $src *>> $log
  $code = $LASTEXITCODE
  $sw.Stop()
  Add-Content $log ("===== END {0} exit={1} seconds={2:N1} =====" -f $f, $code, $sw.Elapsed.TotalSeconds)
  Write-Output ("FRESH {0} exit={1} seconds={2:N1}" -f $f, $code, $sw.Elapsed.TotalSeconds)
  if ($code -ne 0) { break }
}
