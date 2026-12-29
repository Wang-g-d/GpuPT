"""Local image capture, OCR correction and explicit submission to GpuPT."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import re

from .decisions import parse_input
from .router import MODES, PROFILES, Router
from .vectors import add_notes_args, open_notes
from .runtime import add_runtime_args, open_runtime, resolve_runtime_args


KINDS = {"请选择": None, "单选": "single", "多选": "multi", "不定项": "variable"}
CHECK = "核对选项、数字、否定词和代码符号，特别是 *、&、<、= 和下标。"
INK, MUTED, TEAL = "#172e42", "#51697a", "#086f69"
BG, PAPER = "#eef3f5", "#ffffff"
TOKENS = re.compile(
    r"\b(?:NOT|EXCEPT|cuda\w*|threadIdx|blockIdx|blockDim)\b|[&*!<>=_]+|错误的|不正确",
    re.I,
)


def fit(size, panel):
    """Return the displayed image rectangle in canvas coordinates."""
    w, h = size
    pw, ph = panel
    scale = min(pw / w, ph / h)
    dw, dh = max(1, round(w * scale)), max(1, round(h * scale))
    return (pw - dw) // 2, (ph - dh) // 2, dw, dh


def crop_box(start, end, size, view):
    """Convert a drag in either direction to a clamped, full-resolution crop."""
    x, y, w, h = view
    iw, ih = size

    def convert(point):
        px, py = point
        return (
            max(0, min(iw, round((px - x) * iw / w))),
            max(0, min(ih, round((py - y) * ih / h))),
        )

    a, b = convert(start), convert(end)
    l, r = sorted((a[0], b[0]))
    t, bottom = sorted((a[1], b[1]))
    if min(r - l, bottom - t) < 12:
        raise ValueError("选区过小，请框住完整题干和所有选项。")
    return l, t, r, bottom


def read_image(path):
    from PIL import Image, ImageOps

    with Image.open(path) as src:
        return ImageOps.exif_transpose(src).convert("RGB")


def clipboard_image():
    from PIL import Image, ImageGrab, ImageOps

    value = ImageGrab.grabclipboard()
    if isinstance(value, Image.Image):
        return ImageOps.exif_transpose(value).convert("RGB")
    if isinstance(value, list) and len(value) == 1:
        return read_image(value[0])
    raise ValueError("剪贴板中没有可读取的单张图片。可使用“打开图片”导入。")


def capture(index):
    """Acquire a single still on explicit request, releasing the camera immediately."""
    import cv2
    from PIL import Image

    camera = cv2.VideoCapture(index)
    try:
        if camera.isOpened():
            camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)
            camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)
            # Let automatic exposure settle before using the final frame.
            for _ in range(5):
                ok, frame = camera.read()
            if ok and frame is not None:
                return Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        raise RuntimeError(f"相机 {index} 无法拍照。请检查权限、占用情况或 --camera 编号。")
    finally:
        camera.release()


def result_text(result):
    rule = result.get("rule") or {}
    method = rule.get("solver") or result["mode"]
    parts = [
        f"{method}  ·  {result['seconds']:.2f} 秒  ·  模型调用 {result['calls']} 次"
    ]
    if result.get("needs_review"):
        parts.append("待人工复核")
    retry = result.get("retry")
    if retry:
        if not retry["valid"]:
            parts.append("独立复核无效，保留初答")
        elif result.get("grounded_answer") != result["answer"]:
            parts.append("独立复核改答，初答为 " + (result["grounded_answer"] or "空"))
        else:
            parts.append("独立复核一致")
    if result.get("forced"):
        parts.append(f"强制收尾 {result['forced']} 次")
    if result.get("changes"):
        parts.append(f"复核更改 {result['changes']}")
    if result.get("recheck_changes"):
        parts.append(f"追加复核更改 {result['recheck_changes']}")
    if result.get("evidence_ids"):
        parts.append("参考资料 " + ", ".join(result["evidence_ids"]))
    if rule.get("reason"):
        parts.append(str(rule["reason"]))
    return "    ".join(parts)


class Desk:
    """Only the main thread touches Tk. One worker owns all recognition and inference."""

    def __init__(self, root, args, worker, runtime):
        import tkinter as tk
        from tkinter import ttk

        self.root, self.args, self.worker, self.runtime = root, args, worker, runtime
        self.tk = tk
        self.pending = self.engine = self.image = self.photo = None
        self.crop = self.start = None
        self.low_boxes = []
        self.closing = self.edited = self.zoom = False
        self.controls = []
        self.family = "Microsoft YaHei UI" if os.name == "nt" else "sans-serif"
        root.title("GpuPT  ·  图片识别与校对")
        root.configure(bg=BG)
        root.geometry("1120x730")
        root.minsize(920, 590)
        root.protocol("WM_DELETE_WINDOW", self.close)
        header = tk.Frame(root, bg=INK, padx=20, pady=12)
        header.pack(fill="x")
        self.label(header, "GpuPT", 16, "white", True).pack(side="left")
        self.label(header, "  /  本地练习", 11, "#a5c4d4").pack(side="left")
        device = "CPU" if args.cpu else "GPU 卸载"
        self.label(header, f"{device}  ·  {args.slots} 槽  /  本地处理", 10, "#86e1c3").pack(side="right")
        self.status = self.label(root, "打开图片后框选一道题，或直接输入题面。", 10)
        self.status.pack(side="bottom", fill="x", padx=18, pady=6)
        result = tk.Frame(root, bg=PAPER, padx=14, pady=10)
        result.pack(side="bottom", padx=16, fill="x")
        self.label(result, "答案", 10, MUTED).pack(side="left")
        self.answer = self.label(result, "—", 20, TEAL, True)
        self.answer.pack(side="left", padx=14)
        self.details = self.label(result, "", 10)
        self.details.pack(side="left", fill="x", expand=True)
        self.details.bind("<Configure>", self.wrap)
        body = tk.Frame(root, bg=BG)
        body.pack(fill="both", expand=True, padx=16, pady=12)
        body.rowconfigure(0, weight=1)
        body.columnconfigure((0, 1), weight=1, uniform="pane")
        left, right = [tk.Frame(body, bg=PAPER, padx=14, pady=12) for _ in range(2)]
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
        right.grid(row=0, column=1, sticky="nsew", padx=(6, 0))

        self.label(left, "01    获取题目", 12, INK, True).pack(anchor="w")
        bar = tk.Frame(left, bg=PAPER)
        bar.pack(fill="x", pady=9)
        self.button(bar, "打开图片", self.choose)
        self.button(bar, "粘贴图片", lambda: self.acquire(clipboard_image))
        self.button(bar, "拍照", lambda: self.acquire(capture, args.camera))
        self.button(bar, "清空", self.clear, side="right")
        tools = tk.Frame(left, bg=PAPER)
        tools.pack(side="bottom", fill="x", pady=(10, 0))
        self.button(tools, "使用整图", lambda: self.select(None))
        self.button(tools, "缩放选区", self.toggle_zoom)
        self.button(tools, "识别文字", self.recognize, True, "right")
        self.canvas = tk.Canvas(left, bg="#e1eaee", highlightthickness=0, width=1, height=1)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", self.draw)
        self.canvas.bind("<Button-1>", self.begin)
        self.canvas.bind("<B1-Motion>", self.drag)
        self.canvas.bind("<ButtonRelease-1>", self.end)

        title = tk.Frame(right, bg=PAPER)
        title.pack(fill="x")
        self.label(title, "02    校对题面", 12, INK, True).pack(side="left")
        self.kind = self.combo(title, tuple(KINDS), "请选择", 8, "right")
        self.label(title, "题型  ").pack(side="right")
        self.hint = self.label(right, CHECK, 10, "#975405")
        self.hint.pack(fill="x", pady=10)
        self.hint.bind("<Configure>", self.wrap)
        self.hint.bind("<Button-1>", self.show_warnings)
        self.warnings = []
        solve = tk.Frame(right, bg=PAPER)
        solve.pack(side="bottom", fill="x", pady=(10, 0))
        self.label(solve, "预算 ").pack(side="left")
        self.profile = self.combo(solve, tuple(PROFILES), args.profile, 9)
        self.label(solve, "  策略 ").pack(side="left")
        self.mode = self.combo(solve, MODES, args.mode, 10)
        self.button(solve, "确认并作答", self.solve, True, "right")
        self.editor = tk.Text(
            right, wrap="word", font=(self.family, 11), width=1, height=1,
            fg=INK, bg="#f6f9fa", bd=0, padx=12, pady=10, spacing2=3, spacing3=4,
            undo=True, maxundo=60, exportselection=False,
        )
        scroll = ttk.Scrollbar(right, command=self.editor.yview)
        scroll.pack(side="right", fill="y")
        self.editor.configure(yscrollcommand=scroll.set)
        self.editor.tag_configure("check", background="#ffecba", foreground="#724500")
        self.editor.pack(fill="both", expand=True)
        self.editor.bind("<<Modified>>", self.modified)
        root.bind("<Control-v>", self.paste)
        root.bind("<Control-o>", lambda event: self.choose())
        if args.file:
            self.acquire(read_image, args.file)

    def label(self, parent, text, size=10, color=MUTED, bold=False):
        return self.tk.Label(
            parent, text=text, bg=parent["bg"], fg=color, anchor="w",
            justify="left", font=(self.family, size, "bold" if bold else "normal"),
        )

    @staticmethod
    def wrap(event):
        event.widget.configure(wraplength=max(event.width - 4, 50))

    def button(self, parent, text, action, primary=False, side="left"):
        button = self.tk.Button(
            parent, text=text, command=action, bg=TEAL if primary else "#e5f0f1",
            fg="white" if primary else INK, activebackground="#c0e5de", activeforeground=INK,
            font=(self.family, 10), bd=0, padx=10, pady=6, cursor="hand2",
        )
        button.pack(side=side, padx=(0, 5))
        self.controls.append((button, "normal"))

    def combo(self, parent, values, default, width, side="left"):
        from tkinter import ttk

        entry = ttk.Combobox(parent, state="readonly", values=values, width=width)
        entry.set(default)
        entry.pack(side=side)
        entry.bind("<<ComboboxSelected>>", self.invalidate)
        self.controls.append((entry, "readonly"))
        return entry

    def invalidate(self, event=None):
        self.answer.configure(text="—")
        self.details.configure(text="")

    def modified(self, event):
        if self.editor.edit_modified():
            self.editor.edit_modified(False)
            self.edited = True
            self.highlight()
            self.invalidate()

    def highlight(self):
        self.editor.tag_remove("check", "1.0", "end")
        text = self.editor.get("1.0", "end-1c")
        for token in TOKENS.finditer(text):
            self.editor.tag_add("check", f"1.0+{token.start()}c", f"1.0+{token.end()}c")

    def show_warnings(self, event):
        from tkinter import messagebox

        if self.warnings:
            messagebox.showinfo("识别提示", "\n".join(self.warnings), parent=self.root)

    def replace_text(self, text="", kind=None, warnings=()):
        self.editor.delete("1.0", "end")
        self.editor.insert("1.0", text)
        self.editor.edit_reset()
        self.editor.edit_modified(False)
        self.edited = False
        self.kind.set(next((k for k, v in KINDS.items() if v == kind), "请选择"))
        self.warnings = warnings
        self.low_boxes = []
        message = "  ·  ".join(warnings)
        if len(message) > 100:
            message = message[:100] + "…  点击查看全部提示"
        self.hint.configure(text=message or CHECK, cursor="hand2" if warnings else "")
        self.highlight()
        self.invalidate()

    def may_replace(self):
        from tkinter import messagebox

        return not self.edited or not self.editor.get("1.0", "end").strip() or messagebox.askyesno(
            "替换题面", "当前题面有手动修改，确定替换吗？", parent=self.root
        )

    def run(self, message, task, on_success, *args):
        if self.pending or self.closing:
            return
        for control, _ in self.controls:
            control.configure(state="disabled")
        self.editor.configure(state="disabled")
        self.status.configure(text=message, fg=TEAL)
        self.pending = self.worker.submit(task, *args)
        self.root.after(80, self.poll, on_success)

    def poll(self, on_success):
        from tkinter import messagebox

        if self.closing and (self.pending.done() or self.runtime.api is not None):
            self.root.destroy()
            return
        if not self.pending.done():
            self.root.after(80, self.poll, on_success)
            return
        completed, self.pending = self.pending, None
        for control, normal in self.controls:
            control.configure(state=normal)
        self.editor.configure(state="normal")
        try:
            on_success(completed.result())
        except Exception as exc:
            self.status.configure(text="操作失败，可修正后重试。", fg="#ab3a28")
            messagebox.showerror("GpuPT", str(exc), parent=self.root)

    def close(self):
        if not self.pending:
            self.root.destroy()
            return
        self.closing = True
        self.status.configure(text="正在退出并释放本地服务…")

    def choose(self):
        from tkinter import filedialog

        if not self.pending:
            path = filedialog.askopenfilename(
                parent=self.root, filetypes=[("图片", "*.jpg *.jpeg *.png *.webp *.bmp"), ("所有文件", "*")]
            )
            if path:
                self.acquire(read_image, path)

    def paste(self, event):
        if event.widget is self.editor:
            try:
                self.root.clipboard_get()
                return  # Allow normal text paste in the editor.
            except self.tk.TclError:
                pass
        self.acquire(clipboard_image)
        return "break"

    def acquire(self, task, *args):
        if not self.pending and self.may_replace():
            self.run("正在读取图片…", task, self.set_image, *args)

    def set_image(self, image):
        self.image = image
        self.crop = self.start = None
        self.zoom = False
        self.replace_text()
        self.draw()
        message = "请框住一道完整题目，或直接识别整图。" if image else "已清空。"
        self.status.configure(text=message, fg=MUTED)

    def clear(self):
        if self.may_replace():
            self.set_image(None)

    def draw(self, event=None):
        from PIL import Image, ImageTk

        c = self.canvas
        c.delete("all")
        self.photo = None
        width, height = c.winfo_width(), c.winfo_height()
        if self.image is None:
            c.create_text(
                width / 2, height / 2, text="Ctrl + O  打开图片     /     Ctrl + V  粘贴图片\n\n拖动框选一题，保留全部选项",
                font=(self.family, 11), fill=MUTED, justify="center",
            )
            return
        image = self.image.crop(self.crop) if self.zoom else self.image
        self.view = fit(image.size, (width, height))
        x, y, w, h = self.view
        self.photo = ImageTk.PhotoImage(image.resize((w, h), Image.Resampling.BILINEAR))
        c.create_image(x, y, anchor="nw", image=self.photo)
        if self.crop and not self.zoom:
            l, top, r, bottom = self.crop
            dx, dy = w / self.image.width, h / self.image.height
            c.create_rectangle(x+l*dx, y+top*dy, x+r*dx, y+bottom*dy, outline=TEAL, width=3)
        x0, y0 = self.crop[:2] if self.zoom else (0, 0)
        dx, dy = w / image.width, h / image.height
        for l, top, r, bottom in self.low_boxes:
            c.create_rectangle(
                x + (l - x0) * dx, y + (top - y0) * dy,
                x + (r - x0) * dx, y + (bottom - y0) * dy,
                outline="#e26716", width=2,
            )

    def begin(self, event):
        if self.pending or self.image is None:
            return
        if self.zoom:
            self.status.configure(text="再次点击“缩放选区”回到全图，然后重新框选。")
            return
        self.start = (event.x, event.y)

    def drag(self, event):
        if self.start is not None:
            self.canvas.delete("drag")
            self.canvas.create_rectangle(*self.start, event.x, event.y, outline=TEAL, width=3, tags="drag")

    def end(self, event):
        start, self.start = self.start, None
        self.canvas.delete("drag")
        if start is None or self.pending:
            return
        try:
            self.select(crop_box(start, (event.x, event.y), self.image.size, self.view))
        except ValueError as exc:
            self.status.configure(text=str(exc))

    def select(self, crop):
        if self.image is None or not self.may_replace():
            return
        self.crop, self.zoom = crop, False
        self.replace_text()
        self.draw()
        self.status.configure(text="已框选，请识别文字。" if crop else "将识别整张图片。")

    def toggle_zoom(self):
        if self.crop:
            self.zoom = not self.zoom
            self.draw()
        else:
            self.status.configure(text="请先拖动框选题目。")

    def recognize(self):
        if self.image is None:
            self.status.configure(text="请先导入图片。")
        elif self.may_replace():
            self.run("正在离线识别文字…", self.extract, self.recognized, self.image, self.crop)

    def extract(self, image, crop):
        if self.engine is None:
            from .ocr import OCR

            self.engine = OCR()
        return self.engine.recognize(image, crop=crop)

    def recognized(self, result):
        self.replace_text(result.text, result.kind, result.warnings)
        self.low_boxes = [line.box for line in result.lines if line.score < 0.85]
        self.draw()
        self.status.configure(text="橙框标出低置信度文字，黄色标出代码或否定词。校对后点击“确认并作答”。")
        self.editor.focus_set()

    def solve(self):
        try:
            q = parse_input(self.editor.get("1.0", "end"), KINDS[self.kind.get()])
        except ValueError as exc:
            self.status.configure(text=f"请核对题型及 A 至 C、D 或 E 的连续选项。{exc}", fg="#ab3a28")
            return
        self.invalidate()
        router = Router(self.runtime, self.profile.get(), getattr(self.runtime, "notes", None))
        self.run("正在本地作答，首次调用需加载模型…", router.answer, self.solved, q, self.mode.get())

    def solved(self, result):
        self.answer.configure(text=result["answer"] or "?")
        info = result_text(result)
        self.details.configure(text=(info[:190] + "…" if len(info) > 190 else info))
        self.status.configure(text="作答完成。请结合题面检查答案。")


def desktop_defaults(args):
    resolve_runtime_args(args)
    args.mode = args.mode or ("whole" if args.cpu else "retry")
    args.profile = args.profile or ("fast" if args.cpu else "original")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", type=Path, help="Open this image for manual selection")
    parser.add_argument("--camera", type=int, default=0, help="OpenCV camera index")
    add_notes_args(parser)
    parser.add_argument("--mode", choices=MODES, help="Default whole on CPU, retry on GPU")
    parser.add_argument("--profile", choices=PROFILES, help="Default fast on CPU, original on GPU")
    add_runtime_args(parser)
    args = parser.parse_args(argv)
    try:
        desktop_defaults(args)
        import tkinter as tk
        from PIL import ImageTk  # Check desktop dependencies before opening the window.
    except ImportError as exc:
        parser.exit(2, f"安装 Tk 和 requirements-ocr.txt 中的依赖后重试。{exc}\n")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    try:
        root = tk.Tk()
    except tk.TclError as exc:
        parser.exit(2, f"请在有图形桌面的电脑上运行 gpupt.gui。{exc}\n")
    with ThreadPoolExecutor(max_workers=1) as worker, open_runtime(args) as runtime:
        try:
            runtime.notes = open_notes(args, runtime)
        except (OSError, ValueError) as exc:
            root.destroy()
            parser.error(str(exc))
        Desk(root, args, worker, runtime)
        root.mainloop()


if __name__ == "__main__":
    main()
