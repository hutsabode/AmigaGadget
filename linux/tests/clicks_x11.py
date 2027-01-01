# The same window in GTK 3 as an X11 program: vvwin3.py TITLE
import sys, gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, Gdk
t = sys.argv[1]; out = open(f"/tmp/got-{t}", "w")
def put(c): out.write(c); out.flush()
w = Gtk.Window(title=t); w.set_default_size(900, 600); e = Gtk.EventBox(); w.add(e)
e.add_events(Gdk.EventMask.BUTTON_PRESS_MASK | Gdk.EventMask.BUTTON_RELEASE_MASK)
e.connect("button-press-event", lambda _w, v: v.type == Gdk.EventType.BUTTON_PRESS and put("c")); e.connect("button-release-event", lambda *_: put("r")); w.connect("key-press-event", lambda *_: put("k")); w.show_all(); Gtk.main()
