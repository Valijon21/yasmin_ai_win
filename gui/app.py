import customtkinter as ctk
from typing import Callable
from core import config

class SettingsWindow(ctk.CTkToplevel):
    def __init__(self, parent, on_save: Callable):
        super().__init__(parent)
        self.title("Sozlamalar")
        self.geometry("400x300")
        self.resizable(False, False)
        # Center the window
        self.update_idletasks()
        try:
            x = parent.winfo_x() + (parent.winfo_width() - 400) // 2
            y = parent.winfo_y() + (parent.winfo_height() - 300) // 2
            self.geometry(f"+{x}+{y}")
        except:
            pass
        self.on_save = on_save

        self.api_label = ctk.CTkLabel(self, text="Gemini API Kaliti:")
        self.api_label.pack(pady=(20, 5))
        self.api_entry = ctk.CTkEntry(self, width=300, show="*")
        self.api_entry.pack(pady=5)
        self.api_entry.insert(0, config.get_api_key())
        
        self.save_btn = ctk.CTkButton(self, text="Saqlash", command=self.save_settings, fg_color="#2b9348", hover_color="#007f5f")
        self.save_btn.pack(pady=30)
        
    def save_settings(self):
        new_api_key = self.api_entry.get().strip()
        config.set_api_key(new_api_key)
        self.on_save(new_api_key)
        self.destroy()

