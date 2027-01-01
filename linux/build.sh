#!/bin/sh
# Builds the package for Ubuntu and Debian, and the same extension as a zip for other systems with GNOME. Needs dpkg-deb, python3 and glib-compile-schemas.
set -e
cd "$(dirname "$0")"
V=$(python3 -c "import json; print(json.load(open('extension/metadata.json'))['version-name'])")
T=$(mktemp -d); E=$T/usr/share/gnome-shell/extensions/depth-gadget@hutsabode
mkdir -p "$E" ../dist "$T/DEBIAN"
cp -r extension/* "$E"; glib-compile-schemas --strict "$E/schemas"
install -Dm755 pkg/amigagadget "$T/usr/bin/amigagadget"
install -Dm644 pkg/amigagadget.desktop "$T/usr/share/applications/amigagadget.desktop"
install -Dm644 pkg/amigagadget-first.desktop "$T/etc/xdg/autostart/amigagadget-first.desktop"
install -Dm644 pkg/amigagadget.svg "$T/usr/share/icons/hicolor/scalable/apps/amigagadget.svg"
cp ../LICENSE "$E/LICENSE"
mkdir -p "$T/usr/share/doc/amigagadget"; printf 'AmigaGadget, copyright 2027 hutsabode\nhttps://github.com/hutsabode/AmigaGadget\n\nGPL-2.0-or-later. The text is in /usr/share/common-licenses/GPL-2.\n' > "$T/usr/share/doc/amigagadget/copyright"
chmod 644 "$T/usr/share/doc/amigagadget/copyright"
cat > "$T/DEBIAN/control" <<C
Package: amigagadget
Version: $V
Architecture: all
Maintainer: hutsabode <hutsabode@users.noreply.github.com>
Depends: gnome-shell (>= 46)
Recommends: zenity
Provides: depth-gadget
Conflicts: depth-gadget
Replaces: depth-gadget
Section: gnome
Priority: optional
Description: The Amiga's front/back button for your windows
 A button in the upper right corner of every screen, and one in the window list.
 Each click brings the next window of that screen to the front.
C
find "$T" -type d -exec chmod 755 {} +
dpkg-deb --root-owner-group --build "$T" ../dist/amigagadget_${V}_all.deb
(cd "$E" && python3 -m zipfile -c "$OLDPWD/../dist/AmigaGadget-$V-gnome.zip" *)
rm -rf "$T"
