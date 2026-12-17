Get-ChildItem "batch_hausa_*.pipe" | Sort-Object {
    [int]::Parse($_.Name -replace "batch_hausa_", "".replace(".pipe", ""))
} | ForEach-Object {
    $batch = $_.FullName
    Write-Host "Processing $batch"
    python -I make_csv.py $batch BECE_Hausa_1000.csv
}
