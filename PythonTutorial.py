# print("Hello World!")
# import pandas as pd
# import inspect as ins
# print(dir(pd.__all__))

from fpdf import FPDF

# Create a PDF class
class PDF(FPDF):
    def header(self):
        self.set_font("Arial", "B", 14)
        self.cell(0, 10, "Python Attributes & Magic Methods Cheat Sheet", border=False, ln=True, align="C")
        self.ln(5)

    def chapter_title(self, title):
        self.set_font("Arial", "B", 12)
        self.set_text_color(30, 30, 120)
        self.cell(0, 10, title, ln=True)
        self.set_text_color(0, 0, 0)

    def chapter_body(self, body):
        self.set_font("Arial", "", 11)
        self.multi_cell(0, 8, body)
        self.ln()

# Initialize PDF
pdf = PDF()
pdf.add_page()

# Cheat sheet content
sections = {
    "1. Built-in Python Object/Class Attributes": [
        ("__dict__", "Returns the object’s writable attributes as a dictionary."),
        ("__class__", "Returns the class of the object."),
        ("__name__", "Name of the class/function/module."),
        ("__module__", "Name of the module in which a class is defined."),
        ("__doc__", "Documentation string (docstring) of an object/class/function."),
        ("__bases__", "Tuple of base classes (used in inheritance)."),
        ("__annotations__", "Stores function parameter or variable type hints."),
        ("__slots__", "Limits the attributes that can be assigned to instances."),
        ("__mro__", "Method Resolution Order (shows inheritance hierarchy).")
    ],
    "2. Common Special Methods (Magic Methods)": [
        ("__init__()", "Constructor called when a new object is created."),
        ("__str__()", "User-friendly string (used in print())."),
        ("__repr__()", "Formal string for debugging/logging."),
        ("__len__()", "Defines len() behavior."),
        ("__getitem__()", "Enables indexing (obj[key])."),
        ("__setitem__()", "Enables assignment (obj[key] = value)."),
        ("__delitem__()", "Enables deletion (del obj[key])."),
        ("__call__()", "Makes an object callable like a function."),
        ("__eq__(), __lt__()", "Used for comparisons (==, <, >)."),
        ("__add__()", "Defines behavior for the + operator."),
        ("__iter__(), __next__()", "Makes an object iterable in loops.")
    ],
    "3. Module-Level Attributes": [
        ("__file__", "File path of the module."),
        ("__package__", "Package name of the module."),
        ("__path__", "List of paths for packages."),
        ("__builtins__", "Points to built-in namespace like print, len, etc.")
    ],
    "4. Introspection and Utilities": [
        ("dir(obj)", "Lists all attributes and methods of an object."),
        ("vars(obj)", "Returns __dict__ of the object."),
        ("hasattr(obj, name)", "Checks if attribute exists."),
        ("getattr(obj, name)", "Gets value of an attribute."),
        ("setattr(obj, name, value)", "Sets value of an attribute."),
        ("delattr(obj, name)", "Deletes an attribute.")
    ]
}

# Add content to PDF
for title, items in sections.items():
    pdf.chapter_title(title)
    for attr, desc in items:
        pdf.chapter_body(f"{attr} — {desc}")

# Save PDF
pdf.output("Python_Attributes_CheatSheet.pdf")
