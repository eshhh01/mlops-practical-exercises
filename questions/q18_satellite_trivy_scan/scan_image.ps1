param(
    [Parameter(Mandatory = $true)]
    [string]$Image
)

$ErrorActionPreference = "Stop"
trivy image --scanners vuln --severity HIGH,CRITICAL --exit-code 1 $Image
if ($LASTEXITCODE -ne 0) {
    throw "Trivy reported vulnerabilities or could not complete the scan."
}
