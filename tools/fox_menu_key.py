"""When this LarpCity window has focus, make physical F5 open Kerosene's Home binding."""
import ctypes as c
from ctypes import wintypes as w
import sys

user = c.WinDLL("user32", use_last_error=True)
kernel = c.WinDLL("kernel32", use_last_error=True)
intptr = c.c_ssize_t
uintptr = c.c_size_t
Hook = c.WINFUNCTYPE(intptr, c.c_int, w.WPARAM, w.LPARAM)


class Event(c.Structure):
    _fields_ = [
        ("key", w.DWORD), ("scan", w.DWORD), ("flags", w.DWORD),
        ("timestamp", w.DWORD), ("extra", uintptr),
    ]


user.GetForegroundWindow.restype = w.HWND
user.GetWindowThreadProcessId.argtypes = [w.HWND, c.POINTER(w.DWORD)]
user.CallNextHookEx.argtypes = [w.HHOOK, c.c_int, w.WPARAM, w.LPARAM]
user.CallNextHookEx.restype = intptr
user.SetWindowsHookExW.argtypes = [c.c_int, Hook, w.HINSTANCE, w.DWORD]
user.SetWindowsHookExW.restype = w.HHOOK
user.UnhookWindowsHookEx.argtypes = [w.HHOOK]
user.keybd_event.argtypes = [w.BYTE, w.BYTE, w.DWORD, uintptr]
user.SetTimer.argtypes = [w.HWND, uintptr, w.UINT, c.c_void_p]
user.SetTimer.restype = uintptr
user.KillTimer.argtypes = [w.HWND, uintptr]
user.GetMessageW.argtypes = [c.POINTER(w.MSG), w.HWND, w.UINT, w.UINT]
user.PostThreadMessageW.argtypes = [w.DWORD, w.UINT, w.WPARAM, w.LPARAM]
kernel.GetModuleHandleW.argtypes = [w.LPCWSTR]
kernel.GetModuleHandleW.restype = w.HMODULE
kernel.OpenProcess.argtypes = [w.DWORD, w.BOOL, w.DWORD]
kernel.OpenProcess.restype = w.HANDLE
kernel.WaitForSingleObject.argtypes = [w.HANDLE, w.DWORD]
kernel.WaitForSingleObject.restype = w.DWORD
kernel.CloseHandle.argtypes = [w.HANDLE]
kernel.GetCurrentThreadId.restype = w.DWORD


def main(pid):
    process = kernel.OpenProcess(0x100000, False, pid)  # SYNCHRONIZE only
    if not process:
        raise c.WinError(c.get_last_error())
    f5_consumed = False
    home_down = False
    thread_id = kernel.GetCurrentThreadId()
    send_home = 0x8001

    def game_focused():
        owner = w.DWORD()
        user.GetWindowThreadProcessId(user.GetForegroundWindow(), c.byref(owner))
        return owner.value == pid

    @Hook
    def redirect(code, message, data):
        nonlocal f5_consumed
        if code == 0:
            event = c.cast(data, c.POINTER(Event)).contents
            if event.key == 0x74:
                up = bool(event.flags & 0x80)
                if up and f5_consumed:
                    f5_consumed = False
                    user.PostThreadMessageW(thread_id, send_home, 1, 0)
                    return 1
                if not up and game_focused():
                    if not f5_consumed:
                        f5_consumed = bool(user.PostThreadMessageW(thread_id, send_home, 0, 0))
                    if f5_consumed:
                        return 1
        return user.CallNextHookEx(None, code, message, data)

    hook = None
    timer = None
    try:
        hook = user.SetWindowsHookExW(13, redirect, kernel.GetModuleHandleW(None), 0)
        if not hook:
            raise c.WinError(c.get_last_error())
        timer = user.SetTimer(None, 0, 1000, None)
        if not timer:
            raise c.WinError(c.get_last_error())
        print(f"F5 menu mapping active for LarpCity PID {pid}", flush=True)
        msg = w.MSG()
        while user.GetMessageW(c.byref(msg), None, 0, 0) > 0:
            if msg.message == 0x113 and kernel.WaitForSingleObject(process, 0) != 258:
                break
            if msg.message == send_home:
                if msg.wParam and home_down:
                    user.keybd_event(0x24, 0, 2, 0)
                    home_down = False
                elif not msg.wParam and game_focused():
                    user.keybd_event(0x24, 0, 0, 0)
                    home_down = True
    finally:
        if home_down:
            user.keybd_event(0x24, 0, 2, 0)
        if timer:
            user.KillTimer(None, timer)
        if hook:
            user.UnhookWindowsHookEx(hook)
        kernel.CloseHandle(process)


if __name__ == "__main__":
    main(int(sys.argv[1]))
