"""
Main window GUI for the expense tracker application
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date, datetime
from .add_expense_dialog import AddExpenseDialog
from .edit_expense_dialog import EditExpenseDialog
from .analytics_window import AnalyticsWindow

class MainWindow:
    """Main application window"""
    
    def __init__(self, root, expense_tracker):
        self.root = root
        self.tracker = expense_tracker
        self.setup_window()
        self.create_widgets()
        self.refresh_expense_list()
    
    def setup_window(self):
        """Configure the main window"""
        self.root.title("Expense Tracker")
        self.root.geometry("1000x700")
        self.root.minsize(800, 600)
        
        # Configure style
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors
        self.root.configure(bg='#f0f0f0')
    
    def create_widgets(self):
        """Create and arrange all widgets"""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="💰 Expense Tracker", 
                               font=('Arial', 20, 'bold'))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Control panel
        self.create_control_panel(main_frame)
        
        # Expense list
        self.create_expense_list(main_frame)
        
        # Summary panel
        self.create_summary_panel(main_frame)
    
    def create_control_panel(self, parent):
        """Create the control panel with buttons and filters"""
        control_frame = ttk.LabelFrame(parent, text="Controls", padding="10")
        control_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Buttons frame
        buttons_frame = ttk.Frame(control_frame)
        buttons_frame.grid(row=0, column=0, sticky=(tk.W, tk.E))
        
        # Add expense button
        add_btn = ttk.Button(buttons_frame, text="➕ Add Expense", 
                            command=self.add_expense, style='Accent.TButton')
        add_btn.grid(row=0, column=0, padx=(0, 10))
        
        # Edit expense button
        edit_btn = ttk.Button(buttons_frame, text="✏️ Edit Selected", 
                             command=self.edit_expense)
        edit_btn.grid(row=0, column=1, padx=(0, 10))
        
        # Delete expense button
        delete_btn = ttk.Button(buttons_frame, text="🗑️ Delete Selected", 
                               command=self.delete_expense)
        delete_btn.grid(row=0, column=2, padx=(0, 10))
        
        # Analytics button
        analytics_btn = ttk.Button(buttons_frame, text="📊 Analytics", 
                                  command=self.show_analytics)
        analytics_btn.grid(row=0, column=3, padx=(0, 10))
        
        # Refresh button
        refresh_btn = ttk.Button(buttons_frame, text="🔄 Refresh", 
                                command=self.refresh_expense_list)
        refresh_btn.grid(row=0, column=4)
        
        # Filters frame
        filters_frame = ttk.Frame(control_frame)
        filters_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(10, 0))
        
        # Category filter
        ttk.Label(filters_frame, text="Category:").grid(row=0, column=0, padx=(0, 5))
        self.category_var = tk.StringVar(value="All")
        category_combo = ttk.Combobox(filters_frame, textvariable=self.category_var,
                                     values=["All"] + self.tracker.categories,
                                     state="readonly", width=15)
        category_combo.grid(row=0, column=1, padx=(0, 20))
        category_combo.bind('<<ComboboxSelected>>', lambda e: self.refresh_expense_list())
        
        # Date filters
        ttk.Label(filters_frame, text="From:").grid(row=0, column=2, padx=(0, 5))
        self.start_date_var = tk.StringVar()
        start_date_entry = ttk.Entry(filters_frame, textvariable=self.start_date_var, width=12)
        start_date_entry.grid(row=0, column=3, padx=(0, 10))
        start_date_entry.bind('<KeyRelease>', lambda e: self.refresh_expense_list())
        
        ttk.Label(filters_frame, text="To:").grid(row=0, column=4, padx=(0, 5))
        self.end_date_var = tk.StringVar()
        end_date_entry = ttk.Entry(filters_frame, textvariable=self.end_date_var, width=12)
        end_date_entry.grid(row=0, column=5, padx=(0, 10))
        end_date_entry.bind('<KeyRelease>', lambda e: self.refresh_expense_list())
        
        # Clear filters button
        clear_btn = ttk.Button(filters_frame, text="Clear Filters", 
                              command=self.clear_filters)
        clear_btn.grid(row=0, column=6)
    
    def create_expense_list(self, parent):
        """Create the expense list with treeview"""
        list_frame = ttk.LabelFrame(parent, text="Expenses", padding="10")
        list_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S))
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)
        
        # Create treeview
        columns = ('Date', 'Category', 'Description', 'Amount', 'Payment Method')
        self.expense_tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=15)
        
        # Configure columns
        self.expense_tree.heading('Date', text='Date')
        self.expense_tree.heading('Category', text='Category')
        self.expense_tree.heading('Description', text='Description')
        self.expense_tree.heading('Amount', text='Amount')
        self.expense_tree.heading('Payment Method', text='Payment Method')
        
        self.expense_tree.column('Date', width=100, anchor='center')
        self.expense_tree.column('Category', width=120)
        self.expense_tree.column('Description', width=200)
        self.expense_tree.column('Amount', width=100, anchor='e')
        self.expense_tree.column('Payment Method', width=120)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.expense_tree.yview)
        self.expense_tree.configure(yscrollcommand=scrollbar.set)
        
        # Grid treeview and scrollbar
        self.expense_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Bind double-click to edit
        self.expense_tree.bind('<Double-1>', lambda e: self.edit_expense())
    
    def create_summary_panel(self, parent):
        """Create the summary panel"""
        summary_frame = ttk.LabelFrame(parent, text="Summary", padding="10")
        summary_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
        
        self.total_label = ttk.Label(summary_frame, text="Total Expenses: $0.00", 
                                    font=('Arial', 12, 'bold'))
        self.total_label.grid(row=0, column=0, padx=(0, 20))
        
        self.count_label = ttk.Label(summary_frame, text="Number of Expenses: 0")
        self.count_label.grid(row=0, column=1)
    
    def add_expense(self):
        """Open add expense dialog"""
        dialog = AddExpenseDialog(self.root, self.tracker)
        if dialog.result:
            self.refresh_expense_list()
    
    def edit_expense(self):
        """Open edit expense dialog for selected expense"""
        selected = self.expense_tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select an expense to edit.")
            return
        
        # Get expense ID from the selected item
        item = self.expense_tree.item(selected[0])
        expense_id = item['tags'][0] if item['tags'] else None
        
        if expense_id:
            expense = self.tracker.get_expense_by_id(int(expense_id))
            if expense:
                dialog = EditExpenseDialog(self.root, self.tracker, expense)
                if dialog.result:
                    self.refresh_expense_list()
    
    def delete_expense(self):
        """Delete selected expense"""
        selected = self.expense_tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select an expense to delete.")
            return
        
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this expense?"):
            item = self.expense_tree.item(selected[0])
            expense_id = item['tags'][0] if item['tags'] else None
            
            if expense_id and self.tracker.delete_expense(int(expense_id)):
                self.refresh_expense_list()
                messagebox.showinfo("Success", "Expense deleted successfully!")
            else:
                messagebox.showerror("Error", "Failed to delete expense.")
    
    def show_analytics(self):
        """Open analytics window"""
        AnalyticsWindow(self.root, self.tracker)
    
    def clear_filters(self):
        """Clear all filters"""
        self.category_var.set("All")
        self.start_date_var.set("")
        self.end_date_var.set("")
        self.refresh_expense_list()
    
    def refresh_expense_list(self):
        """Refresh the expense list based on current filters"""
        # Clear existing items
        for item in self.expense_tree.get_children():
            self.expense_tree.delete(item)
        
        # Get filtered expenses
        category = self.category_var.get() if hasattr(self, 'category_var') else "All"
        start_date = self.start_date_var.get() if hasattr(self, 'start_date_var') else ""
        end_date = self.end_date_var.get() if hasattr(self, 'end_date_var') else ""
        
        # Validate dates
        start_date = start_date if self.is_valid_date(start_date) else None
        end_date = end_date if self.is_valid_date(end_date) else None
        
        expenses = self.tracker.get_expenses(category, start_date, end_date)
        
        # Populate treeview
        for expense in expenses:
            formatted_date = datetime.fromisoformat(expense.date).strftime("%Y-%m-%d")
            formatted_amount = f"${expense.amount:.2f}"
            
            self.expense_tree.insert('', 'end', 
                                   values=(formatted_date, expense.category, 
                                          expense.description, formatted_amount, 
                                          expense.payment_method),
                                   tags=(str(expense.id),))
        
        # Update summary
        total = sum(expense.amount for expense in expenses)
        count = len(expenses)
        
        if hasattr(self, 'total_label'):
            self.total_label.config(text=f"Total Expenses: ${total:.2f}")
        if hasattr(self, 'count_label'):
            self.count_label.config(text=f"Number of Expenses: {count}")
    
    def is_valid_date(self, date_string):
        """Check if date string is valid"""
        if not date_string:
            return False
        try:
            datetime.fromisoformat(date_string)
            return True
        except ValueError:
            return False