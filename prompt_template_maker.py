"""
Prompt Template Maker
A GUI tool for creating HTML-like prompt templates
"""

import tkinter as tk
from tkinter import ttk, scrolledtext


class PromptTemplateMaker:
    def __init__(self, root):
        self.root = root
        self.root.title("Prompt Template Maker")
        self.root.geometry("1000x600")
        
        # Configure grid weights for responsive layout
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_columnconfigure(1, weight=1)
        
        # Create main container
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the user interface"""
        # Left side - Template display area
        self.setup_left_panel()
        
        # Right side - Controls
        self.setup_right_panel()
        
    def setup_left_panel(self):
        """Setup the left panel with template display and clear button"""
        # Left frame
        left_frame = ttk.Frame(self.root, padding="10")
        left_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        left_frame.grid_rowconfigure(0, weight=1)
        left_frame.grid_columnconfigure(0, weight=1)
        
        # Label
        label = ttk.Label(left_frame, text="생성된 템플릿", font=("맑은 고딕", 10, "bold"))
        label.grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        
        # Template display box with scrollbar
        self.template_box = scrolledtext.ScrolledText(
            left_frame,
            wrap=tk.WORD,
            width=50,
            height=30,
            font=("Consolas", 10)
        )
        self.template_box.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Clear button
        clear_btn = ttk.Button(
            left_frame,
            text="Clear (초기화)",
            command=self.clear_template
        )
        clear_btn.grid(row=2, column=0, pady=(10, 0))
        
    def setup_right_panel(self):
        """Setup the right panel with input controls"""
        # Right frame
        right_frame = ttk.Frame(self.root, padding="10")
        right_frame.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title
        title_label = ttk.Label(
            right_frame,
            text="템플릿 요소 추가",
            font=("맑은 고딕", 12, "bold")
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Simple phrase addition section
        self.setup_simple_phrase_section(right_frame)
        
    def setup_simple_phrase_section(self, parent):
        """Setup the simple phrase addition section"""
        # Section frame
        section_frame = ttk.LabelFrame(
            parent,
            text="단순 문구 추가",
            padding="15"
        )
        section_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Input label
        input_label = ttk.Label(section_frame, text="문구 입력:")
        input_label.grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        
        # Input entry
        self.phrase_entry = ttk.Entry(section_frame, width=40)
        self.phrase_entry.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        self.phrase_entry.bind('<Return>', lambda e: self.add_simple_phrase())
        
        # Add button
        add_btn = ttk.Button(
            section_frame,
            text="추가",
            command=self.add_simple_phrase
        )
        add_btn.grid(row=2, column=0, pady=(0, 5))
        
        # Example label
        example_label = ttk.Label(
            section_frame,
            text='예시: "질문"을 입력하면\n<질문>\n\n</질문>\n형태로 추가됩니다.',
            font=("맑은 고딕", 8),
            foreground="gray"
        )
        example_label.grid(row=3, column=0, sticky=tk.W, pady=(10, 0))
        
    def add_simple_phrase(self):
        """Add a simple phrase as HTML-like template"""
        phrase = self.phrase_entry.get().strip()
        
        if not phrase:
            return
        
        # Create template
        template = f"<{phrase}>\n\n</{phrase}>\n\n"
        
        # Add to template box
        current_text = self.template_box.get("1.0", tk.END)
        self.template_box.delete("1.0", tk.END)
        self.template_box.insert("1.0", current_text.rstrip() + "\n" + template if current_text.strip() else template)
        
        # Clear entry
        self.phrase_entry.delete(0, tk.END)
        
        # Focus back to entry
        self.phrase_entry.focus()
        
    def clear_template(self):
        """Clear all template content"""
        self.template_box.delete("1.0", tk.END)
        self.phrase_entry.delete(0, tk.END)
        self.phrase_entry.focus()


def main():
    """Main entry point"""
    root = tk.Tk()
    app = PromptTemplateMaker(root)
    root.mainloop()


if __name__ == "__main__":
    main()
