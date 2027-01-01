# The button while the monitors change, and pictures for the README: real programs, one click after another
from common import *
import os
env = {**os.environ, "GDK_BACKEND": "wayland"}
# a monitor changes: the buttons have to be there right after
print(js("(()=>{let s='none'; const o=Main.extensionManager.lookup('depth-gadget@hutsabode').stateObj; const id=Main.layoutManager.connect('monitors-changed',()=>{Main.layoutManager.disconnect(id); s=o._floating.filter(f=>f.button.get_parent()).length+' '+o._inBars.filter(b=>!b.button._gone).length}); Main.layoutManager.emit('monitors-changed'); return s})()"))
time.sleep(1.2); print(report().split("What happened")[0][-700:], report().split("What happened")[1])
real = [subprocess.Popen(c, env=env, stdout=-3, stderr=-3) for c in (["gnome-calculator"], ["gnome-text-editor"], ["nautilus", "--new-window"])]; time.sleep(8)
js("""(()=>{const all=global.get_window_actors().map(a=>a.meta_window).filter(w=>!w.is_skip_taskbar()); all.forEach((w,i)=>{w.move_to_monitor(0); if(/calc/i.test(w.get_wm_class())) w.move_frame(true,760,260); else if(/nautilus/i.test(w.get_wm_class())) w.move_resize_frame(true,240,160,1200,720); else w.maximize()}); return 1})()"""); time.sleep(1)
move(1000, 700); move(1895, 14); time.sleep(.3)
for i in range(4): shot(f"s{i}"); press(); time.sleep(.4)
