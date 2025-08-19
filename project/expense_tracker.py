"""
Core expense tracker functionality
Handles data management and business logic
"""

import json
import os
from datetime import datetime, date
from typing import List, Dict, Optional
from dataclasses import dataclass, asdict
from decimal import Decimal, ROUND_HALF_UP

@dataclass
class Expense:
    """Represents a single expense entry"""
    id: int
    amount: float
    category: str
    description: str
    date: str
    payment_method: str = "Cash"
    
    def to_dict(self) -> Dict:
        """Convert expense to dictionary"""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Expense':
        """Create expense from dictionary"""
        return cls(**data)

class ExpenseTracker:
    """Main expense tracker class"""
    
    def __init__(self, data_file: str = "expenses.json"):
        self.data_file = data_file
        self.expenses: List[Expense] = []
        self.next_id = 1
        self.categories = [
            "Food & Dining",
            "Transportation",
            "Shopping",
            "Entertainment",
            "Bills & Utilities",
            "Healthcare",
            "Education",
            "Travel",
            "Personal Care",
            "Other"
        ]
        self.payment_methods = ["Cash", "Credit Card", "Debit Card", "Bank Transfer", "Digital Wallet"]
        self.load_data()
    
    def add_expense(self, amount: float, category: str, description: str, 
                   date_str: str = None, payment_method: str = "Cash") -> bool:
        """Add a new expense"""
        try:
            if date_str is None:
                date_str = date.today().isoformat()
            
            # Validate amount
            if amount <= 0:
                raise ValueError("Amount must be positive")
            
            # Round amount to 2 decimal places
            amount = float(Decimal(str(amount)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
            
            expense = Expense(
                id=self.next_id,
                amount=amount,
                category=category,
                description=description.strip(),
                date=date_str,
                payment_method=payment_method
            )
            
            self.expenses.append(expense)
            self.next_id += 1
            self.save_data()
            return True
            
        except Exception as e:
            print(f"Error adding expense: {e}")
            return False
    
    def get_expenses(self, category: str = None, start_date: str = None, 
                    end_date: str = None) -> List[Expense]:
        """Get expenses with optional filtering"""
        filtered_expenses = self.expenses.copy()
        
        if category and category != "All":
            filtered_expenses = [e for e in filtered_expenses if e.category == category]
        
        if start_date:
            filtered_expenses = [e for e in filtered_expenses if e.date >= start_date]
        
        if end_date:
            filtered_expenses = [e for e in filtered_expenses if e.date <= end_date]
        
        # Sort by date (newest first)
        filtered_expenses.sort(key=lambda x: x.date, reverse=True)
        return filtered_expenses
    
    def update_expense(self, expense_id: int, amount: float = None, 
                      category: str = None, description: str = None,
                      date_str: str = None, payment_method: str = None) -> bool:
        """Update an existing expense"""
        try:
            expense = self.get_expense_by_id(expense_id)
            if not expense:
                return False
            
            if amount is not None:
                if amount <= 0:
                    raise ValueError("Amount must be positive")
                expense.amount = float(Decimal(str(amount)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
            
            if category is not None:
                expense.category = category
            
            if description is not None:
                expense.description = description.strip()
            
            if date_str is not None:
                expense.date = date_str
            
            if payment_method is not None:
                expense.payment_method = payment_method
            
            self.save_data()
            return True
            
        except Exception as e:
            print(f"Error updating expense: {e}")
            return False
    
    def delete_expense(self, expense_id: int) -> bool:
        """Delete an expense"""
        try:
            self.expenses = [e for e in self.expenses if e.id != expense_id]
            self.save_data()
            return True
        except Exception as e:
            print(f"Error deleting expense: {e}")
            return False
    
    def get_expense_by_id(self, expense_id: int) -> Optional[Expense]:
        """Get expense by ID"""
        for expense in self.expenses:
            if expense.id == expense_id:
                return expense
        return None
    
    def get_total_expenses(self, category: str = None, start_date: str = None, 
                          end_date: str = None) -> float:
        """Calculate total expenses with optional filtering"""
        expenses = self.get_expenses(category, start_date, end_date)
        return sum(expense.amount for expense in expenses)
    
    def get_category_summary(self, start_date: str = None, end_date: str = None) -> Dict[str, float]:
        """Get expense summary by category"""
        expenses = self.get_expenses(start_date=start_date, end_date=end_date)
        summary = {}
        
        for expense in expenses:
            if expense.category in summary:
                summary[expense.category] += expense.amount
            else:
                summary[expense.category] = expense.amount
        
        return summary
    
    def get_monthly_summary(self, year: int = None) -> Dict[str, float]:
        """Get monthly expense summary"""
        if year is None:
            year = date.today().year
        
        monthly_totals = {}
        
        for expense in self.expenses:
            expense_date = datetime.fromisoformat(expense.date).date()
            if expense_date.year == year:
                month_key = expense_date.strftime("%Y-%m")
                if month_key in monthly_totals:
                    monthly_totals[month_key] += expense.amount
                else:
                    monthly_totals[month_key] = expense.amount
        
        return monthly_totals
    
    def save_data(self):
        """Save expenses to JSON file"""
        try:
            data = {
                'expenses': [expense.to_dict() for expense in self.expenses],
                'next_id': self.next_id
            }
            
            with open(self.data_file, 'w') as f:
                json.dump(data, f, indent=2)
                
        except Exception as e:
            print(f"Error saving data: {e}")
    
    def load_data(self):
        """Load expenses from JSON file"""
        try:
            if os.path.exists(self.data_file):
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                
                self.expenses = [Expense.from_dict(expense_data) 
                               for expense_data in data.get('expenses', [])]
                self.next_id = data.get('next_id', 1)
            else:
                # Create empty file
                self.save_data()
                
        except Exception as e:
            print(f"Error loading data: {e}")
            self.expenses = []
            self.next_id = 1