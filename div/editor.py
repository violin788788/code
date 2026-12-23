import os
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from tkinterdnd2 import DND_FILES, TkinterDnD
from PIL import Image, ImageTk
from moviepy.editor import VideoFileClip, concatenate_videoclips


THUMB_SIZE = (96, 54)  # 16:9 thumbnail dimensions


class ClipItem:
    """Stores metadata, thumbnail, and trim points for each dropped video."""

    def __init__(self, path, photo=None):
        self.path = path
        self.name = os.path.basename(path)
        self.photo = photo  # Keep a reference so Tkinter doesn't garbage-collect it
        self.start = 0.0
        self.end = None  # None means full duration


def generate_thumbnail(path, size=THUMB_SIZE):
    """Extract a frame near the start (or 0s for short clips) and resize to a PhotoImage."""
    clip = None
    try:
        clip = VideoFileClip(path)
        t = min(1.0, max(0.0, (clip.duration or 0.0) * 0.1))
        frame = clip.get_frame(t)
        img = Image.fromarray(frame).convert("RGB")
        img.thumbnail(size, Image.Resampling.LANCZOS)

        # Pad onto a uniform dark box so every row aligns cleanly
        canvas_img = Image.new("RGB", size, (25, 25, 25))
        offset = ((size[0] - img.width) // 2, (size[1] - img.height) // 2)
        canvas_img.paste(img, offset)
        return ImageTk.PhotoImage(canvas_img)
    except Exception:
        return None
    finally:
        if clip is not None:
            clip.close()


class MP4EditorApp(TkinterDnD.Tk):
    def __init__(self):
        super().__init__()
        self.title("Drag & Drop MP4 Editor")
        self.geometry("680x540")
        self.minsize(560, 440)

        self.clips = []
        self.selected_idx = None
        self.row_widgets = []
        self._build_ui()

    def _build_ui(self):
        # Drop Zone / Scrollable Thumbnail Clip List
        top_frame = ttk.LabelFrame(self, text="Clips (Drag & Drop MP4 files here)")
        top_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.canvas = tk.Canvas(top_frame, highlightthickness=0)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(5, 0), pady=5)

        scrollbar = ttk.Scrollbar(top_frame, orient=tk.VERTICAL, command=self.canvas.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=5)
        self.canvas.configure(yscrollcommand=scrollbar.set)

        self.cards_container = ttk.Frame(self.canvas)
        self.canvas_window = self.canvas.create_window((0, 0), window=self.cards_container, anchor="nw")

        self.cards_container.bind("<Configure>", self._on_container_configure)
        self.canvas.bind("<Configure>", self._on_canvas_configure)

        # Enable Drag & Drop on both the canvas and inner container
        for widget in (self.canvas, self.cards_container):
            widget.drop_target_register(DND_FILES)
            widget.dnd_bind("<<Drop>>", self.on_drop)

        # Controls for reordering & removing
        btn_frame = ttk.Frame(self)
        btn_frame.pack(fill=tk.X, padx=10)

        ttk.Button(btn_frame, text="Add File...", command=self.add_file_dialog).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text="Move Up", command=lambda: self.move_clip(-1)).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text="Move Down", command=lambda: self.move_clip(1)).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text="Remove", command=self.remove_clip).pack(side=tk.LEFT, padx=2)

        # Trim settings for selected clip
        trim_frame = ttk.LabelFrame(self, text="Trim Selected Clip (seconds)")
        trim_frame.pack(fill=tk.X, padx=10, pady=10)

        ttk.Label(trim_frame, text="Start (s):").grid(row=0, column=0, padx=5, pady=8, sticky=tk.W)
        self.start_var = tk.StringVar(value="0.0")
        ttk.Entry(trim_frame, textvariable=self.start_var, width=10).grid(row=0, column=1, padx=5, pady=8)

        ttk.Label(trim_frame, text="End (s, blank = full):").grid(row=0, column=2, padx=10, pady=8, sticky=tk.W)
        self.end_var = tk.StringVar(value="")
        ttk.Entry(trim_frame, textvariable=self.end_var, width=10).grid(row=0, column=3, padx=5, pady=8)

        ttk.Button(trim_frame, text="Apply Trim", command=self.apply_trim).grid(row=0, column=4, padx=10, pady=8)

        # Export section
        export_frame = ttk.Frame(self)
        export_frame.pack(fill=tk.X, padx=10, pady=(0, 10))

        self.status_var = tk.StringVar(value="Ready. Drop MP4 files above to start.")
        ttk.Label(export_frame, textvariable=self.status_var).pack(side=tk.LEFT)

        self.export_btn = ttk.Button(export_frame, text="Export Merged MP4", command=self.start_export)
        self.export_btn.pack(side=tk.RIGHT)

    def _on_container_configure(self, _event):
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def _on_canvas_configure(self, event):
        self.canvas.itemconfig(self.canvas_window, width=event.width)

    def _add_files(self, file_paths):
        valid_files = [f for f in file_paths if f.lower().endswith(".mp4") and os.path.isfile(f)]
        if not valid_files:
            messagebox.showwarning("Unsupported File", "Please select or drop valid .mp4 files.")
            return

        self.status_var.set(f"Generating thumbnails for {len(valid_files)} clip(s)...")
        self.update_idletasks()

        for path in valid_files:
            photo = generate_thumbnail(path)
            self.clips.append(ClipItem(path, photo=photo))

        new_idx = len(self.clips) - 1
        self.refresh_list(select_idx=new_idx)
        self.status_var.set(f"Added {len(valid_files)} clip(s).")

    def on_drop(self, event):
        files = self.tk.splitlist(event.data)
        self._add_files(files)

    def add_file_dialog(self):
        files = filedialog.askopenfilenames(filetypes=[("MP4 Videos", "*.mp4")])
        if files:
            self._add_files(files)

    def select_clip(self, idx):
        if 0 <= idx < len(self.clips):
            self.selected_idx = idx
            clip = self.clips[idx]
            self.start_var.set(str(clip.start))
            self.end_var.set("" if clip.end is None else str(clip.end))
            self._highlight_selection()

    def _highlight_selection(self):
        for i, card in enumerate(self.row_widgets):
            is_selected = (i == self.selected_idx)
            bg = "#d6e8ff" if is_selected else "#f7f7f7"
            card.configure(bg=bg, relief=tk.SOLID if is_selected else tk.FLAT, bd=1)
            for child in card.winfo_children():
                if isinstance(child, tk.Label):
                    child.configure(bg=bg)

    def refresh_list(self, select_idx=None):
        for widget in self.cards_container.winfo_children():
            widget.destroy()
        self.row_widgets.clear()

        if select_idx is not None:
            self.selected_idx = select_idx if 0 <= select_idx < len(self.clips) else None
        elif self.selected_idx is not None and self.selected_idx >= len(self.clips):
            self.selected_idx = len(self.clips) - 1 if self.clips else None

        for i, clip in enumerate(self.clips):
            end_str = f"{clip.end:.1f}s" if clip.end is not None else "End"
            label_text = f"{i + 1}. {clip.name}\nTrim: {clip.start:.1f}s -> {end_str}"

            card = tk.Frame(self.cards_container, bg="#f7f7f7", padx=8, pady=6)
            card.pack(fill=tk.X, padx=4, pady=3)

            thumb_lbl = tk.Label(card, image=clip.photo if clip.photo else "", text="" if clip.photo else "No Preview",
                                 width=THUMB_SIZE[0] if not clip.photo else 0,
                                 height=THUMB_SIZE[1] if not clip.photo else 0,
                                 bg="#f7f7f7")
            thumb_lbl.pack(side=tk.LEFT, padx=(0, 10))

            info_lbl = tk.Label(card, text=label_text, font=("Arial", 10), justify=tk.LEFT, anchor="w", bg="#f7f7f7")
            info_lbl.pack(side=tk.LEFT, fill=tk.X, expand=True)

            # Clicking anywhere on the card selects that clip
            for target in (card, thumb_lbl, info_lbl):
                target.bind("<Button-1>", lambda _e, idx=i: self.select_clip(idx))

            self.row_widgets.append(card)

        self._highlight_selection()

    def apply_trim(self):
        if self.selected_idx is None:
            return
        idx = self.selected_idx
        try:
            start = float(self.start_var.get() or 0.0)
            end_raw = self.end_var.get().strip()
            end = float(end_raw) if end_raw else None
            if start < 0 or (end is not None and end <= start):
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid Input", "Enter valid numbers with End > Start.")
            return

        self.clips[idx].start = start
        self.clips[idx].end = end
        self.refresh_list(select_idx=idx)
        self.status_var.set(f"Updated trim for {self.clips[idx].name}.")

    def move_clip(self, direction):
        if self.selected_idx is None:
            return
        idx = self.selected_idx
        new_idx = idx + direction
        if 0 <= new_idx < len(self.clips):
            self.clips[idx], self.clips[new_idx] = self.clips[new_idx], self.clips[idx]
            self.refresh_list(select_idx=new_idx)

    def remove_clip(self):
        if self.selected_idx is None:
            return
        self.clips.pop(self.selected_idx)
        self.refresh_list()
        self.status_var.set("Clip removed.")

    def start_export(self):
        if not self.clips:
            messagebox.showwarning("No Clips", "Add at least one MP4 clip first.")
            return
        out_path = filedialog.asksaveasfilename(
            defaultextension=".mp4",
            filetypes=[("MP4 Video", "*.mp4")],
            title="Save Edited Video"
        )
        if not out_path:
            return

        self.export_btn.config(state=tk.DISABLED)
        self.status_var.set("Exporting... please wait.")
        threading.Thread(target=self._export_worker, args=(out_path,), daemon=True).start()

    def _export_worker(self, out_path):
        loaded_clips = []
        try:
            for item in self.clips:
                vid = VideoFileClip(item.path)
                end = min(item.end, vid.duration) if item.end is not None else vid.duration
                start = min(item.start, end)
                loaded_clips.append(vid.subclip(start, end))

            final = concatenate_videoclips(loaded_clips, method="compose")
            final.write_videofile(out_path, codec="libx264", audio_codec="aac", logger=None)
            final.close()
            self.after(0, lambda: self._export_done(True, f"Saved to {os.path.basename(out_path)}"))
        except Exception as e:
            self.after(0, lambda: self._export_done(False, str(e)))
        finally:
            for c in loaded_clips:
                c.close()

    def _export_done(self, success, message):
        self.export_btn.config(state=tk.NORMAL)
        if success:
            self.status_var.set(f"Done! {message}")
            messagebox.showinfo("Export Complete", f"Video exported successfully:\n{message}")
        else:
            self.status_var.set("Export failed.")
            messagebox.showerror("Export Error", message)


if __name__ == "__main__":
    app = MP4EditorApp()
    app.mainloop()