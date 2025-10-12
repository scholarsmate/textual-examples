# budget-app

## Description

In today’s fast-paced world, individuals need to track and manage their expenses effectively. Your task is to build a personal expense tracker that allows users to log daily expenses, categorize them, and track spending against a monthly budget. The tracker should also be able to save and load expenses from a file for future reference.

- Homepage: <https://github.com/scholarsmate/textual-examples>
- Author: Davin Shearer
- License: Apache-2.0

## Objectives

1. Design and implement a personal expense tracker that enables users to manage their expenses
2. Allow users to categorize expenses and set monthly budgets
3. Implement file-handling functionality to save and load expense data
4. Create an interactive, menu-driven interface for ease of use

## Features

- 💰 Track expenses with date, category, amount, and description
- 📊 Monthly budget setting and tracking
- ⚠️ Automatic budget warnings when limits exceeded
- 📅 Monthly spending summaries with category breakdowns
- 🔢 Auto-incrementing expense serial numbers
- 🏷️ Category autocomplete with customizable categories
- 📈 Track spending for any past month
- 💾 Per-user CSV storage for expenses
- 📊 DataTable display showing all expense details
- 🎯 Keyboard shortcuts and toolbar UI matching task app
- 🔐 Secure authentication with bcrypt
- 🔒 Optional data encryption (both CSV and config files)
- ✏️ Full CRUD operations with validation
- 🎯 Keyboard shortcuts and button UI
- ⚡ Auto-save on all operations
- 🔄 Sortable by serial number (ascending/descending)

## Install

From a local wheel or sdist build:

```powershell
pip install textual_budget_app-*.whl
# or
pip install .
```

## Run

After install, use the console script:

```powershell
budget-app
```

Alternatively (from the repo), run directly:

```powershell
python ./packages/budget-app/src/budget_app/main.py
```

## Screenshots

### Login Screen

![Budget App Login Screen](images/budget-login.svg)

### Registration Screen

![Budget App Registration Screen](images/budget-register.svg)

### Login with Populated Fields

![Budget App Login with Credentials](images/budget-login-populated.svg)

### Fresh Budget View

![Budget App Fresh Start](images/budget-fresh.svg)

### Add Expense

![Add New Expense](images/budget-add.svg)

### Add Expense with Fields Populated

![Add Expense with Data](images/budget-add-populated.svg)

### First Expense Added

![First Expense in Budget](images/budget-first-expense.svg)

### Set Monthly Budget

![Setting Monthly Budget Amount](images/budget-set-budget.svg)

### Add Expense for October

![Add Expense for October](images/budget-add-expense-october.svg)

### Show Different Months

![Show Different Months View](images/budget-show-different-months.svg)

### Budget Under Limit (20% or more remaining)

![Budget Under Monthly Limit](images/budget-under.svg)

### Budget Warning (less than 20% remaining)

![Budget Warning State](images/budget-warning.svg)

### Budget Over Limit (more expenses than income for the month)

![Budget Over Monthly Limit](images/budget-over.svg)

### Edit Expense

![Edit Expense Dialog](images/budget-edit.svg)

### Edit Expense Complete

![Expense Edit Completed](images/budget-edit-complete.svg)

### Delete Expense

![Delete Expense Confirmation](images/budget-expense-delete.svg)

### Delete Expense Complete

![Expense Deletion Complete](images/budget-expense-delete-complete.svg)

### Track Different Month

![Track Different Month Dialog](images/budget-track-different-month.svg)

### Track Different Month Result

![Different Month Tracking Result](images/budget-tack-different-month-result.svg)

### Set New Budget

![Setting New Budget Amount](images/budget-set-new-budget.svg)

### Sort Expenses

![Sort Expenses View](images/budget-sort.svg)

### Data Files Example (Windows 11 - AppData)

![Data Storage Structure](images/data.png)
