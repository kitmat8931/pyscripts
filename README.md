# Scripts
Useful scripts I'm making for quality of life improvements.

#### run-cpp-c.py
Compiles and runs any c/cpp file.
Usage: `uv run run-cpp-c.py file.cpp`  
I recommend aliasing it to `pyc`

#### battery-daemon.py
I like a minimalist setup, so I don't have any waybars/quickshells. However, it's not amazing when my battery dies cuz I forgot to plug in, so I made a daemon that notifies me when my battery falls below 5%. 
You can add it to your hyprland config via:
```lua
hl.on("hyprland.start", function()
    hl.exec_cmd("uv run /path/to/pyscripts/battery-daemon.py")
end)
```

#### clipboard-qr.py
This converts your clipboard content into a qr code (requires a terminal that can display images). Made it cuz I got tired of sending links to myself via whatsapp.
I recommend aliasing it to `clip`