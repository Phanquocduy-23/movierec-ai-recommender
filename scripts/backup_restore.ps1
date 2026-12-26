<#
Run with PowerShell 7. Supply credentials through pgpass or PGPASSWORD.
Backup creates a new custom archive without DROP commands. Restore accepts only
trusted archives and a separate empty target database. Schema and data only.
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory)][ValidateSet('backup','restore')][string]$Action,
    [string]$DbHost='127.0.0.1',
    [ValidateRange(1,65535)][int]$DbPort=5432,
    [string]$DbUser='movierec',
    [ValidatePattern('^[a-zA-Z_][a-zA-Z_0-9]*$')][string]$DbName='movierec',
    [ValidatePattern('^[a-zA-Z_][a-zA-Z_0-9]*$')][string]$TargetDb,
    [string]$File
)
$ErrorActionPreference='Stop'
$bin = if ($env:PG17_BIN) { $env:PG17_BIN } else { Join-Path $env:ProgramFiles 'PostgreSQL\17\bin' }
function Invoke-MovieRecPg([string]$Tool, [string[]]$Options) {
    $exe = Join-Path $bin ($Tool + '.exe')
    if (!(Test-Path -LiteralPath $exe -PathType Leaf)) {
        $exe = (Get-Command ($Tool+'.exe') -CommandType Application -ErrorAction Stop).Source
    }
    & $exe @Options
    if ($LASTEXITCODE -ne 0) { throw "$Tool failed, exit $LASTEXITCODE" }
}
$conn = @('-w','-h',$DbHost,'-p',"$DbPort",'-U',$DbUser)
if ($Action -eq 'backup') {
    if (!$File) {
        $dir = Join-Path $PSScriptRoot '../backups'
        New-Item -ItemType Directory -Path $dir -Force | Out-Null
        $File = Join-Path $dir ($DbName + '_' + (Get-Date -Format 'yyyyMMdd_HHmmss') + '.dump')
    }
    $path = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($File)
    if (Test-Path -LiteralPath $path) { throw 'Backup already exists. Use a new file.' }
    $tmp = "$path.$([Guid]::NewGuid().ToString('N')).part"
    try {
        Invoke-MovieRecPg 'pg_dump' ($conn + @('-d',$DbName,'--format=custom','--no-privileges','-f',$tmp))
        Invoke-MovieRecPg 'pg_restore' @('--list',$tmp) | Out-Null
        [IO.File]::Move($tmp,$path)
        Write-Output "Backup OK $path"
    } finally {
        if (Test-Path -LiteralPath $tmp -PathType Leaf) { Remove-Item -LiteralPath $tmp }
    }
} else {
    if (!$TargetDb -or $DbName -eq $TargetDb -or $TargetDb -in @('postgres','template0','template1')) {
        throw 'Set -TargetDb to a separate, empty database.'
    }
    if (!$File -or !(Test-Path -LiteralPath $File -PathType Leaf)) { throw 'Missing backup file.' }
    $path=(Resolve-Path -LiteralPath $File).Path
    Invoke-MovieRecPg 'pg_restore' @('--list',$path) | Out-Null
    $sql = "SELECT count(*) FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace WHERE n.nspname NOT LIKE 'pg_%' AND n.nspname <> 'information_schema'"
    $count=Invoke-MovieRecPg 'psql' ($conn + @('-XAt','-v','ON_ERROR_STOP=1','-d',$TargetDb,'-c',$sql))
    if ("$count" -ne '0') { throw 'Restore refused. Target database is not empty.' }
    Invoke-MovieRecPg 'pg_restore' ($conn + @('-d',$TargetDb,'--no-owner','--no-privileges','--single-transaction','--exit-on-error',$path))
    Write-Output "Restore OK $TargetDb"
}
