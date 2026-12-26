$ErrorActionPreference = 'Stop'

$Root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)

function Fail {
  param([string]$Message)
  Write-Error ("VALIDATION_FAIL: {0}" -f $Message)
  exit 1
}

function Resolve-PythonCommand {
  foreach ($CommandName in @('python3', 'python')) {
    $Command = Get-Command $CommandName -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($Command -and -not [string]::IsNullOrWhiteSpace($Command.Source) -and
        $Command.Source -notmatch 'WindowsApps') {
      return $Command.Source
    }
  }
  return $null
}

$PythonCommand = Resolve-PythonCommand
if (-not $PythonCommand) {
  Fail 'python3 or python is required to validate derived docs'
}

& $PythonCommand (Join-Path $Root 'scripts/validate_studio.py') @args
exit $LASTEXITCODE
