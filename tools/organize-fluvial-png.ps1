$ErrorActionPreference = 'Stop'
$base = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..\..\Accessoires site pavillon noir\Sources SVG\Reference-fluviale-2026-12-14'))
if ($base -ne 'C:\AI\Site Pavillon Noir\Accessoires site pavillon noir\Sources SVG\Reference-fluviale-2026-12-14') { throw 'Dossier inattendu' }
$files = @(Get-ChildItem -LiteralPath $base -File -Filter '*.png')
$records = @($files | ForEach-Object {
    $folder = if ($_.Name.StartsWith('diagnostic-') -or $_.Name.Contains('-avant')) { 'Archives/2026-12-15-images-diagnostic' } else { 'Controles' }
    $target = [IO.Path]::GetFullPath((Join-Path $base "$folder/$($_.Name)"))
    if (-not $target.StartsWith($base + [IO.Path]::DirectorySeparatorChar)) { throw 'Destination hors dossier' }
    if (Test-Path -LiteralPath $target) { throw "Destination déjà présente : $target" }
    [ordered]@{ original = $_.Name; destination = "$folder/$($_.Name)"; sha256 = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant() }
})
foreach ($record in $records) {
    $target = Join-Path $base $record.destination
    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $target) | Out-Null
    Move-Item -LiteralPath (Join-Path $base $record.original) -Destination $target
    if ((Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant() -ne $record.sha256) { throw "Empreinte différente : $target" }
}
$manifest = [ordered]@{ date = '2026-12-15'; operation = 'Rangement réversible des PNG sans modification'; files = $records }
$json = ($manifest | ConvertTo-Json -Depth 6).Replace("`r`n", "`n") + "`n"
[IO.File]::WriteAllText((Join-Path $base 'Archives/2026-12-15-images-diagnostic/inventaire-rangement.json'), $json, [Text.UTF8Encoding]::new($false))
Write-Output "$($records.Count) PNG déplacés, empreintes vérifiées."
