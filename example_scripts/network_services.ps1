# Network and Service Management PowerShell Script
Write-Host "NETWORK AND SERVICE MANAGEMENT SCRIPT"
Write-Host "=" * 50

# Network configuration
Write-Host "`nNetwork Configuration:"
Write-Host "-" * 30

# Get network adapters
$adapters = Get-NetAdapter | Where-Object { $_.Status -eq 'Up' }
foreach ($adapter in $adapters) {
    Write-Host "Adapter: $($adapter.Name)"
    Write-Host "  Status: $($adapter.Status)"
    Write-Host "  Speed: $($adapter.LinkSpeed)"
    
    # Get IP configuration
    $ipConfig = Get-NetIPAddress -InterfaceIndex $adapter.InterfaceIndex -AddressFamily IPv4 -ErrorAction SilentlyContinue
    if ($ipConfig) {
        Write-Host "  IP Address: $($ipConfig.IPAddress)"
        Write-Host "  Prefix Length: $($ipConfig.PrefixLength)"
    }
    Write-Host ""
}

# Test network connectivity
Write-Host "Network Connectivity Tests:"
Write-Host "-" * 30

$testHosts = @("8.8.8.8", "google.com", "microsoft.com")
foreach ($host in $testHosts) {
    try {
        $ping = Test-Connection -ComputerName $host -Count 1 -Quiet
        $status = if ($ping) { "SUCCESS" } else { "FAILED" }
        Write-Host "Ping $host`: $status"
    }
    catch {
        Write-Host "Ping $host`: FAILED"
    }
}

# Get running services
Write-Host "`nRunning Services (Top 10):"
Write-Host "-" * 30

Get-Service | Where-Object { $_.Status -eq 'Running' } | 
    Sort-Object Name | 
    Select-Object -First 10 | 
    ForEach-Object {
        Write-Host "$($_.Name): $($_.Status)"
    }

# Get listening ports
Write-Host "`nListening Ports (Top 10):"
Write-Host "-" * 30

try {
    Get-NetTCPConnection | Where-Object { $_.State -eq 'Listen' } | 
        Sort-Object LocalPort | 
        Select-Object -First 10 | 
        ForEach-Object {
            Write-Host "Port $($_.LocalPort): $($_.LocalAddress)"
        }
}
catch {
    Write-Host "Could not retrieve listening ports"
}

# Windows Firewall status
Write-Host "`nWindows Firewall Status:"
Write-Host "-" * 30

try {
    $firewallProfiles = Get-NetFirewallProfile
    foreach ($profile in $firewallProfiles) {
        Write-Host "$($profile.Name): $($profile.Enabled)"
    }
}
catch {
    Write-Host "Could not retrieve firewall status"
}

# DNS configuration
Write-Host "`nDNS Configuration:"
Write-Host "-" * 30

try {
    $dnsServers = Get-DnsClientServerAddress -AddressFamily IPv4 | 
        Where-Object { $_.ServerAddresses.Count -gt 0 }
    
    foreach ($dns in $dnsServers) {
        Write-Host "Interface: $($dns.InterfaceAlias)"
        foreach ($server in $dns.ServerAddresses) {
            Write-Host "  DNS Server: $server"
        }
    }
}
catch {
    Write-Host "Could not retrieve DNS configuration"
}

Write-Host "`n$("=" * 50)"
Write-Host "Network and service check completed!"
Write-Host "Timestamp: $(Get-Date)"
