param (
    [string]$Action,
    [int]$Value = 50
)

function Get-Brightness {
    try {
        $b = (Get-WmiObject -Namespace root/wmi -Class WmiMonitorBrightness -ErrorAction Stop).CurrentBrightness
        if ($b -is [array]) { return $b[0] }
        return $b
    } catch {
        return 50
    }
}

function Set-Brightness([int]$level) {
    if ($level -lt 0) { $level = 0 }
    if ($level -gt 100) { $level = 100 }
    try {
        (Get-WmiObject -Namespace root/wmi -Class WmiMonitorBrightnessMethods -ErrorAction Stop).WmiSetBrightness(1, $level)
        return "Brightness set to $level%"
    } catch {
        return "Failed to set brightness"
    }
}

function Get-Volume {
    try {
        $code = @"
using System;
using System.Runtime.InteropServices;
public class VolHelper {
    [Guid("5CDF2C82-841E-4546-9722-0CF74078229A"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
    private interface IAudioEndpointVolume {
        int RegisterControlChangeNotify(IntPtr pNotify);
        int UnregisterControlChangeNotify(IntPtr pNotify);
        int GetChannelCount(out uint pnChannelCount);
        int SetMasterVolumeLevel(float fLevelDB, Guid pguidEventContext);
        int SetMasterVolumeLevelScalar(float fLevel, Guid pguidEventContext);
        int GetMasterVolumeLevel(out float pfLevelDB);
        int GetMasterVolumeLevelScalar(out float pfLevel);
    }
    [Guid("D666063F-1587-4E43-81F1-B948E807363F"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
    private interface IMMDevice {
        int Activate(ref Guid iid, int dwClsCtx, IntPtr pActivationParams, [MarshalAs(UnmanagedType.IUnknown)] out object ppInterface);
    }
    [Guid("A95664D2-9614-4F35-A746-DE8DB63617E6"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
    private interface IMMDeviceEnumerator {
        int EnumAudioEndpoints(int dataFlow, int dwStateMask, out IntPtr ppDevices);
        int GetDefaultAudioEndpoint(int dataFlow, int role, out IMMDevice ppDevice);
    }
    [ComImport, Guid("BCDE0395-E52F-467C-8E3D-C4579291692E")]
    private class MMDeviceEnumerator { }

    public static int GetVolume() {
        var enumerator = new MMDeviceEnumerator() as IMMDeviceEnumerator;
        IMMDevice device;
        enumerator.GetDefaultAudioEndpoint(0, 1, out device);
        var iid = new Guid("5CDF2C82-841E-4546-9722-0CF74078229A");
        object obj;
        device.Activate(ref iid, 23, IntPtr.Zero, out obj);
        var volume = obj as IAudioEndpointVolume;
        float level;
        volume.GetMasterVolumeLevelScalar(out level);
        return (int)Math.Round(level * 100f);
    }

    public static void SetVolume(float level) {
        var enumerator = new MMDeviceEnumerator() as IMMDeviceEnumerator;
        IMMDevice device;
        enumerator.GetDefaultAudioEndpoint(0, 1, out device);
        var iid = new Guid("5CDF2C82-841E-4546-9722-0CF74078229A");
        object obj;
        device.Activate(ref iid, 23, IntPtr.Zero, out obj);
        var volume = obj as IAudioEndpointVolume;
        volume.SetMasterVolumeLevelScalar(level / 100f, Guid.Empty);
    }
}
"@
        if (-not ([System.Management.Automation.PSTypeName]'VolHelper').Type) {
            Add-Type -TypeDefinition $code
        }
        return [VolHelper]::GetVolume()
    } catch {
        return 50
    }
}

function Set-Volume([int]$level) {
    if ($level -lt 0) { $level = 0 }
    if ($level -gt 100) { $level = 100 }
    try {
        $code = @"
using System;
using System.Runtime.InteropServices;
public class VolHelper {
    [Guid("5CDF2C82-841E-4546-9722-0CF74078229A"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
    private interface IAudioEndpointVolume {
        int RegisterControlChangeNotify(IntPtr pNotify);
        int UnregisterControlChangeNotify(IntPtr pNotify);
        int GetChannelCount(out uint pnChannelCount);
        int SetMasterVolumeLevel(float fLevelDB, Guid pguidEventContext);
        int SetMasterVolumeLevelScalar(float fLevel, Guid pguidEventContext);
        int GetMasterVolumeLevel(out float pfLevelDB);
        int GetMasterVolumeLevelScalar(out float pfLevel);
    }
    [Guid("D666063F-1587-4E43-81F1-B948E807363F"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
    private interface IMMDevice {
        int Activate(ref Guid iid, int dwClsCtx, IntPtr pActivationParams, [MarshalAs(UnmanagedType.IUnknown)] out object ppInterface);
    }
    [Guid("A95664D2-9614-4F35-A746-DE8DB63617E6"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
    private interface IMMDeviceEnumerator {
        int EnumAudioEndpoints(int dataFlow, int dwStateMask, out IntPtr ppDevices);
        int GetDefaultAudioEndpoint(int dataFlow, int role, out IMMDevice ppDevice);
    }
    [ComImport, Guid("BCDE0395-E52F-467C-8E3D-C4579291692E")]
    private class MMDeviceEnumerator { }

    public static void SetVolume(float level) {
        var enumerator = new MMDeviceEnumerator() as IMMDeviceEnumerator;
        IMMDevice device;
        enumerator.GetDefaultAudioEndpoint(0, 1, out device);
        var iid = new Guid("5CDF2C82-841E-4546-9722-0CF74078229A");
        object obj;
        device.Activate(ref iid, 23, IntPtr.Zero, out obj);
        var volume = obj as IAudioEndpointVolume;
        volume.SetMasterVolumeLevelScalar(level / 100f, Guid.Empty);
    }
}
"@
        if (-not ([System.Management.Automation.PSTypeName]'VolHelper').Type) {
            Add-Type -TypeDefinition $code
        }
        [VolHelper]::SetVolume($level)
        return "Volume set to $level%"
    } catch {
        return "Failed to set volume"
    }
}

switch ($Action) {
    "GetBrightness" { Get-Brightness }
    "SetBrightness" { Set-Brightness $Value }
    "GetVolume"     { Get-Volume }
    "SetVolume"     { Set-Volume $Value }
    Default         { Write-Output "Invalid action" }
}
