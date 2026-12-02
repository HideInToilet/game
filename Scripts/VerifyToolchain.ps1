[CmdletBinding()]
param(
    [string]$EngineRoot,
    [double]$MinimumDFreeSpaceGb = 100
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

. (Join-Path $PSScriptRoot 'Resolve-UnrealEngine.ps1')

$results = [System.Collections.Generic.List[object]]::new()

function Add-ToolchainResult {
    param(
        [Parameter(Mandatory)][string]$Name,
        [Parameter(Mandatory)][bool]$Passed,
        [Parameter(Mandatory)][string]$Detail
    )

    $results.Add([pscustomobject]@{
        Name = $Name
        Status = if ($Passed) { 'PASS' } else { 'FAIL' }
        Detail = $Detail
    })
}

try {
    $engine = Resolve-UnrealEngine -ExplicitRoot $EngineRoot
    $editorCmd = Join-Path $engine.Root 'Engine\Binaries\Win64\UnrealEditor-Cmd.exe'
    $buildBatch = Join-Path $engine.Root 'Engine\Build\BatchFiles\Build.bat'
    $engineReady = (Test-Path -LiteralPath $editorCmd -PathType Leaf) -and (Test-Path -LiteralPath $buildBatch -PathType Leaf)
    Add-ToolchainResult -Name 'Unreal Engine 5.8' -Passed $engineReady -Detail "$($engine.Version) at $($engine.Root)"
}
catch {
    Add-ToolchainResult -Name 'Unreal Engine 5.8' -Passed $false -Detail $_.Exception.Message
}

$vswhereCandidates = @(@(
    (Join-Path ${env:ProgramFiles(x86)} 'Microsoft Visual Studio\Installer\vswhere.exe'),
    (Join-Path $env:ProgramFiles 'Microsoft Visual Studio\Installer\vswhere.exe')
) | Where-Object { -not [string]::IsNullOrWhiteSpace($_) -and (Test-Path -LiteralPath $_ -PathType Leaf) })

$visualStudioPath = $null
$visualStudioVersion = $null
if ($vswhereCandidates.Count -gt 0) {
    $vswhereOutput = & $vswhereCandidates[0] -latest -products '*' -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -format json 2>$null
    if ($LASTEXITCODE -eq 0 -and $vswhereOutput) {
        $installation = @($vswhereOutput | ConvertFrom-Json) | Select-Object -First 1
        if ($null -ne $installation) {
            $visualStudioPath = [string]$installation.installationPath
            $visualStudioVersion = [version]$installation.installationVersion
        }
    }
}

$visualStudioSupported = $false
if ($null -ne $visualStudioVersion) {
    $visualStudioSupported = ($visualStudioVersion.Major -ge 18) -or
        ($visualStudioVersion.Major -eq 17 -and $visualStudioVersion.Minor -ge 14)
}
Add-ToolchainResult -Name 'Visual Studio' -Passed $visualStudioSupported -Detail $(
    if ($visualStudioSupported) { "$visualStudioVersion at $visualStudioPath" }
    elseif ($visualStudioVersion) { "Unsupported version $visualStudioVersion at $visualStudioPath; require VS 2026 18.0+ or VS 2022 17.14+." }
    else { 'Not found with the Game development with C++ toolchain.' }
)

$msvcVersion = $null
if ($visualStudioPath) {
    $msvcRoot = Join-Path $visualStudioPath 'VC\Tools\MSVC'
    if (Test-Path -LiteralPath $msvcRoot -PathType Container) {
        $msvcVersion = Get-ChildItem -LiteralPath $msvcRoot -Directory | ForEach-Object {
            try { [version]$_.Name } catch { $null }
        } | Sort-Object -Descending | Select-Object -First 1
    }
}
$msvcSupported = $null -ne $msvcVersion -and $msvcVersion -ge [version]'14.38'
Add-ToolchainResult -Name 'MSVC' -Passed $msvcSupported -Detail $(
    if ($msvcVersion) { "$msvcVersion (minimum 14.38, recommended 14.50)" }
    else { 'No MSVC x64/x86 toolset found.' }
)

$windowsSdkRoot = Join-Path ${env:ProgramFiles(x86)} 'Windows Kits\10\Lib'
$windowsSdkVersion = $null
if (Test-Path -LiteralPath $windowsSdkRoot -PathType Container) {
    $windowsSdkVersion = Get-ChildItem -LiteralPath $windowsSdkRoot -Directory | ForEach-Object {
        try { [version]$_.Name } catch { $null }
    } | Sort-Object -Descending | Select-Object -First 1
}
$windowsSdkSupported = $null -ne $windowsSdkVersion -and $windowsSdkVersion -ge [version]'10.0.22621.0'
Add-ToolchainResult -Name 'Windows SDK' -Passed $windowsSdkSupported -Detail $(
    if ($windowsSdkVersion) { "$windowsSdkVersion (minimum 10.0.22621.0, recommended 10.0.26100.0)" }
    else { 'No Windows 10/11 SDK libraries found.' }
)

$gitLfsVersion = $null
try {
    $gitLfsOutput = & git lfs version 2>$null
    if ($LASTEXITCODE -eq 0 -and $gitLfsOutput -match 'git-lfs/(\d+\.\d+\.\d+)') {
        $gitLfsVersion = [version]$Matches[1]
    }
}
catch {
    $gitLfsVersion = $null
}
$gitLfsSupported = $null -ne $gitLfsVersion -and $gitLfsVersion -ge [version]'3.7.1'
Add-ToolchainResult -Name 'Git LFS' -Passed $gitLfsSupported -Detail $(
    if ($gitLfsVersion) { "$gitLfsVersion (minimum 3.7.1)" }
    else { 'Not installed or not available on PATH.' }
)

$dDrive = Get-PSDrive -Name D -PSProvider FileSystem -ErrorAction SilentlyContinue
$dFreeGb = if ($dDrive) { [math]::Round($dDrive.Free / 1GB, 1) } else { 0 }
$dDriveSupported = $null -ne $dDrive -and $dFreeGb -ge $MinimumDFreeSpaceGb
Add-ToolchainResult -Name 'D: free space' -Passed $dDriveSupported -Detail "$dFreeGb GB free (minimum $MinimumDFreeSpaceGb GB for engine/build/package work)"

$results | Format-Table -AutoSize | Out-String | Write-Host

$failures = @($results | Where-Object Status -eq 'FAIL')
if ($failures.Count -gt 0) {
    Write-Error "Toolchain verification failed: $($failures.Name -join ', ')."
    exit 1
}

Write-Host 'All required Forgewild toolchain checks passed.'
exit 0
