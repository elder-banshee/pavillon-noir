$ErrorActionPreference = 'Stop'
$base = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..\..\Accessoires site pavillon noir\Sources SVG\Reference-fluviale-2026-12-14'))
$expected = 'C:\AI\Site Pavillon Noir\Accessoires site pavillon noir\Sources SVG\Reference-fluviale-2026-12-14'
if ($base -ne $expected) { throw "Dossier inattendu : $base" }
$destination = Join-Path $base 'Archives\2026-12-15-suivis-historiques'
if (Test-Path -LiteralPath $destination) { throw 'Archive déjà présente : ne pas écraser.' }
$keep = @('provenance.json', 'lot-19-suivi.json', 'corrections-19-suivi.json', 'lot-19-compte-rendu.md')
$files = @(Get-ChildItem -LiteralPath $base -File | Where-Object {
    ($_.Extension -in @('.json', '.md') -and $_.Name -notin $keep -and $_.Name -notlike 'diagnostic-*.json') -or $_.Name -eq 'LIRE-MOI.txt'
})
$records = @($files | ForEach-Object {
    [ordered]@{ original = $_.Name; archive = "Archives/2026-12-15-suivis-historiques/$($_.Name)"; bytes = $_.Length; sha256 = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant() }
})
$untouched = @(Get-ChildItem -LiteralPath $base -File | Where-Object { $_.Extension -in @('.svg','.png','.jpg','.jpeg') } | ForEach-Object {
    [ordered]@{ name = $_.Name; sha256 = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash }
})
New-Item -ItemType Directory -Path $destination | Out-Null
foreach ($file in $files) { Move-Item -LiteralPath $file.FullName -Destination (Join-Path $destination $file.Name) }
foreach ($record in $records) {
    if ((Get-FileHash -LiteralPath (Join-Path $base $record.archive) -Algorithm SHA256).Hash.ToLowerInvariant() -ne $record.sha256) { throw "Archive altérée : $($record.original)" }
}
foreach ($record in $untouched) {
    if ((Get-FileHash -LiteralPath (Join-Path $base $record.name) -Algorithm SHA256).Hash -ne $record.sha256) { throw "Fichier altéré : $($record.name)" }
}
$manifest = [ordered]@{ date = '2026-12-15'; operation = 'Déplacement réversible, aucune suppression'; files = $records; svgAndImagesVerifiedUnchanged = $true }
$json = ($manifest | ConvertTo-Json -Depth 6).Replace("`r`n", "`n") + "`n"
[IO.File]::WriteAllText((Join-Path $destination 'inventaire-archivage.json'), $json, [Text.UTF8Encoding]::new($false))
Write-Output "$($files.Count) fichiers archivés ; SVG et images inchangés."
