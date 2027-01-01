# dgk.sh "EXTENSIONS" size_distance.py
# The size on every button: GNOME's bar and Dash to Panel at the bottom, or the Window List
from common import *
import os
G = "Main.extensionManager.lookup('depth-gadget@hutsabode').stateObj"
def put(key, v): js(f"{G}._settings.set_{'boolean' if isinstance(v, bool) else 'int'}('{key}',{json.dumps(v)}); 1"); time.sleep(.7)
def sizes(): return js(f"({G}._inBars.map(o=>[o.what,...o.button.get_transformed_position().map(Math.round),...o.button.get_transformed_size().map(Math.round),o.button.mapped]))")
win("R", 200, 300, 700, 400, "red"); win("S", 200, 300, 700, 400, "red"); time.sleep(1.5); js("for(const t of 'RS'){W(t).move_to_monitor(0);W(t).maximize()};1"); time.sleep(1)
top = lambda: js("[Main.panel.height, W('R').get_frame_rect().y]")
put('size', 100); base = top(); print(base, sizes())
for d in (0, 240, 100, 1000, 0):
    put('bar-distance', d); got = [1920 - x - w for what, x, y, w, h, m in sizes() if what == 'corner']; check(f'distance {d}', got, [d]); d == 240 and shot('dist')
for v in (175, 50, 100, 250):
    put("size", v); print(v, top(), sizes()); shot(f"z{v}")
    if 100 <= v < 500: check("bar height", top(), [round(base[0] * max(v / 100, 1)), round(base[1] * max(v / 100, 1))])
    for what, x, y, w, h, m in sizes():
        if x > 1920: continue
        for px, py in ((x + 2, y + 2), (x + w - 2, y + h - 2)):        # both far corners take the click, also where the button is higher than its bar
            a = js("order(0)"); move(900, 500); move(px, py); press(); check(f"{v} {what} click at {px},{py}", js("order(0)") != a, True) if js(f"global.stage.get_actor_at_pos(C.PickMode.REACTIVE,{px},{py})?.name") == 'depth-gadget' else print('NOT the button there:', v, what, px, py, js(f"String(global.stage.get_actor_at_pos(C.PickMode.REACTIVE,{px},{py}))"))
for v in (1, 2000):
    put("size", v); print(v, top(), sizes())
put("size", 175)
put("grow", False); print("no growing", top(), sizes()); check("bar has its own height", top(), base); put("grow", True)
js("W('R').make_fullscreen();W('S').make_fullscreen();1"); time.sleep(1); print(bus.call_sync("org.gnome.Shell", "/org/gnome/Shell/Extensions/DepthGadget", "org.gnome.Shell.Extensions.DepthGadget", "Sizes", None, None, 0, 3000, None).unpack())
js("W('R').unmake_fullscreen();W('S').unmake_fullscreen();1"); time.sleep(.6)
js('Main.layoutManager.uiGroup.get_children().length')
# the settings window, by keyboard as a person does it
js("globalThis.vk=C.get_default_backend().get_default_seat().create_virtual_device(C.InputDeviceType.KEYBOARD_DEVICE);1")
def key(k): js(f"vk.notify_keyval(0,C.KEY_{k},1);vk.notify_keyval(0,C.KEY_{k},0);1"); time.sleep(.15)
val = lambda: js(f"{G}._settings.get_int('size')")
subprocess.Popen(["gnome-extensions", "prefs", "depth-gadget@hutsabode"], env={**os.environ, "GDK_BACKEND": "wayland"}); time.sleep(5)
for i in range(12):
    key("Tab")
    if i == 11: break
W2="global.get_window_actors().map(a=>a.meta_window).find(w=>/Extensions/.test(w.get_wm_class()))"
r=js(f"(()=>{{const q={W2}.get_frame_rect();return [q.x,q.y,q.width,q.height]}})()"); print("settings window", r)
js("Main.extensionManager.disableExtension('depth-gadget@hutsabode');1"); time.sleep(1); check("turned off: bar", top(), base); print("bad", sys.modules["common"].bad)
