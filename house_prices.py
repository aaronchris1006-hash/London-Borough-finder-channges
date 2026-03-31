import tkinter as tk
from tkinter import ttk, messagebox
import subprocess
import sys


# ---------------- MAIN WINDOW ---------------- #
root = tk.Tk()
root.title("London Borough Finder")
root.geometry("1100x700")

# ---------------- TOP HEADER ---------------- #
header_frame = tk.Frame(root, bg="#3db4f2", height=100)
header_frame.pack(fill="x")

tk.Label(
    header_frame,
    text="London Borough Finder",
    bg="#3db4f2",
    fg="black",
    font=("Arial", 22, "bold")
).pack(pady=15)

# ---------------- FUNCTIONS ---------------- #
def open_house_price():
    pass

def open_safety():
    root.destroy()
    subprocess.Popen([sys.executable, "safety.py"])

def open_education():
    root.destroy()
    subprocess.Popen([sys.executable, "education.py"])

def open_transport():
    root.destroy()
    subprocess.Popen([sys.executable, "transport.py"])

def open_leisure():
    root.destroy()
    subprocess.Popen([sys.executable, "leisure.py"])

def open_shopping():
    root.destroy()
    subprocess.Popen([sys.executable, "shopping.py"])

def open_health_fitness():
    root.destroy()
    subprocess.Popen([sys.executable, "health_fitness.py"])

def open_food():
    root.destroy()
    subprocess.Popen([sys.executable, "food.py"])

def open_support_report():
    root.destroy()
    subprocess.Popen([sys.executable, "support_report.py"])




# ---------------- NAV BAR ---------------- #
nav_frame = tk.Frame(root, bg="#2fa4de")
nav_frame.pack(fill="x")

buttons = [
    ("House prices", open_house_price),
    ("Education", open_education),
    ("Safety", open_safety),
    ("Shopping", open_shopping),
    ("Health and Fitness", open_health_fitness),
    ("Leisure", open_leisure),
    ("Transport", open_transport),
    ("Food", open_food),
    ("Support and Report", open_support_report)
]

for text, cmd in buttons:
    tk.Button(nav_frame, text=text, width=15, bg="#2fa4de", relief="flat", command=cmd)\
        .pack(side="left", padx=5, pady=5)

# ---------------- DESCRIPTION ---------------- #
desc_frame = tk.Frame(root, bg="white")
desc_frame.pack(fill="x", pady=15)

tk.Label(
    desc_frame,
    text="Average House Prices",
    font=("Arial", 16, "bold"),
    bg="white"
).pack()

tk.Label(
    desc_frame,
    text="This table ranks London boroughs based on average house prices. "
         "Rank 1 represents the borough with the lowest average prices.",
    font=("Arial", 11),
    bg="white"
).pack(pady=5)

# ---------------- TABLE ---------------- #
table_frame = tk.Frame(root)
table_frame.pack(fill="both", expand=True, padx=20, pady=10)

columns = (
    "Borough",
    "Average 1 Bedroom Price(Renting per month)",
    "Average 2 Bedroom Price (Renting per month)",
    "Average 3 Bedroom Price (Renting per month)",
    "Average Ranking"
)

tree = ttk.Treeview(table_frame, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=180, anchor="center")

houseprice_data = [
    ("Barnet", "£1,300", "£1,600", "£2,000"),
    ("Barking and Dagenham", "£1,000", "£1,300", "£1,600"),
    ("Bexley", "£1,100", "£1,400", "£1,700"),
    ("Brent", "£1,400", "£1,800", "£2,200"),
    ("Bromley", "£1,100", "£1,400", "£1,800"),
    ("Camden", "£1,900", "£2,400", "£3,000"),
    ("Croydon", "£1,200", "£1,500", "£1,900"),
    ("Ealing", "£1,400", "£1,800", "£2,300"),
    ("Enfield", "£1,200", "£1,500", "£1,900"),
    ("Greenwich", "£1,300", "£1,700", "£2,100"),
    ("Hackney", "£1,800", "£2,300", "£2,800"),
    ("Hammersmith and Fulham", "£1,900", "£2,400", "£3,000"),
    ("Haringey", "£1,400", "£1,800", "£2,200"),
    ("Harrow", "£1,200", "£1,500", "£1,900"),
    ("Havering", "£1,000", "£1,300", "£1,600"),
    ("Hillingdon", "£1,200", "£1,500", "£1,900"),
    ("Hounslow", "£1,400", "£1,800", "£2,300"),
    ("Islington", "£2,000", "£2,500", "£3,100"),
    ("Kensington and Chelsea", "£2,200", "£2,800", "£3,500"),
    ("Kingston upon Thames", "£1,300", "£1,700", "£2,100"),
    ("Lambeth", "£1,700", "£2,200", "£2,700"),
    ("Lewisham", "£1,300", "£1,700", "£2,100"),
    ("Merton", "£1,300", "£1,700", "£2,100"),
    ("Newham", "£1,400", "£1,800", "£2,200"),
    ("Redbridge", "£1,300", "£1,700", "£2,100"),
    ("Richmond upon Thames", "£1,600", "£2,100", "£2,700"),
    ("Southwark", "£1,800", "£2,300", "£2,900"),
    ("Sutton", "£1,100", "£1,400", "£1,800"),
    ("Tower Hamlets", "£1,700", "£2,200", "£2,800"),
    ("Waltham Forest", "£1,400", "£1,800", "£2,200"),
    ("Wandsworth", "£1,600", "£2,100", "£2,700"),
    ("Westminster", "£2,200", "£2,800", "£3,500"),
    ("City of London", "£2,300", "£2,900", "£3,600")
]
# ---------------- PROCESS ---------------- #
processed = []

for borough, bedroomprices1, bedroomprices2, bedroomprices3 in houseprice_data:
    processed.append({
        "borough": borough,
        "bedroom1": bedroomprices1,
        "bedroom2": bedroomprices2,
        "bedroom3": bedroomprices3,
        "bedroomdata1": int(bedroomprices1.replace("£","").replace(",","")),
        "bedroomdata2": int(bedroomprices2.replace("£","").replace(",","")),
        "bedroomdata3": int(bedroomprices3.replace("£","").replace(",",""))
    })

# Rank each category
for key in ["bedroomdata1", "bedroomdata2", "bedroomdata3"]:
    sorted_list = sorted(processed, key=lambda x: x[key])
    for i, item in enumerate(sorted_list):
        item[f"rank_{key}"] = i + 1

# Final score
for item in processed:
    item["score"] = (item["rank_bedroomdata1"] + item["rank_bedroomdata2"] + item["rank_bedroomdata3"]) / 3

# Sort by score
processed.sort(key=lambda x: x["score"])

# Insert with average ranking (2 decimal places)
for item in processed:
    avg_rank = f"{item['score']:.2f}"  # format to 2 decimal places

    tree.insert("", tk.END, values=(
        item["borough"],
        item["bedroom1"],
        item["bedroom2"],
        item["bedroom3"],
        avg_rank
    ))

tree.pack(fill="both", expand=True)

# Scrollbar
scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y")

# Footer
tk.Label(root, text="London Borough Finder © 2026").pack()

root.mainloop()

