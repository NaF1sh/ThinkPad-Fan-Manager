import tkinter as tk
from tkinter import messagebox
import os
import math
from collections import deque

# File Paths
FAN_PATH = "/proc/acpi/ibm/fan"
THERMAL_PATH = "/proc/acpi/ibm/thermal"

# Professional Color Palette (ThinkPad Style)
COLOR_BG = "#1F1F1F"        # Dark Grey Matte
COLOR_PANEL = "#2B2B2B"     # Slightly lighter panel
COLOR_TEXT_MAIN = "#FFFFFF" # White
COLOR_TEXT_SUB = "#AAAAAA"  # Grey text
COLOR_ACCENT = "#E22B2B"    # ThinkPad Red
COLOR_ACTIVE_BTN = "#E22B2B"
COLOR_PASSIVE_BTN = "#444444"
COLOR_GRAPH_LINE = "#E22B2B"
COLOR_GRID = "#333333"

# Typography
FONT_MAIN = ("Helvetica", 10)
FONT_BOLD = ("Helvetica", 10, "bold")
FONT_HEADER = ("Helvetica", 18, "bold")
FONT_BIG = ("Helvetica", 40, "bold")

class ProfessionalButton(tk.Canvas):
    def __init__(self, parent, width, height, text, command, bg_color=COLOR_PASSIVE_BTN, fg_color=COLOR_TEXT_MAIN):
        tk.Canvas.__init__(self, parent, width=width, height=height, bg=parent["bg"], highlightthickness=0)
        self.command = command
        self.text = text
        self.bg_color = bg_color
        self.fg_color = fg_color
        self.base_bg = bg_color
        self.width = width
        self.height = height
        
        self.bind("<Button-1>", self._on_click)
        self.bind("<Enter>", self._on_hover)
        self.bind("<Leave>", self._on_leave)
        
        self.draw()

    def draw(self):
        self.delete("all")
        # Professional rounded rectangle (radius 4)
        r = 4
        self.create_polygon(
            r, 0, self.width-r, 0, self.width, r, self.width, self.height-r,
            self.width-r, self.height, r, self.height, 0, self.height-r, 0, r,
            fill=self.bg_color, outline=""
        )
        self.create_text(self.width/2, self.height/2, text=self.text, fill=self.fg_color, font=FONT_BOLD)

    def _on_click(self, e):
        if self.command: self.command()
    
    def _on_hover(self, e):
        # Subtle lighten
        self.bg_color = self._lighten(self.base_bg, 20)
        self.draw()

    def _on_leave(self, e):
        self.bg_color = self.base_bg
        self.draw()
        
    def _lighten(self, hex_col, amount):
        # Helper to lighten hex
        hex_col = hex_col.lstrip('#')
        r, g, b = int(hex_col[:2], 16), int(hex_col[2:4], 16), int(hex_col[4:], 16)
        return "#%02x%02x%02x" % (min(255, r+amount), min(255, g+amount), min(255, b+amount))
        
    def set_active(self, is_active):
        if is_active:
            self.base_bg = COLOR_ACCENT
        else:
            self.base_bg = COLOR_PASSIVE_BTN
        self.bg_color = self.base_bg
        self.draw()

class ProFanApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ThinkPad Fan Manager")
        self.root.geometry("700x500")
        self.root.configure(bg=COLOR_BG)
        self.root.resizable(False, False)
        
        self.running = True
        self.temp_history = deque([0]*100, maxlen=100)
        
        self.setup_ui()
        self.update_loop() # Start loop

    def setup_ui(self):
        # Layout: Left Sidebar (Controls), Right Main (Graphs/Stats)
        
        # --- Sidebar ---
        self.sidebar = tk.Frame(self.root, bg=COLOR_PANEL, width=220)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)
        
        # Logo Area
        tk.Label(self.sidebar, text="ThinkPad\nFan Manager", font=FONT_HEADER, fg=COLOR_TEXT_MAIN, bg=COLOR_PANEL, justify="left").pack(anchor="w", padx=20, pady=30)
        
        # Primary Controls
        tk.Label(self.sidebar, text="MODE SELECT", font=FONT_BOLD, fg=COLOR_TEXT_SUB, bg=COLOR_PANEL).pack(anchor="w", padx=20, pady=(10,5))
        
        self.btn_auto = ProfessionalButton(self.sidebar, 180, 40, "AUTO (BIOS)", self.set_auto)
        self.btn_auto.pack(pady=5)
        
        self.btn_full = ProfessionalButton(self.sidebar, 180, 40, "MAX TURBO", self.set_full)
        self.btn_full.pack(pady=5)
        
        # Manual Levels Grid
        tk.Label(self.sidebar, text="MANUAL SPEED", font=FONT_BOLD, fg=COLOR_TEXT_SUB, bg=COLOR_PANEL).pack(anchor="w", padx=20, pady=(30,5))
        
        level_frame = tk.Frame(self.sidebar, bg=COLOR_PANEL)
        level_frame.pack(padx=20)
        
        self.level_btns = []
        for i in range(8):
            btn = ProfessionalButton(level_frame, 40, 35, str(i), lambda x=i: self.set_level(x))
            r, c = divmod(i, 4)
            btn.grid(row=r, column=c, padx=2, pady=2)
            self.level_btns.append(btn)


        # --- Main Content ---
        self.main = tk.Frame(self.root, bg=COLOR_BG)
        self.main.pack(side="right", fill="both", expand=True, padx=30, pady=30)
        
        # Top Stats Row
        stats_frame = tk.Frame(self.main, bg=COLOR_BG)
        stats_frame.pack(fill="x")
        
        # RPM Card
        self.rpm_frame = tk.Frame(stats_frame, bg=COLOR_BG)
        self.rpm_frame.pack(side="left")
        tk.Label(self.rpm_frame, text="FAN SPEED", font=FONT_BOLD, fg=COLOR_TEXT_SUB, bg=COLOR_BG).pack(anchor="w")
        self.lbl_rpm = tk.Label(self.rpm_frame, text="----", font=FONT_BIG, fg=COLOR_TEXT_MAIN, bg=COLOR_BG)
        self.lbl_rpm.pack(anchor="w")
        tk.Label(self.rpm_frame, text="RPM", font=FONT_MAIN, fg=COLOR_TEXT_SUB, bg=COLOR_BG).pack(anchor="w")
        
        # Temp Card
        self.temp_frame = tk.Frame(stats_frame, bg=COLOR_BG)
        self.temp_frame.pack(side="right")
        tk.Label(self.temp_frame, text="CPU TEMP", font=FONT_BOLD, fg=COLOR_TEXT_SUB, bg=COLOR_BG).pack(anchor="e")
        self.lbl_temp = tk.Label(self.temp_frame, text="--°", font=FONT_BIG, fg=COLOR_TEXT_MAIN, bg=COLOR_BG)
        self.lbl_temp.pack(anchor="e")
        tk.Label(self.temp_frame, text="CELSIUS", font=FONT_MAIN, fg=COLOR_TEXT_SUB, bg=COLOR_BG).pack(anchor="e")
        
        # Separator
        tk.Frame(self.main, bg=COLOR_PANEL, height=2).pack(fill="x", pady=20)
        
        # Graph Area
        tk.Label(self.main, text="TEMPERATURE HISTORY", font=FONT_BOLD, fg=COLOR_TEXT_SUB, bg=COLOR_BG).pack(anchor="w")
        
        self.graph = tk.Canvas(self.main, bg=COLOR_BG, highlightthickness=0, height=200)
        self.graph.pack(fill="x", pady=10)
        
        # Status Bar
        self.lbl_status = tk.Label(self.main, text="Status: Ready", font=FONT_MAIN, fg=COLOR_TEXT_SUB, bg=COLOR_BG)
        self.lbl_status.pack(side="bottom", anchor="w")

    def draw_graph(self):
        self.graph.delete("all")
        w = self.graph.winfo_width()
        h = self.graph.winfo_height()
        
        if w < 10: return
        
        # Grid lines
        for i in range(5):
            y = h - (h * (i/4))
            self.graph.create_line(0, y, w, y, fill=COLOR_GRID, dash=(2,4))
            
        # Plot
        min_t, max_t = 30, 90
        points = []
        for i, t in enumerate(self.temp_history):
            if t == 0: continue
            x = (i / 99) * w
            # Normalize t between min_t and max_t
            normalized = (t - min_t) / (max_t - min_t)
            normalized = max(0, min(1, normalized))
            y = h - (normalized * h)
            points.append(x)
            points.append(y)
            
        if len(points) >= 4:
            self.graph.create_line(points, fill=COLOR_GRAPH_LINE, width=2, smooth=True)
            # Fill area below? (Optional polish: polygon)
            points.append(points[-2]) # x
            points.append(h)          # bottom
            points.append(points[0])  # first x
            points.append(h)          # bottom
            # self.graph.create_polygon(points, fill="#221111", outline="") # Subtle red tint

    def update_loop(self):
        if not self.running: return
        
        # 1. Read Data
        rpm, level, temp = self.read_sensors()
        self.temp_history.append(temp)
        
        # 2. Update Labels
        self.lbl_rpm.config(text=str(rpm))
        self.lbl_temp.config(text=f"{temp}°")
        
        # 3. Update Buttons State
        self.btn_auto.set_active(level == "auto")
        self.btn_full.set_active(level == "disengaged")
        
        try:
            lvl_idx = int(level)
            for i, btn in enumerate(self.level_btns):
                btn.set_active(i == lvl_idx)
        except:
             for btn in self.level_btns: btn.set_active(False)

        # 4. Draw Graph
        self.draw_graph()
        
        self.root.after(1000, self.update_loop)

    def read_sensors(self):
        r, l, t = 0, "auto", 0
        try:
            with open(FAN_PATH, "r") as f:
                for line in f:
                    if "speed:" in line: r = int(line.split()[1])
                    if "level:" in line: l = line.split()[1]
        except: pass
        
        try:
            with open(THERMAL_PATH, "r") as f:
                t = int(f.read().split(":")[1].split()[0])
        except: pass
        return r, l, t

    def write_cmd(self, cmd):
        try:
            with open(FAN_PATH, "w") as f:
                f.write(cmd)
            self.lbl_status.config(text=f"Last Command: {cmd} (Success)")
        except:
            self.lbl_status.config(text=f"Last Command: {cmd} (Failed - Root Required)")

    def set_auto(self): self.write_cmd("level auto")
    def set_full(self): self.write_cmd("level disengaged")
    def set_level(self, i): self.write_cmd(f"level {i}")

if __name__ == "__main__":
    if not os.path.exists(FAN_PATH):
        print("Demo Mode")
    root = tk.Tk()
    app = ProFanApp(root)
    root.mainloop()
