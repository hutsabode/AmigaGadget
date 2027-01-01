# A window like VV's (GTK 4, Wayland) that writes down each click and key it gets: vvwin.py TITLE
import sys, time, gi
gi.require_version("Gtk", "4.0"); gi.require_version("Gdk", "4.0")
from gi.repository import Gtk, GLib
t = sys.argv[1]; out = open(f"/tmp/got-{t}", "w", buffering=1)
def made(app):
    w = Gtk.ApplicationWindow(application=app, title=t, default_width=900, default_height=600)
    b = Gtk.Box(); w.set_child(b)
    g = Gtk.GestureClick(button=0); g.connect("pressed", lambda _g, n, x, y: (out.write("c"), out.flush())); g.connect("released", lambda *_: (out.write("r"), out.flush())); b.add_controller(g); b.set_hexpand(True)
    k = Gtk.EventControllerKey(); k.connect("key-pressed", lambda _k, v, *_: bool((out.write("k"), out.flush()) and False)); w.add_controller(k); w.present()
a = Gtk.Application(application_id=f"t.w{ord(t[0])}"); a.connect("activate", made); a.run([])
