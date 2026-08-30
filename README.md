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
This converts your clipboard content into a qr code (requires [kitty](https://github.com/kovidgoyal/kitty)). Made it cuz I got tired of sending links to myself via whatsapp.  
Usage: `uv run /path/to/pyscripts/clipboard-qr.py`  
You can alias it to `clip` or even add it to your hyprland config:
```lua
-- Special workspace
hl.workspace_rule({ 
    workspace = "special:qr-clipboard",
    on_created_empty = "kitty uv run /path/to/pyscripts/clipboard-qr.py",
    persistent = false,
    gaps_in = 0,
    gaps_out = 0
})
hl.bind(mainMod .. " + Q", hl.dsp.workspace.toggle_special("qr-clipboard"))

-- Window rules
hl.window_rule({
    name  = "qr-clipboard",
    match = {
        workspace = "special:qr-clipboard"
    },
    float = false,
    border_size = 0,
    rounding = 0
})
```
