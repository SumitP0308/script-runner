# System Information PowerShell Script
Write-Host "=" * 50
Write-Host "SYSTEM INFORMATION REPORT"
Write-Host "=" * 50

# Basic system information
$computerInfo = Get-ComputerInfo
Write-Host "Computer Name: $($env:COMPUTERNAME)"
Write-Host "Domain: $($computerInfo.CsDomain)"
Write-Host "Operating System: $($computerInfo.WindowsProductName)"
Write-Host "Version: $($computerInfo.WindowsVersion)"
Write-Host "Architecture: $($computerInfo.OsArchitecture)"

# Current date and time
Write-Host "`nCurrent Date/Time: $(Get-Date)"

# Memory information
$memory = Get-CimInstance -ClassName Win32_PhysicalMemory
$totalMemory = ($memory | Measure-Object -Property Capacity -Sum).Sum
Write-Host "`nMemory Information:"
Write-Host "Total Physical Memory: $([math]::Round($totalMemory / 1GB, 2)) GB"

# Get available memory
$availableMemory = (Get-Counter '\Memory\Available MBytes').CounterSamples.CookedValue
Write-Host "Available Memory: $([math]::Round($availableMemory / 1024, 2)) GB"

# Processor information
$processor = Get-CimInstance -ClassName Win32_Processor
Write-Host "`nProcessor Information:"
Write-Host "Name: $($processor.Name)"
Write-Host "Cores: $($processor.NumberOfCores)"
Write-Host "Logical Processors: $($processor.NumberOfLogicalProcessors)"

# Disk information
Write-Host "`nDisk Information:"
Get-CimInstance -ClassName Win32_LogicalDisk | Where-Object { $_.DriveType -eq 3 } | ForEach-Object {
    $drive = $_
    $totalSize = [math]::Round($drive.Size / 1GB, 2)
    $freeSpace = [math]::Round($drive.FreeSpace / 1GB, 2)
    $usedSpace = $totalSize - $freeSpace
    $percentUsed = [math]::Round(($usedSpace / $totalSize) * 100, 1)
    
    Write-Host "Drive $($drive.DeviceID)"
    Write-Host "  Total: $totalSize GB"
    Write-Host "  Used: $usedSpace GB"
    Write-Host "  Free: $freeSpace GB"
    Write-Host "  Percentage Used: $percentUsed%"
}

# Network adapters
Write-Host "`nNetwork Adapters:"
Get-NetAdapter | Where-Object { $_.Status -eq 'Up' } | ForEach-Object {
    Write-Host "Name: $($_.Name)"
    Write-Host "  Status: $($_.Status)"
    Write-Host "  Link Speed: $($_.LinkSpeed)"
}

# PowerShell version
Write-Host "`nPowerShell Version: $($PSVersionTable.PSVersion)"

Write-Host "`n$("=" * 50)"
Write-Host "Report completed successfully!"
