from platform import system
from PySide6.QtCore import Slot
import Recorder.globals

# Try to use platform-specific recorder, fallback to UniversalRecorder
try:
    if system() == 'Windows':
        import Recorder.WindowsRecorder as _Recorder
        _Recorder.globalv.key_combination_trigger = ['lwin', 'lshift', 'rshift', 'lcontrol', 'rcontrol', 'lmenu', 'rmenu']
    elif system() in ['Linux', 'Darwin']:
        import Recorder.UniversalRecorder as _Recorder
        _Recorder.globalv.key_combination_trigger = ['win', 'shiftright', 'shift', 'ctrlright', 'ctrl', 'altright', 'alt']
    else:
        raise OSError("Unsupported platform '{}'".format(system()))
except ImportError:
    # Fallback to UniversalRecorder if platform-specific recorder fails (e.g., pyWinhook not available)
    import Recorder.UniversalRecorder as _Recorder
    if system() == 'Windows':
        _Recorder.globalv.key_combination_trigger = ['lwin', 'lshift', 'rshift', 'lcontrol', 'rcontrol', 'lmenu', 'rmenu']
    else:
        _Recorder.globalv.key_combination_trigger = ['win', 'shiftright', 'shift', 'ctrlright', 'ctrl', 'altright', 'alt']

setuphook = _Recorder.setuphook

# 捕获到事件后调用函数
def set_callback(callback):
    _Recorder.record_signals.event_signal.connect(callback)

def set_cursor_pose_change(callback):
    _Recorder.record_signals.cursor_pos_change.connect(callback)

def dispose():
    _Recorder.record_signals.event_signal.disconnect()


# 槽函数:改变鼠标精度
@Slot(int)
def set_interval(value):
    globals.mouse_interval_ms = value
