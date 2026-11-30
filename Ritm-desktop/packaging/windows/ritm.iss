#ifdef TestInstall
  #define RitmId "ProjectRitm.Ritm.Windows.Test"
  #define RitmName "Ритм (проверка сборки)"
  #define DefaultFolder "{localappdata}\Programs\ProjectRitm\Ritm-Test"
#else
  #define RitmId "ProjectRitm.Ritm.Windows"
  #define RitmName "Ритм"
  #define DefaultFolder "{localappdata}\Programs\ProjectRitm\Ritm"
#endif

[Setup]
AppId={#RitmId}
AppName={#RitmName}
AppVersion={#AppVersion}
DefaultDirName={#DefaultFolder}
DefaultGroupName={#RitmName}
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
ArchitecturesAllowed=x64os
ArchitecturesInstallIn64BitMode=x64os
MinVersion=10.0
CloseApplications=no
RestartApplications=no
AppMutex=Local\ProjectRitm.Ritm.Desktop.Running
SetupMutex=Local\ProjectRitm.Ritm.Desktop.Setup
SetupIconFile={#Payload}\ritm\assets\ritm.ico
UninstallDisplayIcon={app}\ritm.exe
Compression=lzma2/fast
SolidCompression=yes
WizardStyle=modern

[Languages]
Name: "russian"; MessagesFile: "compiler:Languages\Russian.isl"

[Files]
Source: "{#Payload}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
#ifdef TestInstall
Name: "{userprograms}\{#RitmName}"; Filename: "{app}\ritm.exe"; WorkingDir: "{app}"; AppUserModelID: "ProjectRitm.Ritm.Desktop"; Parameters: "--no-update-check --profile ""{param:TestProfile}"""
#else
Name: "{userprograms}\{#RitmName}"; Filename: "{app}\ritm.exe"; WorkingDir: "{app}"; AppUserModelID: "ProjectRitm.Ritm.Desktop"
#endif

[Code]
function PrepareToInstall(var NeedsRestart: Boolean): String;
var
  Existing: String;
  FreeBytes, TotalBytes: Int64;
begin
  Result := '';
  Existing := ExpandConstant('{app}\ritm.exe');
  if CheckForMutexes('Local\ProjectRitm.Ritm.Desktop.Running') then
    Result := 'Штатно закройте Ритм через «Параметры → Приложение» и повторите установку.'
  else if FileExists(Existing) and
      (CompareText(GetSHA256OfFile(Existing), '{#PayloadHash}') <> 0) then
    Result := 'В папке уже есть другая сборка Ритма. Обновление поверх неё заблокировано. Сохраните резервную копию профиля в прежней версии.'
  else if not GetSpaceOnDisk64(ExtractFileDrive(ExpandConstant('{app}')) + '\', FreeBytes, TotalBytes) then
    Result := 'Не удалось проверить свободное место на диске установки.'
  else if FreeBytes < {#PayloadBytes} then
    Result := 'Недостаточно места для установки Ритма.';
end;
