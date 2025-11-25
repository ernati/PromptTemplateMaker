"""
Prompt Template Maker
A GUI tool for creating HTML-like prompt templates
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import json
import os


class PromptTemplateMaker:
    def __init__(self, root):
        self.root = root
        self.root.title("Prompt Template Maker")
        self.root.geometry("1000x600")
        
        # Save file path
        self.save_file = os.path.join(os.path.dirname(__file__), "save.json")
        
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
        
        # Save/Load section
        self.setup_save_load_section(right_frame)
        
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
    
    def setup_save_load_section(self, parent):
        """Setup the save/load section"""
        # Section frame
        section_frame = ttk.LabelFrame(
            parent,
            text="저장 / 불러오기",
            padding="15"
        )
        section_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Save section
        save_label = ttk.Label(section_frame, text="저장 이름:")
        save_label.grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        
        save_frame = ttk.Frame(section_frame)
        save_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        self.save_name_entry = ttk.Entry(save_frame, width=25)
        self.save_name_entry.pack(side=tk.LEFT, padx=(0, 5))
        
        save_btn = ttk.Button(save_frame, text="저장", command=self.save_template)
        save_btn.pack(side=tk.LEFT)
        
        # Load section
        load_label = ttk.Label(section_frame, text="불러올 템플릿:")
        load_label.grid(row=2, column=0, sticky=tk.W, pady=(10, 5))
        
        load_frame = ttk.Frame(section_frame)
        load_frame.grid(row=3, column=0, sticky=(tk.W, tk.E))
        
        self.load_combobox = ttk.Combobox(load_frame, width=22, state="readonly")
        self.load_combobox.pack(side=tk.LEFT, padx=(0, 5))
        self.load_combobox.bind('<Button-1>', self.refresh_saved_list)
        
        load_btn = ttk.Button(load_frame, text="불러오기", command=self.load_template)
        load_btn.pack(side=tk.LEFT)
    
    def save_template(self):
        """Save current template to JSON file"""
        name = self.save_name_entry.get().strip()
        
        if not name:
            messagebox.showwarning("경고", "저장 이름을 입력해주세요.")
            return
        
        template_content = self.template_box.get("1.0", tk.END).rstrip()
        
        if not template_content:
            messagebox.showwarning("경고", "저장할 템플릿 내용이 없습니다.")
            return
        
        # Load existing data
        data = {}
        if os.path.exists(self.save_file):
            try:
                with open(self.save_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
            except Exception as e:
                messagebox.showerror("오류", f"기존 파일 읽기 실패: {str(e)}")
                return
        
        # Add new template
        data[name] = template_content
        
        # Save to file
        try:
            with open(self.save_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            messagebox.showinfo("성공", f"'{name}' 템플릿이 저장되었습니다.")
            self.save_name_entry.delete(0, tk.END)
            self.refresh_saved_list()
        except Exception as e:
            messagebox.showerror("오류", f"저장 실패: {str(e)}")
    
    def load_template(self):
        """Load template from JSON file"""
        selected = self.load_combobox.get()
        
        if not selected:
            messagebox.showwarning("경고", "불러올 템플릿을 선택해주세요.")
            return
        
        if not os.path.exists(self.save_file):
            messagebox.showwarning("경고", "저장된 파일이 없습니다.")
            return
        
        try:
            with open(self.save_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            if selected in data:
                # Load template content
                self.template_box.delete("1.0", tk.END)
                self.template_box.insert("1.0", data[selected])
                messagebox.showinfo("성공", f"'{selected}' 템플릿을 불러왔습니다.")
            else:
                messagebox.showwarning("경고", "선택한 템플릿을 찾을 수 없습니다.")
        except Exception as e:
            messagebox.showerror("오류", f"불러오기 실패: {str(e)}")
    
    def refresh_saved_list(self, event=None):
        """Refresh the list of saved templates"""
        if not os.path.exists(self.save_file):
            self.load_combobox['values'] = []
            return
        
        try:
            with open(self.save_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            keys = list(data.keys())
            self.load_combobox['values'] = keys
        except Exception as e:
            messagebox.showerror("오류", f"목록 불러오기 실패: {str(e)}")
            self.load_combobox['values'] = []


def main():
    """Main entry point"""
    root = tk.Tk()
    app = PromptTemplateMaker(root)
    root.mainloop()


if __name__ == "__main__":
    main()
