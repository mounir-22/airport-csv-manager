import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import os
import re
import datetime
import sys
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def resource_path(relative_path):
    """Get absolute path to resource, works for dev and for PyInstaller"""
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

class CSVEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("CSV Editor - Excel-like Interface")
        self.root.geometry("1000x700")
        # Data directory and current file
        self.root = root
        # Use resource_path to find bundled files, fallback to current directory
        try:
            self.data_dir = sys._MEIPASS  # PyInstaller bundle location
        except AttributeError:
            self.data_dir = os.path.dirname(os.path.abspath(__file__))  # Development
        
        # try to start with an existing file
        # default file path (fallback)
        self.file_path = os.path.join(self.data_dir, 'file.csv')
        self.df = None

        # discover available month CSVs and pick a default if possible
        month_files = self.discover_month_files()
        if month_files:
            # pick the first one (sorted)
            self.file_path = os.path.join(self.data_dir, month_files[0])

        self.load_data()
        
        # Configure styles for alternating colors
        self.setup_styles()
        
        # Create GUI
        self.create_widgets()
        self.populate_table()
        
    def load_data(self):
        """Load CSV data"""
        try:
            self.df = pd.read_csv(self.file_path)
        except FileNotFoundError:
            # Create a sample dataframe if file doesn't exist
            self.df = pd.DataFrame({
                'Date': ['2023-01-01', '2023-01-02', '2023-01-03'],
                'Column1': [0, 1, 0],
                'Column2': [1, 0, 1],
                'Column3': [0, 0, 1]
            })
            self.save_data()
    
    def setup_styles(self):
        """Setup alternating column colors and grid styles"""
        style = ttk.Style()
        
        # Configure treeview with grid lines and alternating colors
        style.configure("Treeview", 
                       rowheight=28,
                       borderwidth=1,
                       relief="solid",
                       fieldbackground="white")
        
        style.configure("Treeview.Heading",
                       background="#4472C4",
                       foreground="black",
                       font=("Arial", 10, "bold"),
                       borderwidth=1,
                       relief="solid",
                       padding=5)
        
        # Configure selection colors
        style.map("Treeview",
                 background=[('selected', '#0078D4')],
                 foreground=[('selected', 'white')])
        
        style.map("Treeview.Heading",
                 background=[('active', '#365F91')])
        
        # Configure treeview item styling
        style.configure("Treeview.Item",
                       borderwidth=1,
                       relief="solid")
    
    def create_widgets(self):
        """Create the main interface"""
        # Main frame
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title
        title_label = ttk.Label(main_frame, text="CSV Editor", font=("Arial", 16, "bold"))
        title_label.pack(pady=(0, 10))
        
        # Button frame and CSV selector
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(0, 10))

        # CSV chooser (month files)
        ttk.Label(button_frame, text="Select CSV:").pack(side=tk.LEFT, padx=(0,5))
        self.csv_var = tk.StringVar()
        self.csv_combobox = ttk.Combobox(button_frame, textvariable=self.csv_var, state='readonly', width=20)
        self.csv_combobox.pack(side=tk.LEFT)
        self.refresh_csv_list()
        self.csv_combobox.bind('<<ComboboxSelected>>', lambda e: self.on_csv_selected())

        ttk.Button(button_frame, text="New Month", command=self.new_month_dialog).pack(side=tk.LEFT, padx=5)

        ttk.Button(button_frame, text="Save Changes", command=self.save_data).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Add Row", command=self.add_row).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Delete Row", command=self.delete_row).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Show Graph", command=self.show_graph).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Make Report", command=self.open_report_dialog).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Refresh", command=self.refresh_data).pack(side=tk.LEFT, padx=5)
        
        # Table frame with scrollbars
        table_frame = ttk.Frame(main_frame)
        table_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create Treeview with scrollbars and Excel-like styling
        self.tree = ttk.Treeview(table_frame, style="Treeview")
        
        # Configure grid lines and cell borders
        self.tree.configure(show="tree headings")
        
        # Vertical scrollbar
        v_scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=v_scrollbar.set)
        
        # Horizontal scrollbar
        h_scrollbar = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(xscrollcommand=h_scrollbar.set)
        
        # Pack scrollbars and treeview
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)
        self.tree.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)
        
        # Bind double-click for editing
        self.tree.bind("<Double-1>", self.on_double_click)
        
    def populate_table(self):
        """Populate the table with data"""
        # Clear existing data
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Set up columns
        columns = list(self.df.columns)
        self.tree["columns"] = columns
        self.tree["show"] = "headings"
        
        # Define colors for alternating columns
        column_colors = ['#f0f8ff', '#e6f3ff', '#ddeeff', '#d4e9ff', '#cce4ff', '#c3dfff']
        
        # Configure column headings and widths with alternating colors
        for i, col in enumerate(columns):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120, minwidth=80)
        
        # Insert data with alternating row colors
        for index, row in self.df.iterrows():
            # Alternate row colors
            if index % 2 == 0:
                self.tree.insert("", tk.END, values=list(row), tags=('evenrow',))
            else:
                self.tree.insert("", tk.END, values=list(row), tags=('oddrow',))
        
        # Configure row color tags with better contrast
        self.tree.tag_configure('evenrow', background='#ffffff', foreground='#000000')
        self.tree.tag_configure('oddrow', background='#f8f9fa', foreground='#000000')
        
        # Add column separator styling by configuring individual column tags
        for i, col in enumerate(columns):
            if i % 2 == 0:
                tag_name = f'col_{i}_even'
                self.tree.tag_configure(tag_name, background='#f0f8ff')
            else:
                tag_name = f'col_{i}_odd'
                self.tree.tag_configure(tag_name, background='#e6f3ff')

    # ---------------- CSV discovery / creation helpers ----------------
    def discover_month_files(self):
        """Return a sorted list of filenames matching MM-YYYY.csv or M-YYYY.csv patterns in data_dir"""
        files = []
        try:
            for name in os.listdir(self.data_dir):
                if re.match(r"^\d{1,2}-\d{4}\.csv$", name):
                    files.append(name)
        except Exception:
            return []
        # sort by year then month
        def keyfn(n):
            m, y = n.replace('.csv','').split('-')
            return (int(y), int(m))
        files.sort(key=keyfn)
        return files

    def refresh_csv_list(self):
        files = self.discover_month_files()
        # include 'file.csv' as a generic option
        if 'file.csv' not in files and os.path.exists(os.path.join(self.data_dir, 'file.csv')):
            files.insert(0, 'file.csv')
        self.csv_combobox['values'] = files
        # set current selection
        cur = os.path.basename(self.file_path)
        if cur in files:
            self.csv_var.set(cur)
        elif files:
            self.csv_var.set(files[0])

    def on_csv_selected(self):
        sel = self.csv_var.get()
        if not sel:
            return
        self.file_path = os.path.join(self.data_dir, sel)
        self.load_data()
        self.populate_table()

    def new_month_dialog(self):
        d = tk.Toplevel(self.root)
        d.title('Create New Month CSV')
        ttk.Label(d, text='Enter month (1-12):').pack(padx=8, pady=(8,2))
        month_var = tk.StringVar()
        ttk.Entry(d, textvariable=month_var).pack(padx=8, pady=2)
        ttk.Label(d, text='Enter year (e.g. 2025):').pack(padx=8, pady=(8,2))
        year_var = tk.StringVar()
        ttk.Entry(d, textvariable=year_var).pack(padx=8, pady=2)
        ttk.Label(d, text='Number of days (rows) to create:').pack(padx=8, pady=(8,2))
        days_var = tk.StringVar()
        ttk.Entry(d, textvariable=days_var).pack(padx=8, pady=2)

        def create():
            try:
                m = int(month_var.get())
                y = int(year_var.get())
                days = int(days_var.get())
                if not (1 <= m <= 12):
                    raise ValueError('month must be 1-12')
                if days < 1:
                    raise ValueError('days must be >=1')
            except Exception as e:
                messagebox.showerror('Invalid input', str(e))
                return
            fname = f"{m:02d}-{y}.csv"
            path = os.path.join(self.data_dir, fname)
            # create CSV with same style as file.csv header if exists, else a simple default
            header_src = os.path.join(self.data_dir, 'file.csv')
            if os.path.exists(header_src):
                try:
                    src_df = pd.read_csv(header_src, nrows=0)
                    cols = src_df.columns.tolist()
                except Exception:
                    cols = ['date', 'Column1', 'Column2']
            else:
                cols = ['date', 'Column1', 'Column2']
            rows = []
            for day in range(1, days + 1):
                # build date string
                try:
                    date_str = datetime.date(y, m, day).isoformat()
                except Exception:
                    # if invalid day for month, break
                    break
                row = [date_str] + [0] * (len(cols) - 1)
                rows.append(row)
            df_new = pd.DataFrame(rows, columns=cols)
            df_new.to_csv(path, index=False)
            messagebox.showinfo('Created', f'Created {fname} with {len(df_new)} rows')
            d.destroy()
            # refresh combobox and select new file
            self.refresh_csv_list()
            self.csv_var.set(fname)
            self.on_csv_selected()

        ttk.Button(d, text='Create', command=create).pack(pady=8)
        ttk.Button(d, text='Cancel', command=d.destroy).pack()
    
    def on_double_click(self, event):
        """Handle double-click for editing cells"""
        item = self.tree.selection()[0]
        column = self.tree.identify_column(event.x)
        
        # Convert column id to column name
        col_index = int(column.replace('#', '')) - 1
        col_name = list(self.df.columns)[col_index]
        
        # Get current value
        current_value = self.tree.item(item)["values"][col_index]
        
        # Create edit window
        self.edit_cell(item, col_name, col_index, current_value)
    
    def edit_cell(self, item, col_name, col_index, current_value):
        """Create edit dialog for cell"""
        edit_window = tk.Toplevel(self.root)
        edit_window.title(f"Edit {col_name}")
        edit_window.geometry("300x150")
        edit_window.grab_set()
        
        # Center the window
        edit_window.transient(self.root)
        
        # Create input field
        ttk.Label(edit_window, text=f"Edit value for {col_name}:").pack(pady=10)
        
        entry_var = tk.StringVar(value=str(current_value))
        entry = ttk.Entry(edit_window, textvariable=entry_var, width=30)
        entry.pack(pady=10)
        entry.focus()
        entry.select_range(0, tk.END)
        
        # For binary columns, add toggle buttons
        if col_name.lower() != 'date' and str(current_value) in ['0', '1']:
            button_frame = ttk.Frame(edit_window)
            button_frame.pack(pady=5)
            
            ttk.Button(button_frame, text="Set to 0", 
                      command=lambda: entry_var.set("0")).pack(side=tk.LEFT, padx=5)
            ttk.Button(button_frame, text="Set to 1", 
                      command=lambda: entry_var.set("1")).pack(side=tk.LEFT, padx=5)
        
        def save_edit():
            new_value = entry_var.get()
            
            # Update the treeview
            values = list(self.tree.item(item)["values"])
            values[col_index] = new_value
            self.tree.item(item, values=values)
            
            # Update the dataframe
            row_index = self.tree.index(item)
            self.df.iloc[row_index, col_index] = new_value
            
            edit_window.destroy()
        
        def cancel_edit():
            edit_window.destroy()
        
        # Buttons
        button_frame2 = ttk.Frame(edit_window)
        button_frame2.pack(pady=10)
        
        ttk.Button(button_frame2, text="Save", command=save_edit).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame2, text="Cancel", command=cancel_edit).pack(side=tk.LEFT, padx=5)
        
        # Bind Enter key to save
        entry.bind("<Return>", lambda e: save_edit())
        edit_window.bind("<Escape>", lambda e: cancel_edit())
    
    def save_data(self):
        """Save data to CSV file"""
        try:
            self.df.to_csv(self.file_path, index=False)
            messagebox.showinfo("Success", "Data saved successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save data: {str(e)}")
    
    def add_row(self):
        """Add a new row"""
        # Create new row with default values
        new_row = {}
        for col in self.df.columns:
            if col.lower() == 'date':
                new_row[col] = '2023-01-01'  # Default date
            else:
                new_row[col] = 0  # Default to 0 for other columns
        
        # Add to dataframe
        self.df = pd.concat([self.df, pd.DataFrame([new_row])], ignore_index=True)
        
        # Refresh table
        self.populate_table()
    
    def delete_row(self):
        """Delete selected row"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a row to delete.")
            return
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete the selected row?"):
            item = selection[0]
            row_index = self.tree.index(item)
            
            # Remove from dataframe
            self.df = self.df.drop(self.df.index[row_index]).reset_index(drop=True)
            
            # Refresh table
            self.populate_table()
    
    def refresh_data(self):
        """Refresh data from file"""
        self.load_data()
        self.populate_table()
        messagebox.showinfo("Success", "Data refreshed from file!")
    
    def show_graph(self):
        """Show graph of the sum of 1s per row (date as x-axis) with user-selected graph type"""
        try:
            # Ensure the first column is treated as the date
            date_column = self.df.columns[0]  # Assume the first column contains the dates

            # Sum the 1s for each row (excluding the date column)
            numeric_data = self.df.iloc[:, 1:].apply(pd.to_numeric, errors='coerce').fillna(0).astype(int)
            daily_sums = numeric_data.sum(axis=1)

            # Use the first column as the x-axis (dates)
            dates = self.df[date_column]

            # Ask the user for the graph type
            graph_type = tk.StringVar()

            def plot_graph():
                # Create graph window
                graph_window = tk.Toplevel(self.root)
                graph_window.title("Graph")
                graph_window.geometry("800x600")

                # Create matplotlib figure
                fig, ax = plt.subplots(figsize=(10, 6))

                if graph_type.get() == "Bar":
                    ax.bar(dates, daily_sums, color='skyblue', edgecolor='navy')
                elif graph_type.get() == "Line":
                    ax.plot(dates, daily_sums, marker='o', color='skyblue', linewidth=2)
                elif graph_type.get() == "Stacked Bar":
                    numeric_data.T.plot(kind='bar', stacked=True, ax=ax, colormap='coolwarm')
                    ax.set_xticks(range(len(dates)))
                    ax.set_xticklabels(dates, rotation=45)
                elif graph_type.get() == "Pie":
                    daily_sums.plot(kind='pie', ax=ax, autopct='%1.1f%%', startangle=90, colormap='viridis')
                    ax.set_ylabel("")
                elif graph_type.get() == "Heatmap":
                    import seaborn as sns
                    sns.heatmap(numeric_data, annot=True, fmt="d", cmap="YlGnBu", ax=ax, cbar=True)
                    ax.set_xticklabels(self.df.columns[1:], rotation=45)
                    ax.set_yticklabels(dates, rotation=0)
                elif graph_type.get() == "Area":
                    daily_sums.plot(kind='area', ax=ax, color='skyblue', alpha=0.7)
                elif graph_type.get() == "Scatter":
                    ax.scatter(dates, daily_sums, color='skyblue', edgecolor='navy')
                elif graph_type.get() == "Radar":
                    from math import pi
                    categories = self.df.columns[1:]
                    values = numeric_data.sum(axis=0).values
                    values = list(values) + [values[0]]  # Close the radar chart
                    angles = [n / float(len(categories)) * 2 * pi for n in range(len(categories))]
                    angles += angles[:1]
                    ax = plt.subplot(111, polar=True)
                    ax.plot(angles, values, linewidth=2, linestyle='solid')
                    ax.fill(angles, values, alpha=0.4)
                    ax.set_xticks(angles[:-1])
                    ax.set_xticklabels(categories)
                elif graph_type.get() == "Box Plot":
                    numeric_data.boxplot(ax=ax)
                elif graph_type.get() == "Cumulative Line":
                    daily_sums.cumsum().plot(kind='line', ax=ax, marker='o', color='skyblue', linewidth=2)
                else:
                    messagebox.showwarning("Warning", "Invalid graph type selected.")
                    return

                ax.set_title("Graph", fontsize=14, fontweight='bold')
                ax.set_xlabel("Date", fontsize=12)
                ax.set_ylabel("Values", fontsize=12)
                ax.tick_params(axis='x', rotation=45)

                plt.tight_layout()

                # Embed plot in tkinter window
                canvas = FigureCanvasTkAgg(fig, graph_window)
                canvas.draw()
                canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

                # Add close button
                ttk.Button(graph_window, text="Close", 
                          command=graph_window.destroy).pack(pady=10)

            # Create a selection window for graph type
            selection_window = tk.Toplevel(self.root)
            selection_window.title("Select Graph Type")
            selection_window.geometry("300x400")

            ttk.Label(selection_window, text="Choose Graph Type:", font=("Arial", 12)).pack(pady=10)

            graph_types = [
                "Bar", "Line", "Stacked Bar", "Pie", "Heatmap", 
                "Area", "Scatter", "Radar", "Box Plot", "Cumulative Line"
            ]

            for gtype in graph_types:
                ttk.Radiobutton(selection_window, text=gtype, variable=graph_type, value=gtype).pack(pady=5)

            ttk.Button(selection_window, text="Plot Graph", command=lambda: [selection_window.destroy(), plot_graph()]).pack(pady=20)

        except Exception as e:
            messagebox.showerror("Error", f"Failed to create graph: {str(e)}")

    def open_report_dialog(self):
        """Open a dialog to collect report inputs and call the report generator."""
        dialog = tk.Toplevel(self.root)
        dialog.title("Make Report")

        # instructions
        ttk.Label(dialog, text="Fill the fields below (leave blank to use a sample value):").pack(pady=8)

        # Use the fixed block headers defined in the report generator
        from report_generator import DEFAULT_BLOCKS
        # flatten headers from blocks into a single ordered list
        headers = []
        for b in DEFAULT_BLOCKS:
            headers.extend(b['headers'])

        entries = {}

        # Create a scrollable area for the many input fields
        container = ttk.Frame(dialog)
        container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        canvas = tk.Canvas(container, borderwidth=0, highlightthickness=0)
        scrollbar = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)

        scrollable_frame.bind(
            "<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Mousewheel support (Windows / Mac / Linux differences)
        def _on_mousewheel(event):
            delta = 0
            if getattr(event, 'num', None) == 5 or getattr(event, 'delta', 0) < 0:
                delta = 1
            elif getattr(event, 'num', None) == 4 or getattr(event, 'delta', 0) > 0:
                delta = -1
            try:
                canvas.yview_scroll(delta, "units")
            except Exception:
                # widget may have been destroyed; ignore
                pass

        # Bind mousewheel to canvas
        canvas.bind_all("<MouseWheel>", _on_mousewheel)
        canvas.bind_all("<Button-4>", _on_mousewheel)
        canvas.bind_all("<Button-5>", _on_mousewheel)

        for header in headers:
            ttk.Label(scrollable_frame, text=header).pack(anchor='w')
            var = tk.StringVar(value="")
            ent = ttk.Entry(scrollable_frame, textvariable=var, width=60)
            ent.pack(fill=tk.X, pady=2)
            entries[header] = var

        # index input
        ttk.Label(dialog, text="Row index to extract from file.csv (1-based, leave empty to skip):").pack(pady=(8,2))
        index_var = tk.StringVar()
        ttk.Entry(dialog, textvariable=index_var).pack()

        def submit_report():
            # build user_values dict from entries (only include non-empty values)
            user_values = {k: v.get() for k, v in entries.items() if v.get().strip() != ""}
            idx = index_var.get().strip()
            if idx:
                try:
                    ss_index = int(idx)
                    if ss_index < 1:
                        raise ValueError('Index must be >= 1')
                except Exception as e:
                    messagebox.showerror('Invalid index', f'Row index must be a positive integer: {e}')
                    return
            else:
                ss_index = None
            try:
                from report_generator import generate_report
                out = generate_report(user_values=user_values, ss_index=ss_index, source_file=self.file_path)
                messagebox.showinfo("Report", f"Report image created: {out}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to create report: {e}")
            dialog.destroy()

        btn_frame = ttk.Frame(dialog)
        btn_frame.pack(pady=10)
        ttk.Button(btn_frame, text="Create Report", command=submit_report).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Cancel", command=dialog.destroy).pack(side=tk.LEFT, padx=5)

def main():
    root = tk.Tk()
    app = CSVEditor(root)
    root.mainloop()

if __name__ == "__main__":
    main()
