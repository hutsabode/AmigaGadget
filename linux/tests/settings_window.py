# dgk.sh "EXTENSIONS" settings_window.py
# The settings window as a person uses it: typing changes nothing, Enter and Apply do, closing forgets what wasn't applied
from common import *
import os
G = "Main.extensionManager.lookup('depth-gadget@hutsabode').stateObj"
val = lambda: js(f"{G}._settings.get_int('size')"); high = lambda: js("Main.panel.height")
js(f"{G}._settings.reset('size');{G}._settings.reset('bar-distance');globalThis.vk=C.get_default_backend().get_default_seat().create_virtual_device(C.InputDeviceType.KEYBOARD_DEVICE);1")
def key(k): js(f"vk.notify_keyval(0,C.KEY_{k},1);vk.notify_keyval(0,C.KEY_{k},0);1"); time.sleep(.12)
def fields(n):
    move(SX - 3, SY); move(SX, SY)
    for i in range(2): js("vp.notify_button(0,C.BUTTON_PRIMARY,1);vp.notify_button(0,C.BUTTON_PRIMARY,0);1"); time.sleep(.08)
    time.sleep(.2); [key(c) for c in str(n)]; time.sleep(.5)
def opened():
    subprocess.Popen(["gnome-extensions", "prefs", "depth-gadget@hutsabode"], env={**os.environ, "GDK_BACKEND": "wayland"}); time.sleep(4.5)
W2 = "global.get_window_actors().map(a=>a.meta_window).find(w=>/Extensions/.test(w.get_wm_class()))"
move(300, 300); opened(); x, y, w, h = js(f"(()=>{{const q={W2}.get_frame_rect();return [q.x,q.y,q.width,q.height]}})()"); print(x, y, w, h); SX, SY = x + 541, y + 262
fields(250); check("typed 250: nothing changes", (val(), high()), (100, 32)); shot("p1")
key("Return"); time.sleep(.8); check("Enter", (val(), high()), (250, 80)); shot("p2")
fields(20); check("typed 20: nothing", (val(), high()), (250, 80)); shot("p3"); x, y = js(f"(()=>{{const q={W2}.get_frame_rect();return [q.x,q.y]}})()")
move(x + 188, y + 530); press(); time.sleep(.8); check("Apply", (val(), high()), (20, 32)); shot("p4")
fields(300); js(f"{W2}.delete(global.get_current_time());1"); time.sleep(1.5); check("closed without Apply", (val(), high()), (20, 32))
js(f"{G}._settings.reset('size');1"); time.sleep(.5); print("bad", sys.modules["common"].bad)
