[CmdletBinding(SupportsShouldProcess)]
param(
    [string]$Profile = '',
    [string[]]$ExternalBackup = @()
)

$ErrorActionPreference = 'Stop'

function Get-SafeItem([string]$Path) {
    $item = Get-Item -LiteralPath $Path -Force
    $part = $item
    while ($null -ne $part) {
        if ($part.Attributes -band [IO.FileAttributes]::ReparsePoint) {
            throw "Символические ссылки, точки подключения и облачные заглушки запрещены. Найдено: $($part.FullName)"
        }
        $part = if ($part -is [IO.FileInfo]) { $part.Directory } else { $part.Parent }
    }
    return $item
}

function Assert-RitmClosed([string]$Directory) {
    try {
        $running = [Threading.Mutex]::OpenExisting('Local\ProjectRitm.Ritm.Desktop.Running')
    } catch [Threading.WaitHandleCannotBeOpenedException] {
        $running = $null
    }
    if ($running) {
        $running.Dispose()
        throw '«Ритм» запущен. Выберите «Параметры → Приложение → Выйти из приложения».'
    }
    if (Test-Path -LiteralPath (Join-Path $Directory 'ritm.lock')) {
        throw 'Профиль заблокирован. Если окно уже закрыто, запустите «Ритм» и штатно выйдите из него.'
    }
}

function Assert-ProfileTree([IO.DirectoryInfo]$Root) {
    $pending = New-Object 'System.Collections.Generic.Stack[System.IO.DirectoryInfo]'
    $pending.Push($Root)
    while ($pending.Count) {
        foreach ($item in $pending.Pop().EnumerateFileSystemInfos()) {
            if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) {
                throw "Из профиля ведёт точка подключения. Очистка остановлена: $($item.FullName)"
            }
            if ($item -is [IO.DirectoryInfo]) { $pending.Push($item) }
        }
    }
}

function Confirm-Database([string]$Path, [string]$Id) {
    if (!(Test-Path -LiteralPath $Path -PathType Leaf)) { return $false }
    $item = Get-SafeItem $Path
    $header = New-Object byte[] 72
    $stream = [IO.File]::OpenRead($item.FullName)
    try {
        return ($stream.Read($header, 0, 72) -eq 72 -and
                [Text.Encoding]::ASCII.GetString($header, 0, 15) -ceq 'SQLite format 3' -and
                [Text.Encoding]::ASCII.GetString($header, 68, 4) -ceq $Id)
    } finally { $stream.Dispose() }
}

$default = Join-Path ([Environment]::GetFolderPath('ApplicationData')) 'ProjectRitm\Ritm'
if (!$Profile) { $Profile = $default }
if ($Profile -notmatch '^[A-Za-z]:[\\/]') { throw 'Укажите полный локальный путь к профилю.' }
$directory = Get-SafeItem $Profile
if ($directory -isnot [IO.DirectoryInfo] -or !$directory.Parent) { throw 'Нужна отдельная папка профиля.' }
$target = $directory.FullName.TrimEnd('\')
if ($target -ne $default -and
    !(Confirm-Database (Join-Path $target 'tasks.sqlite3') 'RITM') -and
    !(Confirm-Database (Join-Path $target 'garden.sqlite3') 'RIGD')) {
    throw 'В указанной папке не найдена база профиля «Ритма». Очистка остановлена.'
}
$prefix = $target + '\'
if ($PWD.Path.StartsWith($prefix, [StringComparison]::OrdinalIgnoreCase) -or $PWD.Path -eq $target -or
    $PSCommandPath.StartsWith($prefix, [StringComparison]::OrdinalIgnoreCase)) {
    throw 'Перед очисткой перейдите в папку вне профиля и запускайте скрипт оттуда.'
}
Assert-RitmClosed $target
Assert-ProfileTree $directory

$backupSettings = Join-Path $target 'backup-settings.json'
$external = @()
if (Test-Path -LiteralPath $backupSettings -PathType Leaf) {
    $configured = (Get-Content -LiteralPath $backupSettings -Encoding UTF8 -Raw | ConvertFrom-Json).folder
    if ($configured -notmatch '^[A-Za-z]:[\\/]') { throw 'Путь к копиям в настройках нельзя безопасно проверить.' }
    $configured = [IO.Path]::GetFullPath($configured).TrimEnd('\')
    if ($configured -ne $target -and !$configured.StartsWith($prefix, [StringComparison]::OrdinalIgnoreCase)) {
        Write-Warning "В профиле настроено внешнее хранилище копий: $configured"
        if (!$ExternalBackup.Count) {
            throw 'Укажите нужные архивы этой папки через -ExternalBackup. Если папка пуста или недоступна, сначала проверьте её и удалите backup-settings.json из профиля.'
        }
        Add-Type -AssemblyName System.IO.Compression.FileSystem
        foreach ($path in $ExternalBackup) {
            if ($path -notmatch '^[A-Za-z]:[\\/]') { throw 'Для каждой копии нужен полный локальный путь.' }
            $file = Get-SafeItem $path
            if ($file -isnot [IO.FileInfo] -or $file.DirectoryName -ne $configured -or
                $file.Name -notmatch '^ritm-(auto-\d{4}-\d{2}-\d{2}|manual-\d{4}-\d{2}-\d{2}-\d{6})-[a-f0-9]{32}\.zip$') {
                throw "Файл не похож на копию «Ритма» в настроенной папке: $path"
            }
            $zip = [IO.Compression.ZipFile]::OpenRead($file.FullName)
            try {
                $manifest = $zip.GetEntry('manifest.json')
                if (!$manifest -or $manifest.Length -gt 524288 -or !$zip.GetEntry('tasks.sqlite3')) {
                    throw "В архиве отсутствует проверяемая структура копии: $path"
                }
                $reader = [IO.StreamReader]::new($manifest.Open())
                try { $format = ($reader.ReadToEnd() | ConvertFrom-Json).format }
                finally { $reader.Dispose() }
                if ($format -notin 'ritm-profile-1', 'ritm-profile-2') { throw "Неизвестный формат копии: $path" }
            } finally { $zip.Dispose() }
            $external += $file.FullName
        }
    }
}
if ($ExternalBackup.Count -and !$external.Count) { throw 'В профиле нет соответствующей внешней папки копий.' }

Write-Warning 'Очистка безвозвратна. Папка целиком будет удалена без помещения в корзину.'
Write-Warning 'Будут удалены обе базы, задачи, сад, материалы, вложения, корзина, настройки и локальные копии.'
Write-Warning 'Если были подключены ИИ или Gmail, сначала отключите их в приложении. Записи Windows Credential Manager и отдельно перенесённые копии очищаются самостоятельно.'
Write-Host "Профиль: $target"
foreach ($path in ($external | Select-Object -Unique)) { Write-Host "Внешняя копия: $path" }
if (!$PSCmdlet.ShouldProcess($target, 'Удалить профиль и указанные внешние копии')) { return }
if ((Read-Host 'Для подтверждения введите УДАЛИТЬ') -cne 'УДАЛИТЬ') {
    Write-Host 'Очистка отменена.'
    return
}

Assert-RitmClosed $target
Assert-ProfileTree (Get-SafeItem $target)
foreach ($path in ($external | Select-Object -Unique)) {
    $file = Get-SafeItem $path
    Remove-Item -LiteralPath $file.FullName -Force
}
Remove-Item -LiteralPath $target -Recurse -Force
if (Test-Path -LiteralPath $target) { throw 'Часть профиля не удалена. Проверьте доступ к файлам.' }
Write-Host 'Профиль и указанные копии удалены.'
