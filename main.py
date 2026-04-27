import tkinter as tk
from tkinter import font
import time

root = tk.Tk()

class TypingSpeed:
    def __init__(self, root):
        self.root = root
        self.root.title("Ro's Typing Test")
        self.root.resizable(False, False)
        self.root.geometry("850x580")
        self.root.configure(bg="#4A4343")
        self.time_left = 60
        self.timer_running = False

    def start_countdown(self):
        if self.time_left > 0:
            self.timer_var.config(text= f"TIMER: {self.time_left}s")
            if self.time_left <= 10:
                self.timer_var.config(fg="red")
            else:
                self.timer_var.config(fg="white")
            self.time_left -= 1
            self.countdown_id = self.root.after(1000, self.start_countdown)
        else:
            self.timer_var.config(text=f"TIMER: 0s")
            self.typing_area.config(state="disabled")
            self.end_time = time.time()
            self.calculate_wpm()
            self.acc_mis_calc()
        
    def start_timer(self):
        if not self.timer_running:
            self.timer_running = True
            self.time_left = 60
            self.start_time = time.time()
            self.typing_area.config(state="normal")
            self.typing_area.delete("1.0", tk.END)
            self.typing_area.focus_set()
            self.start_countdown()

    def on_keypress(self, event):
        if not self.timer_running:
            self.start_timer()
    
    def stop_test(self):
        if hasattr(self, 'countdown_id'):
            self.root.after_cancel(self.countdown_id)
        self.typing_area.config(state="disabled")
        self.timer_running = False
        self.end_time = time.time()
        self.calculate_wpm()
        self.acc_mis_calc()

    def highlight_text(self, event=None):
        typed = self.typing_area.get("1.0", tk.END).strip()
        sample = self.sample_text

        self.typing_area.tag_remove("correct","1.0", tk.END)
        self.typing_area.tag_remove("wrong", "1.0", tk.END)

        for i in range(min(len(typed), len(sample))):
            start = f"1.{i}"
            end = f"1.{i+1}"

            if typed[i] == sample[i]:
                self.typing_area.tag_add("correct", start, end)
            else:
                self.typing_area.tag_add("wrong", start, end)

        if len(typed) >= len(sample):
            self.stop_test()
            return

    def calculate_wpm(self):
        typed_text = self.typing_area.get("1.0", tk.END).strip()
        time_taken = round(self.end_time - self.start_time,1) if hasattr(self, "end_time") else 60

        char_count = len(typed_text)

        wpm = (char_count / 5) * (60 / time_taken) if time_taken > 0  else 0

        self.wpm_var.config(text=f"WPM: {int(wpm)}")

    def acc_mis_calc(self):
        correct = 0
        typed_text = self.typing_area.get("1.0", tk.END).strip()
    
        for i in range(min(len(self.sample_text), len(typed_text))):
            if typed_text[i] == self.sample_text[i]:
                correct += 1
        
        accuracy = correct / len(typed_text) * 100 if len(typed_text) else 0
        mistakes = len(typed_text) - correct

        self.accuracy_var.config(text=f"Accuracy: {round(accuracy, 2)}%")
        self.mistakes_var.config(text=f"Mistakes: {mistakes}")

    def reset_game(self):
        if hasattr(self, self.countdown_id):
            self.root.after_cancel(self.countdown_id)

        self.timer_running = False
        self.time_left = 60

        self.timer_var.config(text="TIMER: 60s", fg="white")

        self.typing_area.config(state="normal")
        self.typing_area.delete("1.0", tk.END)

        self.typing_area.tag_remove("correct", "1.0", tk.END)
        self.typing_area.tag_remove("wrong", "1.0", tk.END)

        self.wpm_var.config(text="WPM: ")
        self.accuracy_var.config(text="Accuracy: ")
        self.mistakes_var.config(text="Mistakes: ")


    def create_ui(self):
        #-----------------Fontss-------------------------------------#
        self.title_font = tk.font.Font(family="Times", size=35, weight="bold")
        self.sample_text_font = tk.font.Font(family="Arial", size=25)
        self.wpm_font = tk.font.Font(family="Arial", size=20, weight="bold")
        self.accuracy_font = tk.font.Font(family="Courier New", size=18)
        self.mistakes_font = tk.font.Font(family="Courier New", size=18)
        self.start_font = tk.font.Font(family="Times", size=14)
        self.timer_font = tk.font.Font(family="Times", size=14)
        self.type_font = tk.font.Font(family="Times", size=28)
        self.sample_text = "The average typing speed is about forty words per minute. With regular practice, you can improve both your speed and accuracy over time."

        #------------------Framess.font------------------------------------#
        title_frame = tk.Frame(self.root, bg="#4A4343")
        title_frame.pack(fill="x", pady=10)
        self.timer_var = tk.Label(
            title_frame, text="TIMER:",
            font=self.timer_font, cursor="hand2",
            highlightthickness=0,
            relief="flat", bg="#4A4343", fg="white"
        )
        self.timer_var.grid(row=0, column=0,padx=5, sticky="e")
        title_frame.columnconfigure(0, weight=1)
        self.title_text = tk.Label(
            title_frame, text="Ro's Typing Speed Test",
            font=self.title_font, bg="#4A4343", fg="white"
        )
        self.title_text.grid(row=0, column=1, padx=50)
        title_frame.columnconfigure(1, weight=2)
        restart_btn = tk.Button(
            title_frame, text="Restart",
            font=self.start_font, cursor="hand2",
            bg="#4A4343", fg="white", activebackground="spring green",
            command=self.reset_game
        )
        restart_btn.grid(row=0, column=2, padx=5, sticky="w")
        title_frame.columnconfigure(2, weight=1)
        sample_frame = tk.Frame(self.root, bg="#64704D")
        sample_frame.pack(fill="x", expand=True, padx=10, pady=5)
        self.sample = tk.Label(
            sample_frame, text=self.sample_text,
            font=self.sample_text_font, bg="#64704D", fg="white",
            wraplength=810, justify="left"
        )
        self.sample.pack(fill="both", expand=True)
        typing_frame = tk.Frame(self.root, bg="light yellow")
        typing_frame.pack(fill="both",padx=10, pady=5)
        self.typing_area = tk.Text(
            typing_frame, font=self.type_font,
            height=3, highlightthickness=0,
            wrap="word")
        self.typing_area.pack(fill="both")
        self.typing_area.bind("<KeyPress>", self.on_keypress)
        self.typing_area.tag_config("correct", foreground="green")
        self.typing_area.tag_config("wrong", foreground="red")
        self.typing_area.bind("<KeyRelease>", self.highlight_text)
        wpm_frame = tk.Frame(self.root, bg="#4A4343")
        wpm_frame.pack(fill="x")
        self.wpm_var = tk.Label(
            wpm_frame, text="WPM:", font=self.wpm_font,
            bg="#4A4343", fg="white",
            justify="center" 
        )
        self.wpm_var.pack(fill="x", pady=5)
        result_frame = tk.Frame(self.root, bg="#4A4343")
        result_frame.columnconfigure(0, weight=1)
        result_frame.columnconfigure(2, weight=1)
        result_frame.pack(fill="x")
        self.accuracy_var = tk.Label(
            result_frame, text="Accuracy: ",
            font=self.accuracy_font, bg="#4A4343", fg="white",
            justify="center"
        )
        self.accuracy_var.grid(row=0, column=1,padx=5, pady=5)
        self.mistakes_var = tk.Label(
            result_frame, text="Mistakes: ", font=self.mistakes_font,
            bg="#4A4343", fg="white", justify="center"
        )
        self.mistakes_var.grid(row=1, column=1, padx=5, pady=5)

if __name__ == "__main__":
    app = TypingSpeed(root)
    app.create_ui()
    root.mainloop()





