"""
Dialog for editing existing expenses
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from tkcalendar import DateEntry

class EditExpenseDialog:
    """Dialog for editing an existing expense"""
    
    def __init__(self, parent, expense_tracker, expense):
        self.parent = parent
        self.tracker = expense_tracker
        self.expense = expense
        self.result = False
        
        # Create dialog window
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Edit Expense")
        self.dialog.geometry("400x350")
        self.dialog.resizable(False, False)
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # Center the dialog
        self.center_dialog()
        
        # Create widgets
        self.create_widgets()
        
        # Focus on amount entry
        self.amount_entry.focus()
        
        # Wait for dialog to close
        self.dialog.wait_window()
    
    def center_dialog(self):
        """Center the dialog on the parent window"""
        self.dialog.update_idletasks()
        x = self.parent.winfo_x() + (self.parent.winfo_width() // 2) - (400 // 2)
        y = self.parent.winfo_y() + (self.parent.winfo_height() // 2) - (350 // 2)
        self.dialog.geometry(f"400x350+{x}+{y}")
    
    def create_widgets(self):
        """Create and arrange dialog widgets"""
        main_frame = ttk.Frame(self.dialog, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title
        title_label = ttk.Label(main_frame, text="Edit Expense", 
                               font=('Arial', 14, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Amount
        ttk.Label(main_frame, text="Amount ($):").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.amount_var = tk.StringVar(value=str(self.expense.amount))
        self.amount_entry = ttk.Entry(main_frame, textvariable=self.amount_var, width=25)
        self.amount_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5)
        
        # Category
        ttk.Label(main_frame, text="Category:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.category_var = tk.StringVar(value=self.expense.category)
        category_combo = ttk.Combobox(main_frame, textvariable=self.category_var,
                                     values=self.tracker.categories, state="readonly", width=23)
        category_combo.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5)
        
        # Description
        ttk.Label(main_frame, text="Description:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.description_var = tk.StringVar(value=self.expense.description)
        description_entry = ttk.Entry(main_frame, textvariable=self.description_var, width=25)
        description_entry.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5)
        
        # Date
        ttk.Label(main_frame, text="Date:").grid(row=4, column=0, sticky=tk.W, pady=5)
        try:
            expense_date = datetime.fromisoformat(self.expense.date).date()
            self.date_entry = DateEntry(main_frame, width=23, background='darkblue',
                                       foreground='white', borderwidth=2, 
                                       date_pattern='yyyy-mm-dd', year=expense_date.year,
                                       month=expense_date.month, day=expense_date.day)
            self.date_entry.grid(row=4, column=1, sticky=(tk.W, tk.E), pady=5)
        except ImportError:
            # Fallback to regular entry if tkcalendar is not available
            self.date_var = tk.StringVar(value=self.expense.date)
            self.date_entry = ttk.Entry(main_frame, textvariable=self.date_var, width=25)
            self.date_entry.grid(row=4, column=1, sticky=(tk.W, tk.E), pady=5)
        
        # Payment Method
        ttk.Label(main_frame, text="Payment Method:").grid(row=5, column=0, sticky=tk.W, pady=5)
        self.payment_var = tk.StringVar(value=self.expense.payment_method)
        payment_combo = ttk.Combobox(main_frame, textvariable=self.payment_var,
                                    values=self.tracker.payment_methods, state="readonly", width=23)
        payment_combo.grid(row=5, column=1, sticky=(tk.W, tk.E), pady=5)
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=6, column=0, columnspan=2, pady=(20, 0))
        
        save_btn = ttk.Button(button_frame, text="Save Changes", command=self.save_changes)
        save_btn.grid(row=0, column=0, padx=(0, 10))
        
        cancel_btn = ttk.Button(button_frame, text="Cancel", command=self.cancel)
        cancel_btn.grid(row=0, column=1)
        
        # Configure grid weights
        main_frame.columnconfigure(1, weight=1)
        
        # Bind Enter key to save
        self.dialog.bind('<Return>', lambda e: self.save_changes())
        self.dialog.bind('<Escape>', lambda e: self.cancel())
    
    def save_changes(self):
        """Save the expense changes"""
        try:
            # Validate inputs
            amount_str = self.amount_var.get().strip()
            if not amount_str:
                messagebox.showerror("Error", "Please enter an amount.")
                return
            
            try:
                amount = float(amount_str)
                if amount <= 0:
                    messagebox.showerror("Error", "Amount must be positive.")
                    return
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid amount.")
                return
            
            category = self.category_var.get()
            description = self.description_var.get().strip()
            payment_method = self.payment_var.get()
            
            if not description:
                messagebox.showerror("Error", "Please enter a description.")
                return
            
            # Get date
            if hasattr(self.date_entry, 'get_date'):
                # tkcalendar DateEntry
                expense_date = self.date_entry.get_date().isoformat()
            else:
                # Regular entry fallback
                expense_date = self.date_var.get()
            
            # Update expense
            if self.tracker.update_expense(self.expense.id, amount, category, 
                                         description, expense_date, payment_method):
                self.result = True
                messagebox.showinfo("Success", "Expense updated successfully!")
                self.dialog.destroy()
            else:
                messagebox.showerror("Error", "Failed to update expense.")
                
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    def cancel(self):
        """Cancel and close dialog"""
        self.dialog.destroy()