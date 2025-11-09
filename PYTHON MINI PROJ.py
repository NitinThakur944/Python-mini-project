import tkinter as tk
from tkinter import messagebox
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# --- Data ---
products = ['ELECTRONICS', 'CLOTHING', 'GIFTS', 'SPORTS', 'STATIONERY']
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
np.random.seed(42)
sales_data = np.random.randint(50, 500, size=(len(months), len(products)))


# --- Cell Colors ---
def generate_cell_colors(rows, cols):
    base_colors = ['#ffadad','#ffd6a5','#fdffb6','#caffbf','#9bf6ff','#a0c4ff',
                   '#bdb2ff','#ffc6ff','#fffffc','#ffcad4','#d0f4de','#bee3db']
    colors = []
    for i in range(rows):
        row_colors = []
        for j in range(cols):
            row_colors.append(base_colors[(i*cols+j) % len(base_colors)])
        colors.append(row_colors)
    return colors


cell_colors = generate_cell_colors(len(products), len(months))


# --- Sales Dashboard Class ---
class SalesDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Full Year Sales Dashboard")
        self.root.geometry("1200x800")
        self.root.configure(bg="#1f1f2e")

        self.create_main_dashboard()
        self.create_chatbot_ui()  # Create chatbot after everything

    # --- Main Dashboard ---
    def create_main_dashboard(self):
        self.clear_frame()
        title = tk.Label(self.root, text="Full Year Sales Dashboard",
                         font=("Helvetica", 36, "bold"), fg="#FFD700", bg="#1f1f2e")
        title.pack(pady=40)

        button_frame = tk.Frame(self.root, bg="#1f1f2e")
        button_frame.pack(pady=40)

        self.btn_style = {"font": ("Helvetica", 16, "bold"), "bg": "#6a89cc", "fg": "white", "bd": 0,
                          "activebackground": "#82ccdd", "cursor": "hand2", "height": 7, "width": 30}

        buttons = [
            ("Sales Trends", self.show_line_chart),
            ("Compare Products", self.show_bar_chart),
            ("Sales Distribution", self.show_pie_chart),
            ("Insert/Update Data", self.insert_data),
            ("Reset Data", self.reset_data)
        ]

        rows = [buttons[0:2], buttons[2:4], buttons[4:]]
        for r, row in enumerate(rows):
            row_frame = tk.Frame(button_frame, bg="#1f1f2e")
            row_frame.pack(pady=5)
            for text, cmd in row:
                btn = tk.Button(row_frame, text=text, command=cmd, **self.btn_style)
                btn.pack(side='left', padx=10)
                btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#82ccdd"))
                btn.bind("<Leave>", lambda e, b=btn: b.config(bg="#6a89cc"))

        # Ensure chatbot stays on top
        if hasattr(self, "chat_frame"):
            self.chat_frame.lift()

    # --- Charts ---
    def show_line_chart(self):
        self.clear_frame()
        fig, ax = plt.subplots(figsize=(12,6))
        for i, product in enumerate(products):
            ax.plot(months, sales_data[:, i], marker='o', label=product, linewidth=3)
            ax.fill_between(months, sales_data[:, i], alpha=0.2)
        ax.set_title("Sales Trends Over the Year", fontsize=18, fontweight='bold')
        ax.set_xlabel("Months", fontsize=14)
        ax.set_ylabel("Revenue", fontsize=14)
        ax.legend()
        ax.grid(True, linestyle='--', alpha=0.5)
        self.display_chart(fig)

    def show_bar_chart(self):
        self.clear_frame()
        fig, ax = plt.subplots(figsize=(12,6))
        total_sales = sales_data.sum(axis=0)
        colors = ['#ff6b6b','#1dd1a1','#54a0ff','#f368e0','#ff9f43']
        ax.bar(products, total_sales, color=colors, edgecolor="black")
        ax.set_title("Total Sales by Product (Yearly)", fontsize=18, fontweight='bold')
        ax.set_ylabel("Revenue", fontsize=14)
        ax.grid(axis='y', linestyle='--', alpha=0.5)
        self.display_chart(fig)

    def show_pie_chart(self):
        self.clear_frame()
        fig, ax = plt.subplots(figsize=(12,6))
        total_sales = sales_data.sum(axis=0)
        colors = ['#ff9f43','#54a0ff','#00d2d3','#f368e0','#ff6b6b']
        ax.pie(total_sales, labels=products, autopct='%1.1f%%', colors=colors, startangle=140, shadow=True)
        ax.set_title("Sales Distribution by Product (Yearly)", fontsize=18, fontweight='bold')
        self.display_chart(fig)

    # --- Insert/Update Data ---
    def insert_data(self):
        self.clear_frame()
        tk.Label(self.root, text="Insert/Update Yearly Sales Data",
                 font=("Helvetica", 24, "bold"), fg="#FFD700", bg="#1f1f2e").pack(pady=20)
        self.entries = []

        container = tk.Frame(self.root, bg="#1f1f2e")
        container.pack(fill='both', expand=True, padx=10, pady=10)

        canvas = tk.Canvas(container, bg="#1f1f2e")
        canvas.pack(side='left', fill='both', expand=True)

        v_scroll = tk.Scrollbar(container, orient='vertical', command=canvas.yview)
        v_scroll.pack(side='right', fill='y')

        h_scroll = tk.Scrollbar(self.root, orient='horizontal', command=canvas.xview)
        h_scroll.pack(side='bottom', fill='x')

        canvas.configure(yscrollcommand=v_scroll.set, xscrollcommand=h_scroll.set)
        canvas.bind('<Configure>', lambda e: canvas.configure(scrollregion=canvas.bbox('all')))

        grid_frame = tk.Frame(canvas, bg="#1f1f2e")
        canvas.create_window((0, 0), window=grid_frame, anchor='nw')

        tk.Label(grid_frame, text="Product/Month", font=("Helvetica", 14, "bold"), fg="white", bg="#333", width=12, height=2).grid(row=0, column=0, padx=5, pady=5)
        for j, month in enumerate(months):
            tk.Label(grid_frame, text=month, font=("Helvetica", 14, "bold"), fg="white", bg="#444", width=10, height=2).grid(row=0, column=j+1, padx=3, pady=3)

        for i, product in enumerate(products):
            tk.Label(grid_frame, text=product, font=("Helvetica", 14, "bold"), fg="white", bg="#333", width=12, height=4).grid(row=i+1, column=0, padx=5, pady=5)
            row_entries = []
            for j in range(len(months)):
                entry = tk.Entry(grid_frame, width=10, justify='center', font=("Helvetica", 12), bg=cell_colors[i][j], fg="#000")
                entry.grid(row=i+1, column=j+1, padx=3, pady=3)
                entry.insert(0, str(sales_data[j, i]))
                row_entries.append(entry)
            self.entries.append(row_entries)

        btn_frame = tk.Frame(self.root, bg="#1f1f2e")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Submit Data", command=self.update_sales_data,
                  font=("Helvetica", 14, "bold"), bg="#1dd1a1", fg="white", width=20).pack(side='left', padx=10)

        tk.Button(btn_frame, text="⬅ Back to Dashboard", command=self.create_main_dashboard,
                  font=("Helvetica", 14, "bold"), bg="#ff6b6b", fg="white", width=25).pack(side='left', padx=10)

        # Keep chatbot visible
        self.chat_frame.lift()

    def update_sales_data(self):
        global sales_data
        try:
            for i, row_entries in enumerate(self.entries):
                values = [int(entry.get()) for entry in row_entries]
                sales_data[:, i] = values
            messagebox.showinfo("Success", "Sales data updated successfully! 🎉")
            self.create_main_dashboard()
        except Exception as e:
            messagebox.showerror("Error", f"Invalid input: {e}")

    def reset_data(self):
        global sales_data
        sales_data = np.random.randint(50, 500, size=(len(months), len(products)))
        messagebox.showinfo("Reset", "Sales data has been reset! 🔄")
        self.create_main_dashboard()

    def display_chart(self, fig):
        canvas = FigureCanvasTkAgg(fig, master=self.root)
        canvas.get_tk_widget().pack(fill='both', expand=True, pady=20)
        canvas.draw()
        self.add_back_button()
        self.chat_frame.lift()

    def clear_frame(self):
        for widget in self.root.winfo_children():
            if str(widget) != ".chat_frame":  # keep chatbot visible
                widget.destroy()

    def add_back_button(self):
        tk.Button(self.root, text="⬅ Back to Dashboard", command=self.create_main_dashboard,
                  font=("Helvetica", 14, "bold"), bg="#ff6b6b", fg="white", width=25).pack(pady=10)

    # --- Enhanced Chatbot Section ---
    def create_chatbot_ui(self):
        self.chat_frame = tk.Frame(
            self.root, bg="#2c2c54", bd=3, relief='raised', highlightbackground="#FFD700", highlightthickness=2, name="chat_frame"
        )
        self.chat_frame.place(relx=1.0, rely=1.0, x=-25, y=-25, anchor='se')

        self.toggle_btn = tk.Button(
            self.chat_frame,
            text="💬 Chat Assistant",
            bg="#706fd3",
            fg="white",
            font=("Helvetica", 14, "bold"),
            relief="flat",
            activebackground="#575fcf",
            activeforeground="white",
            cursor="hand2",
            padx=15,
            pady=10,
            command=self.toggle_chat
        )
        self.toggle_btn.pack(fill="x")

        self.chat_window = None
        self.chat_visible = False
        self.chat_frame.lift()  # make sure it's always on top

    def toggle_chat(self):
        if self.chat_visible:
            if self.chat_window:
                self.chat_window.destroy()
            self.chat_visible = False
        else:
            self.open_chat_window()
            self.chat_visible = True
        self.chat_frame.lift()

    def open_chat_window(self):
        self.chat_window = tk.Frame(self.chat_frame, bg="#1e272e", bd=2, relief="sunken")
        self.chat_window.pack()

        tk.Label(
            self.chat_window,
            text="Smart Sales Chatbot",
            font=("Helvetica", 14, "bold"),
            bg="#182C61",
            fg="white",
            width=40,
            pady=8
        ).pack(fill='x')

        self.chat_display = tk.Text(
            self.chat_window,
            wrap='word',
            width=45,
            height=20,
            bg="#2f3640",
            fg="white",
            font=("Helvetica", 12),
            padx=10,
            pady=10
        )
        self.chat_display.pack(padx=5, pady=5)
        self.chat_display.insert('end', "Chatbot: Hello! How can I help you today? 💬\n\n")

        self.entry_frame = tk.Frame(self.chat_window, bg="#1e272e")
        self.entry_frame.pack(fill='x', pady=5)

        self.user_input = tk.Entry(
            self.entry_frame,
            width=35,
            font=("Helvetica", 13),
            bg="#f1f2f6",
            fg="#000",
            relief="flat",
            highlightbackground="#706fd3",
            highlightthickness=2
        )
        self.user_input.pack(side='left', padx=10, pady=8, fill='x', expand=True)
        self.user_input.bind("<Return>", self.send_message)

        send_btn = tk.Button(
            self.entry_frame,
            text="➤ Send",
            bg="#44bd32",
            fg="white",
            font=("Helvetica", 12, "bold"),
            relief="flat",
            activebackground="#218c74",
            activeforeground="white",
            cursor="hand2",
            padx=12,
            pady=6,
            command=self.send_message
        )
        send_btn.pack(side='right', padx=10)
        self.chat_frame.lift()

    def send_message(self, event=None):
        user_msg = self.user_input.get().strip()
        if not user_msg:
            return
        self.chat_display.insert('end', f"You: {user_msg}\n", 'user')
        self.user_input.delete(0, 'end')
        bot_reply = self.get_bot_response(user_msg)
        self.chat_display.insert('end', f"Chatbot: {bot_reply}\n\n", 'bot')
        self.chat_display.see('end')
        self.chat_display.tag_config('user', foreground="#7ed6df", font=("Helvetica", 12, "italic"))
        self.chat_display.tag_config('bot', foreground="#f9ca24", font=("Helvetica", 12))
        self.chat_frame.lift()

    def get_bot_response(self, prompt):
        prompt_lower = prompt.lower()
        if "sales" in prompt_lower:
            return "Our total yearly sales show consistent growth."
        elif "hello" in prompt_lower or "hi" in prompt_lower:
            return "Hello there! I'm your AI Sales Assistant."
        elif "product" in prompt_lower:
            return "We track 5 key categories: Electronics, Clothing, Gifts, Sports, and Stationery."
        elif "trend" in prompt_lower:
            return "The trend shows steady growth in Electronics and Sports."
        elif "reset" in prompt_lower:
            return "To reset data, click the 'Reset Data' button."
        elif "update" in prompt_lower:
            return "Use the 'Insert/Update Data' option to edit monthly sales."
        elif "thank" in prompt_lower:
            return "You're welcome!"
        else:
            return "I'm your friendly AI chatbot. Ask me about sales, data, or dashboard usage!"


# --- Run App ---
root = tk.Tk()
app = SalesDashboard(root)
root.mainloop()