class ChatBubble(ctk.CTkFrame):
    def __init__(self, master, message: str, sender: str):
        is_user = (sender == "Siz" or sender == "Foydalanuvchi")
        # Exact colors from mockup: User is dark blue, system is grey
        fg_col = "#0b2e59" if is_user else "#2c2c2e"
        align = "e" if is_user else "w"
        
        super().__init__(master, fg_color="transparent")
        self.grid_columnconfigure(0, weight=1)
        
        bubble_frame = ctk.CTkFrame(self, fg_color=fg_col, corner_radius=10)
        
        # Calculate dynamic text height using a basic heuristic
        lines = (len(message) // 40) + 1
        msg_box = ctk.CTkTextbox(bubble_frame, font=ctk.CTkFont(size=13), fg_color="transparent",
                                 text_color="white", wrap="word", height=lines*22 + 10, width=min(len(message)*8 + 20, 350))
        msg_box.insert("0.0", message)
        msg_box.configure(state="disabled")
        msg_box.pack(padx=10, pady=5)
        
        bubble_frame.grid(row=0, column=0, sticky=align, padx=10, pady=5)

class JarvisApp(ctk.CTk):
    def __init__(self, on_api_key_update: Callable):
        super().__init__()
        
        self.title("Yasmina AI Asistanti")
        self.geometry("900x600")
        self.minsize(800, 500)
        
        ctk.set_appearance_mode("dark")
        
        self.on_api_key_update = on_api_key_update
        
        # Grid layout (1x2)
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        
        # === MOCKUP SIDEBAR === 
        # A dark grey frame resembling the image's left pane
        self.sidebar_frame = ctk.CTkFrame(self, width=220, corner_radius=0, fg_color="#181818")
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(7, weight=1) # spacer
        
        self.menu_label = ctk.CTkLabel(self.sidebar_frame, text="Tezkor amallar", text_color="gray", font=ctk.CTkFont(size=12))
        self.menu_label.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="w")
        
        # Custom button style generator to match the image's outline rounded buttons
        def create_btn(row, text, icon=""):
            btn = ctk.CTkButton(self.sidebar_frame, text=f"{icon}  {text}",
                                anchor="w", fg_color="transparent", border_width=1, border_color="#333333",
                                hover_color="#2c2c2e", text_color="white", corner_radius=15)
            btn.grid(row=row, column=0, padx=15, pady=5, sticky="ew")
            return btn
        
        self.btn1 = create_btn(1, "Fayl ochish", "📁")
        self.btn2 = create_btn(2, "Diktovka boshlash", "🎤")
        self.btn3 = create_btn(3, "Veb qidiruv", "🌐")
        self.btn4 = create_btn(4, "Musiqa", "🎵")
        self.btn5 = create_btn(5, "Sahifani saqlash", "📄")
        
        self.settings_btn = create_btn(8, "Sozlamalar", "⚙️")
        self.settings_btn.configure(command=self.open_settings)
        self.settings_btn.grid(pady=(10, 20)) # extra padding at bottom
        
        # === MAIN CONTENT ===
        self.main_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="#0e0e0e")
        self.main_frame.grid(row=0, column=1, sticky="nsew")
        self.main_frame.grid_rowconfigure(1, weight=1)
        self.main_frame.grid_columnconfigure(0, weight=1)
        
        # Status Header matching mockup
        self.header_frame = ctk.CTkFrame(self.main_frame, fg_color="#181818", corner_radius=10, height=50)
        self.header_frame.grid(row=0, column=0, padx=15, pady=(15, 5), sticky="ew")
        self.header_frame.grid_columnconfigure(1, weight=1)
        
        self.status_dot = ctk.CTkLabel(self.header_frame, text="●", text_color="#00ff00", width=10, font=ctk.CTkFont(size=14))
        self.status_dot.grid(row=0, column=0, padx=(15, 5), pady=10)
        self.status_label = ctk.CTkLabel(self.header_frame, text="Onlayn • Gemini ulangan", text_color="gray", font=ctk.CTkFont(size=12))
        self.status_label.grid(row=0, column=1, sticky="w", pady=10)
        # Visualizer canvas
        self.visualizer = ctk.CTkCanvas(self.header_frame, width=100, height=30, bg="#181818", highlightthickness=0)
        self.visualizer.grid(row=0, column=2, padx=10, pady=10, sticky="e")
        
        self.mic_btn = ctk.CTkButton(self.header_frame, text="🎙️", width=40, fg_color="#2b5278", hover_color="#007f5f", corner_radius=20, command=self.on_mic_click)
        self.mic_btn.grid(row=0, column=3, padx=15, pady=10)
        
        self.is_recording = False
        self.rect_ids = []
        self.draw_visualizer()
        
        # Chat History
        self.chat_area = ctk.CTkScrollableFrame(self.main_frame, fg_color="transparent")
        self.chat_area.grid(row=1, column=0, sticky="nsew", padx=10, pady=5)
        self.chat_area.grid_columnconfigure(0, weight=1)
        
        # Bottom Input Bar
        self.input_frame = ctk.CTkFrame(self.main_frame, fg_color="#181818", corner_radius=25, height=50)
        self.input_frame.grid(row=2, column=0, padx=15, pady=(5, 15), sticky="ew")
        self.input_frame.grid_columnconfigure(0, weight=1)
        
        self.input_entry = ctk.CTkEntry(self.input_frame, placeholder_text="Buyruq yozing yoki mikrofonni bosing...",
                                        fg_color="transparent", border_width=0, corner_radius=25)
        self.input_entry.grid(row=0, column=0, padx=20, pady=5, sticky="ew")
        
        self.send_btn = ctk.CTkButton(self.input_frame, text="➤", width=40, fg_color="transparent", hover_color="#2c2c2e", text_color="white", corner_radius=20, command=self.on_send)
        self.send_btn.grid(row=0, column=1, padx=(0, 10), pady=5)
        
        self.input_entry.bind("<Return>", lambda event: self.on_send())
        
    def on_send(self):
        text = self.input_entry.get().strip()
        if text:
            # Publish local GUI event to trigger main logic loop
            from core.event_bus import event_bus
            event_bus.publish("GUI_USER_INPUT", text)
            self.add_log(text, "Siz")
            self.input_entry.delete(0, 'end')
            
    def add_log(self, text: str, sender: str = "System"):
        if sender == "System":
            sys_lbl = ctk.CTkLabel(self.chat_area, text=f"--- {text} ---", text_color="gray", font=ctk.CTkFont(size=11))
            sys_lbl.grid(column=0, pady=10, sticky="ew")
        else:
            bubble = ChatBubble(self.chat_area, message=text, sender=sender)
            bubble.grid(column=0, sticky="ew", pady=2)
            
        self.update_idletasks()
        try:
            self.chat_area._parent_canvas.yview_moveto(1.0)
        except:
            pass
        
    def update_status(self, text: str, mode: str = "normal"):
        self.status_label.configure(text=text)
        if mode == "active":
            self.status_dot.configure(text_color="#00ff00")
            self.mic_btn.configure(fg_color="#00ff00") 
            self.is_recording = True
        elif mode == "warning":
            self.status_dot.configure(text_color="#fca311")
            self.mic_btn.configure(fg_color="#2b5278")
            self.is_recording = False
            self.reset_visualizer()
        elif mode == "error":
            self.status_dot.configure(text_color="#d62828")
            self.is_recording = False
            self.reset_visualizer()
        else:
            self.status_dot.configure(text_color="gray")
            self.mic_btn.configure(fg_color="#2b5278")
            self.is_recording = False
            self.reset_visualizer()
            
    def open_settings(self):
        SettingsWindow(self, self.on_api_key_update)

    def draw_visualizer(self):
        self.visualizer.delete("all")
        self.rect_ids = []
        bar_count = 8
        bar_width = 4
        bar_gap = 3
        start_x = (100 - (bar_count * bar_width + (bar_count - 1) * bar_gap)) // 2
        for i in range(bar_count):
            x0 = start_x + i * (bar_width + bar_gap)
            x1 = x0 + bar_width
            rect = self.visualizer.create_rectangle(x0, 13, x1, 17, fill="#888888", outline="")
            self.rect_ids.append(rect)

    def reset_visualizer(self):
        for rect_id in self.rect_ids:
            try:
                coords = self.visualizer.coords(rect_id)
                if coords:
                    self.visualizer.coords(rect_id, coords[0], 13, coords[2], 17)
                    self.visualizer.itemconfig(rect_id, fill="#888888")
            except:
                pass

    def update_volume(self, volume: float):
        if not self.is_recording:
            return
        import random
        for i, rect_id in enumerate(self.rect_ids):
            try:
                scale = 0.4 + 0.6 * random.random()
                height = int(volume * 22 * scale) + 4
                height = min(max(height, 4), 26)
                
                y0 = 15 - height // 2
                y1 = 15 + height // 2
                
                color = "#00ff7f" if volume > 0.4 else "#1e90ff"
                
                coords = self.visualizer.coords(rect_id)
                if coords:
                    self.visualizer.coords(rect_id, coords[0], y0, coords[2], y1)
                    self.visualizer.itemconfig(rect_id, fill=color)
            except:
                pass

    def on_mic_click(self):
        from core.event_bus import event_bus
        event_bus.publish("GUI_MIC_CLICK", {})
