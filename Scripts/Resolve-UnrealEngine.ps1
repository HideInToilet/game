[CmdletBinding()]
param(
    [string]$EngineRoot
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Test-ForgewildUnrealRoot {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory)]
        [string]$Candidate
    )

    if ([string]::IsNullOrWhiteSpace($Candidate)) {
        return $null
    }

    $expanded = [Environment]::ExpandEnvironmentVariables($Candidate.Trim().Trim('"'))
    if (-not (Test-Path -LiteralPath $expanded -PathType Container)) {
        return $null
    }

    $resolved = (Resolve-Path -LiteralPath $expanded).Path
    $buildVersionPath = Join-Path $resolved 'Engine\Build\Build.version'
    if (-not (Test-Path -LiteralPath $buildVersionPath -PathType Leaf)) {
        return $null
    }

    try {
        $version = Get-Content -LiteralPath $buildVersionPath -Raw | ConvertFrom-Json
    }
    catch {
        throw "Unable to parse Unreal Build.version at '$buildVersionPath': $($_.Exception.Message)"
    }

    if ([int]$version.MajorVersion -ne 5 -or [int]$version.MinorVersion -ne 8) {
        throw "Unsupported Unreal Engine at '$resolved': expected 5.8, found $($version.MajorVersion).$($version.MinorVersion)."
    }

    [pscustomobject]@{
        Root = $resolved
        Version = "$($version.MajorVersion).$($version.MinorVersion).$($version.PatchVersion)"
        BuildVersionPath = $buildVersionPath
    }
}

function Get-EpicLauncherEngineCandidates {
    $launcherData = Join-Path $env:ProgramData 'Epic\UnrealEngineLauncher\LauncherInstalled.dat'
    if (Test-Path -LiteralPath $launcherData -PathType Leaf) {
        try {
            $manifest = Get-Content -LiteralPath $launcherData -Raw | ConvertFrom-Json
            foreach ($item in @($manifest.InstallationList)) {
                $identity = "$($item.AppName) $($item.ArtifactId) $($item.AppVersion)"
                if ($identity -match 'UE[_\s-]?5\.8|5\.8') {
                    $item.InstallLocation
                }
            }
        }
        catch {
            Write-Verbose "Could not parse Epic LauncherInstalled.dat: $($_.Exception.Message)"
        }
    }

    $itemManifestRoot = Join-Path $env:ProgramData 'Epic\EpicGamesLauncher\Data\Manifests'
    if (Test-Path -LiteralPath $itemManifestRoot -PathType Container) {
        Get-ChildItem -LiteralPath $itemManifestRoot -Filter '*.item' -File -ErrorAction SilentlyContinue | ForEach-Object {
            $manifestPath = $_.FullName
            try {
                $item = Get-Content -LiteralPath $manifestPath -Raw | ConvertFrom-Json
                $identity = "$($item.AppName) $($item.ArtifactId) $($item.DisplayName) $($item.AppVersionString)"
                if ($identity -match 'UE[_\s-]?5\.8|Unreal Engine 5\.8') {
                    $item.InstallLocation
                }
            }
            catch {
                Write-Verbose "Skipping unreadable Epic item manifest '$manifestPath'."
            }
        }
    }
}

function Resolve-UnrealEngine {
    [CmdletBinding()]
    param(
        [string]$ExplicitRoot
    )

    $candidates = [System.Collections.Generic.List[string]]::new()

    if (-not [string]::IsNullOrWhiteSpace($ExplicitRoot)) {
        $candidates.Add($ExplicitRoot)
    }

    $environmentRoot = [Environment]::GetEnvironmentVariable('FORGEWILD_UE_ROOT')
    if (-not [string]::IsNullOrWhiteSpace($environmentRoot)) {
        $candidates.Add($environmentRoot)
    }

    $candidates.Add('D:\Epic Games\UE_5.8')

    foreach ($launcherCandidate in @(Get-EpicLauncherEngineCandidates)) {
        if (-not [string]::IsNullOrWhiteSpace($launcherCandidate)) {
            $candidates.Add([string]$launcherCandidate)
        }
    }

    foreach ($candidate in $candidates | Select-Object -Unique) {
        $result = Test-ForgewildUnrealRoot -Candidate $candidate
        if ($null -ne $result) {
            return $result
        }
    }

    throw "Unreal Engine 5.8 was not found. Set FORGEWILD_UE_ROOT or install to 'D:\Epic Games\UE_5.8'."
}

if ($MyInvocation.InvocationName -ne '.') {
    $resolvedEngine = Resolve-UnrealEngine -ExplicitRoot $EngineRoot
    $resolvedEngine.Root
}
