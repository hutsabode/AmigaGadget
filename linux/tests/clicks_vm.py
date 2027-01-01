# dgk.sh "EXTENSIONS" clicks_vm.py, with virtual-virtman's extension. # A VM's monitor: both gadgets there. This plays virtual-virtman: it lends Meta-N, tells the VM's windows with Covers, and hears what the mouse would do in the VM
from common import *
V = ("org.gnome.Shell", "/org/virtmenu/Windows", "org.virtmenu.Windows")
def vv(m, v=None): return bus.call_sync(*V, m, v, None, 0, 3000, None).unpack()
heard = []
bus.signal_subscribe(None, V[2], None, V[1], None, 0, lambda *a: heard.append((a[4], a[5].unpack())))
def settle(t=.4):
    end = time.time() + t
    while time.time() < end: GLib.MainContext.default().iteration(False); time.sleep(.005)
def vm(x, y, click=True):
    "what the VM gets of a move to this place on its monitor, and of a click there"
    settle(.1); heard.clear(); move(X + x - 40, Y + y + 90); move(X + x, Y + y); settle(.2)
    moves = [a for s, a in heard if s == "Input" and a[1] == 1]; n = bool(moves and abs(moves[-1][2] - x) < 2 and abs(moves[-1][3] - y) < 2)
    if click: heard.clear(); press(); settle(.2); return n, len([a for s, a in heard if s == "Input" and a[1] == 3]) == 2
    return n
f = f"""Main.extensionManager.lookup('depth-gadget@hutsabode').stateObj._floating.find(f=>f.connector.startsWith('Meta-')&&f.connector==='%s')"""
mons = js("Main.layoutManager.monitors.map(m=>[m.index,m.x,m.y,m.width,m.height,Main.extensionManager.lookup('depth-gadget@hutsabode').stateObj._connector(m)])"); print(mons)
I, X, Y, WI, HE, NAME = mons[-1]; f = f % NAME
seen = lambda: js(f"(()=>{{const o={f}; return [o.holder.visible, o.button.reactive, {X+WI}-Math.round(o.button.get_transformed_position()[0])-o.wide]}})()")
covers = lambda *p: (vv("Covers", GLib.Variant("(sba(iiii))", (NAME, True, list(p)))), settle(.3))
print("lent", vv("Lend", GLib.Variant("(sb)", (NAME, True)))); settle(1)
B = WI - 266                                    # the middle of the VM's own button at 100 %: 52 x 34, 240 from the right
if sys.argv[1:] == ["old"]: print("the VM gets move, click:", vm(B, 15), "beside it:", vm(B - 200, 15)); raise SystemExit
check("no window here: button", seen()[0], False); check("the VM gets the mouse on its button", vm(B, 15), (True, True))
win("R", 200, 300, 700, 400, "red"); time.sleep(1); js(f"W('R').move_to_monitor({I}); 1"); settle(.8)
check("a window here: button beside the VM's", seen(), [True, True, 304]); covers((WI - 292, 0, 52, 34))
check("the VM still gets its own button", vm(B, 15), (True, True)); check("ours gets its own click", vm(WI - 330, 15)[1], False); print(report().split("What happened")[1][-200:])
for p, (w, h) in ((125, (65, 42)), (150, (78, 51)), (200, (104, 68))):
    x = WI - 240 * p // 100 - w; covers((x, 0, w, h)); check(f"VM at {p} %: every edge of its button", [vm(a, b) for a in (x + 2, x + w - 2) for b in (2, h - 2)], [(True, True)] * 4); print("   ours", seen())
was = seen()
covers((0, 0, WI, HE)); check("a full-size window of the VM over ours: mouse goes through", (seen()[1], vm(WI - was[2] - 20, 15)), (False, (True, True)))
covers(); check("it is gone: ours works again", (seen()[1], vm(WI - was[2] - 20, 15)[1]), (True, False))
js("Main.layoutManager.emit('monitors-changed'); 1"); settle(1.5); check("the place stays when monitors change", seen(), was)
js("W('R').minimize(); 1"); settle(.8); check("minimized: button gone", seen()[0], False); js("W('R').unminimize(); 1"); settle(.8); check("back", seen()[0], True)
js("W('R').make_fullscreen(); 1"); settle(.8); print("full screen", seen(), report().split("What happened")[0][-500:])
js("W('R').unmake_fullscreen(); 1"); settle(.5)
ps[0].kill(); settle(1); check("closed: button gone", seen()[0], False); check("the VM has the corner again", vm(WI - was[2] - 20, 15), (True, True))
print("bad", bad)
