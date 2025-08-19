"""
Analytics window for expense visualization and reporting
"""

import tkinter as tk
from tkinter import ttk
from datetime import date, datetime, timedelta
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

class AnalyticsWindow:
    """Analytics window for expense visualization"""
    
    def __init__(self, parent, expense_tracker):
        self.parent = parent
        self.tracker = expense_tracker
        
        # Create analytics window
        self.window = tk.Toplevel(parent)
        self.window.title("Expense Analytics")
        self.window.geometry("900x700")
        self.window.transient(parent)
        
        # Center the window
        self.center_window()
        
        # Create widgets
        self.create_widgets()
        
        # Load initial data
        self.update_analytics()
    
    def center_window(self):
        """Center the window on the parent"""
        self.window.update_idletasks()
        x = self.parent.winfo_x() + (self.parent.winfo_width() // 2) - (900 // 2)
        y = self.parent.winfo_y() + (self.parent.winfo_height() // 2) - (700 // 2)
        self.window.geometry(f"900x700+{x}+{y}")
    
    def create_widgets(self):
        """Create and arrange widgets"""
        main_frame = ttk.Frame(self.window, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.window.columnconfigure(0, weight=1)
        self.window.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="📊 Expense Analytics", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, pady=(0, 20))
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Create tabs
        self.create_summary_tab()
        self.create_category_tab()
        self.create_monthly_tab()
    
    def create_summary_tab(self):
        """Create summary statistics tab"""
        summary_frame = ttk.Frame(self.notebook, padding="20")
        self.notebook.add(summary_frame, text="Summary")
        
        # Summary statistics
        stats_frame = ttk.LabelFrame(summary_frame, text="Statistics", padding="15")
        stats_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 20))
        
        self.total_expenses_label = ttk.Label(stats_frame, text="Total Expenses: $0.00", 
                                             font=('Arial', 12, 'bold'))
        self.total_expenses_label.grid(row=0, column=0, sticky=tk.W, pady=5)
        
        self.avg_expense_label = ttk.Label(stats_frame, text="Average Expense: $0.00")
        self.avg_expense_label.grid(row=1, column=0, sticky=tk.W, pady=5)
        
        self.expense_count_label = ttk.Label(stats_frame, text="Number of Expenses: 0")
        self.expense_count_label.grid(row=2, column=0, sticky=tk.W, pady=5)
        
        self.highest_expense_label = ttk.Label(stats_frame, text="Highest Expense: $0.00")
        self.highest_expense_label.grid(row=3, column=0, sticky=tk.W, pady=5)
        
        self.most_common_category_label = ttk.Label(stats_frame, text="Most Common Category: N/A")
        self.most_common_category_label.grid(row=4, column=0, sticky=tk.W, pady=5)
        
        # Recent expenses
        recent_frame = ttk.LabelFrame(summary_frame, text="Recent Expenses", padding="15")
        recent_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        recent_frame.columnconfigure(0, weight=1)
        recent_frame.rowconfigure(0, weight=1)
        
        # Create treeview for recent expenses
        columns = ('Date', 'Category', 'Description', 'Amount')
        self.recent_tree = ttk.Treeview(recent_frame, columns=columns, show='headings', height=10)
        
        for col in columns:
            self.recent_tree.heading(col, text=col)
            self.recent_tree.column(col, width=150)
        
        scrollbar_recent = ttk.Scrollbar(recent_frame, orient=tk.VERTICAL, 
                                        command=self.recent_tree.yview)
        self.recent_tree.configure(yscrollcommand=scrollbar_recent.set)
        
        self.recent_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar_recent.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        summary_frame.columnconfigure(0, weight=1)
        summary_frame.rowconfigure(1, weight=1)
    
    def create_category_tab(self):
        """Create category analysis tab"""
        category_frame = ttk.Frame(self.notebook, padding="20")
        self.notebook.add(category_frame, text="By Category")
        
        # Create matplotlib figure for pie chart
        self.category_fig = Figure(figsize=(8, 6), dpi=100)
        self.category_canvas = FigureCanvasTkAgg(self.category_fig, category_frame)
        self.category_canvas.get_tk_widget().grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        category_frame.columnconfigure(0, weight=1)
        category_frame.rowconfigure(0, weight=1)
    
    def create_monthly_tab(self):
        """Create monthly analysis tab"""
        monthly_frame = ttk.Frame(self.notebook, padding="20")
        self.notebook.add(monthly_frame, text="Monthly Trends")
        
        # Create matplotlib figure for line chart
        self.monthly_fig = Figure(figsize=(8, 6), dpi=100)
        self.monthly_canvas = FigureCanvasTkAgg(self.monthly_fig, monthly_frame)
        self.monthly_canvas.get_tk_widget().grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        monthly_frame.columnconfigure(0, weight=1)
        monthly_frame.rowconfigure(0, weight=1)
    
    def update_analytics(self):
        """Update all analytics data"""
        self.update_summary()
        self.update_category_chart()
        self.update_monthly_chart()
    
    def update_summary(self):
        """Update summary statistics"""
        expenses = self.tracker.get_expenses()
        
        if not expenses:
            self.total_expenses_label.config(text="Total Expenses: $0.00")
            self.avg_expense_label.config(text="Average Expense: $0.00")
            self.expense_count_label.config(text="Number of Expenses: 0")
            self.highest_expense_label.config(text="Highest Expense: $0.00")
            self.most_common_category_label.config(text="Most Common Category: N/A")
            return
        
        # Calculate statistics
        total = sum(expense.amount for expense in expenses)
        count = len(expenses)
        average = total / count if count > 0 else 0
        highest = max(expense.amount for expense in expenses)
        
        # Find most common category
        category_counts = {}
        for expense in expenses:
            category_counts[expense.category] = category_counts.get(expense.category, 0) + 1
        most_common = max(category_counts, key=category_counts.get) if category_counts else "N/A"
        
        # Update labels
        self.total_expenses_label.config(text=f"Total Expenses: ${total:.2f}")
        self.avg_expense_label.config(text=f"Average Expense: ${average:.2f}")
        self.expense_count_label.config(text=f"Number of Expenses: {count}")
        self.highest_expense_label.config(text=f"Highest Expense: ${highest:.2f}")
        self.most_common_category_label.config(text=f"Most Common Category: {most_common}")
        
        # Update recent expenses
        for item in self.recent_tree.get_children():
            self.recent_tree.delete(item)
        
        recent_expenses = expenses[:10]  # Show last 10 expenses
        for expense in recent_expenses:
            formatted_date = datetime.fromisoformat(expense.date).strftime("%Y-%m-%d")
            self.recent_tree.insert('', 'end', 
                                   values=(formatted_date, expense.category, 
                                          expense.description, f"${expense.amount:.2f}"))
    
    def update_category_chart(self):
        """Update category pie chart"""
        self.category_fig.clear()
        
        category_summary = self.tracker.get_category_summary()
        
        if not category_summary:
            ax = self.category_fig.add_subplot(111)
            ax.text(0.5, 0.5, 'No data available', ha='center', va='center', 
                   transform=ax.transAxes, fontsize=14)
            self.category_canvas.draw()
            return
        
        # Create pie chart
        ax = self.category_fig.add_subplot(111)
        categories = list(category_summary.keys())
        amounts = list(category_summary.values())
        
        colors = plt.cm.Set3(range(len(categories)))
        wedges, texts, autotexts = ax.pie(amounts, labels=categories, autopct='%1.1f%%',
                                         colors=colors, startangle=90)
        
        ax.set_title('Expenses by Category', fontsize=14, fontweight='bold')
        
        # Make percentage text more readable
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
        
        self.category_canvas.draw()
    
    def update_monthly_chart(self):
        """Update monthly trends chart"""
        self.monthly_fig.clear()
        
        current_year = date.today().year
        monthly_summary = self.tracker.get_monthly_summary(current_year)
        
        if not monthly_summary:
            ax = self.monthly_fig.add_subplot(111)
            ax.text(0.5, 0.5, 'No data available', ha='center', va='center', 
                   transform=ax.transAxes, fontsize=14)
            self.monthly_canvas.draw()
            return
        
        # Create line chart
        ax = self.monthly_fig.add_subplot(111)
        
        # Sort months
        sorted_months = sorted(monthly_summary.keys())
        months = [datetime.strptime(month, "%Y-%m").strftime("%b %Y") for month in sorted_months]
        amounts = [monthly_summary[month] for month in sorted_months]
        
        ax.plot(months, amounts, marker='o', linewidth=2, markersize=6)
        ax.set_title(f'Monthly Expenses - {current_year}', fontsize=14, fontweight='bold')
        ax.set_xlabel('Month')
        ax.set_ylabel('Amount ($)')
        ax.grid(True, alpha=0.3)
        
        # Rotate x-axis labels for better readability
        plt.setp(ax.get_xticklabels(), rotation=45, ha='right')
        
        # Format y-axis to show currency
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x:.0f}'))
        
        self.monthly_fig.tight_layout()
        self.monthly_canvas.draw()