# AmigaGadget

![Before: the calculator is in front. After one click on the button in the upper right corner: the file manager is in front](pictures/before-after.png)

**The Amiga's front/back button, for Linux and Windows.** Each click sends the window in front to the back, and the next window of that screen is in front and has the keyboard.
Click on at the same spot to go through all windows, fifty or more, in a steady order.

*A fan project. It has no connection with the owners of the Amiga name.*

![Three clicks: the calculator, the file manager and the text editor come to the front](pictures/clicks.gif)

## Download

| System | File | How |
|---|---|---|
| Ubuntu 24.04 or newer, Debian 13 | [amigagadget_1.0.5_all.deb](https://github.com/hutsabode/AmigaGadget/raw/main/download/amigagadget_1.0.5_all.deb) | `sudo apt install ./amigagadget_*_all.deb`, then sign out and in once |
| Other Linux with GNOME 46 or newer | [AmigaGadget-1.0.5-gnome.zip](https://github.com/hutsabode/AmigaGadget/raw/main/download/AmigaGadget-1.0.5-gnome.zip) | `gnome-extensions install AmigaGadget-*-gnome.zip`, sign out and in once, then `gnome-extensions enable depth-gadget@hutsabode` |
| Windows 10 and 11 | [AmigaGadget-1.0.5-windows.zip](https://github.com/hutsabode/AmigaGadget/raw/main/download/AmigaGadget-1.0.5-windows.zip) | Unpack it where it may stay, and start *AmigaGadget.exe* |

The Windows program has no paid signature, so Windows may warn about it. You can check the file against [SHA256SUMS](download/SHA256SUMS), or build it yourself.

If you have version 1.0.1 or older, when it was called Depth Gadget: just install this one. It takes the place of the old one and keeps your settings. In Windows, you can delete the old file then.

## Where the button is

- **In the upper right corner of every screen.** In GNOME it is at the right end of the top bar. Elsewhere it is left of the buttons of full-size windows, so that it covers none of them.
  It needs no bar or taskbar.
- **In the window list:** the Windows taskbar, [Dash to Panel](https://github.com/home-sweet-gnome/dash-to-panel), or GNOME's own Window List.
- **Over full-screen programs,** such as a film, it is invisible until the mouse comes to its place.

Minimized windows, and windows that are always on top, are left out. A dialog goes with its window.

**Right-click the button** for the settings: which buttons, their size, and how far from the edge. They count when you press **Apply**, or Enter in a field. A larger button makes GNOME's top bar higher, and rises above a bar at the bottom.

![Settings in Windows](pictures/windows.jpg)

## If something is wrong

Right-click the button, press **Copy**, and paste the text into a [new issue](https://github.com/hutsabode/AmigaGadget/issues/new). It has the names of your programs and extensions, but no window titles.

- A window in Windows doesn't go to the back: its program runs as administrator. Run AmigaGadget as administrator, too.
- It works in GNOME on Wayland, not on other Linux desktops such as KDE. There, only the desktop itself can change the order of windows.

## Remove

- Ubuntu: `sudo apt remove amigagadget`. With the zip: `gnome-extensions uninstall depth-gadget@hutsabode`.
- Windows: untick *Start with Windows*, press *Apply* and then *Quit*, and delete the file.

## Build

Both build on Linux, and the results are in `dist/`:

    linux/build.sh      # needs dpkg-deb, python3 and glib-compile-schemas
    windows/build.sh    # needs gcc-mingw-w64-x86-64

GitHub builds both after each change and tries the Windows program with real clicks on Windows Server 2022 and 2025. `linux/tests` holds the scripts for a simulated GNOME 50.
GNOME 46 to 49 have not been tried yet.

## Thanks

To the makers of the Amiga's Workbench.

## Licence

GPL 2 or later, see [LICENSE](LICENSE). Copyright 2027 hutsabode.
