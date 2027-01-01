# Real Kodi, full screen: how long until the button is there, and whether it can be clicked
from common import *
import os
env = {**os.environ, "GDK_BACKEND": "wayland"}
def button():
    return js("""(()=>{const f=Main.extensionManager.lookup('depth-gadget@hutsabode').stateObj._floating[0]; return [f.monitor.inFullscreen, f.holder.visible, f.holder.opacity, f.button.hover]})()""")
win("R", 200, 150, 700, 400, "red"); time.sleep(1); js("W('R').move_to_monitor(0); 1"); move(900, 500)
kodi = subprocess.Popen(["kodi", "--windowing=" + sys.argv[1], "--audio-backend=alsa"], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
t0 = time.time()
K = "global.get_window_actors().map(a=>a.meta_window).find(w=>/kodi/i.test((w.get_wm_class()??'')+w.title))"
while time.time() - t0 < 35 and not js(f"!!{K}"): time.sleep(.3)
time.sleep(8)
print("window", js(f"(()=>{{const w={K}; return w&&[w.get_wm_class(),w.get_client_type(),w.is_fullscreen(),w.get_monitor(),w.is_above(),w.get_frame_rect().width]}})()"), "button", button(), "pointer seen", js("global.backend.get_cursor_tracker().get_pointer_visible()"))
js("""(()=>{globalThis.T0=0; globalThis.D=[]; const f=Main.extensionManager.lookup('depth-gadget@hutsabode').stateObj._floating[0]; f.button.connect('notify::hover',()=>D.push(['hover',f.button.hover,(imports.gi.GLib.get_monotonic_time()-T0)/1000]));
f.holder.connect('notify::opacity',()=>{D.push(['opacity',f.holder.opacity,(imports.gi.GLib.get_monotonic_time()-T0)/1000]); const i=global.stage.connect('after-paint',()=>{global.stage.disconnect(i);D.push(['painted',(imports.gi.GLib.get_monotonic_time()-T0)/1000])})}); return 1})()""")
for i in range(3):
    move(900, 500); time.sleep(.5); js("D.length=0; T0=imports.gi.GLib.get_monotonic_time(); vp.notify_absolute_motion(0,1900,8); 1"); time.sleep(1); print(js("D"))
shot("kodi"); print("button", button()); press(); print("after a click in front:", js("order(0)+' '+keys()")); time.sleep(.5); press(); time.sleep(.5); print("again:", js("order(0)+' '+keys()"))
print(report()[-900:])
kodi.kill(); subprocess.run(["pkill", "-9", "kodi"])
for p in ps: p.kill()
