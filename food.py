import tkinter as tk
from tkinter import ttk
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


# ---------------- OPEN OTHER PAGES ---------------- #

def go_home():
    root.destroy()
    subprocess.Popen([sys.executable, "home_page.py"])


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

def open_house_price():
    root.destroy()
    subprocess.Popen([sys.executable, "house_prices.py"])





# ---------------- NAVIGATION BAR ---------------- #
nav_frame = tk.Frame(root, bg="#2fa4de")
nav_frame.pack(fill="x")

tk.Button(nav_frame, text="House prices", width=12,relief="flat", bg="#2fa4de",command=open_house_price).pack(side="left", padx=10, pady=5)
tk.Button(nav_frame, text="Education", width=12, bg="#2fa4de",relief="flat",command=open_education).pack(side="left", padx=10, pady=5)
tk.Button(nav_frame, text="Safety", width=12, bg="#2fa4de",relief="flat",command=open_safety).pack(side="left", padx=10, pady=5)
tk.Button(nav_frame, text="Shopping", width=12, bg="#2fa4de",relief="flat",command=open_shopping).pack(side="left", padx=10, pady=5)
tk.Button(nav_frame, text="Health and Fitness", width=15, bg="#2fa4de",relief="flat",command=open_health_fitness).pack(side="left", padx=10, pady=5)
tk.Button(nav_frame, text="Leisure", width=12, bg="#2fa4de",relief="flat",command=open_leisure).pack(side="left", padx=10, pady=5)
tk.Button(nav_frame, text="Transport", width=12, bg="#2fa4de",relief="flat",command=open_transport).pack(side="left", padx=10, pady=5)
tk.Button(nav_frame, text="Food", width=12, bg="#2fa4de",relief="flat",command=open_food).pack(side="left", padx=10, pady=5)
tk.Button(nav_frame, text="Support and Report", width=15, bg="#2fa4de",relief="flat",command=open_support_report).pack(side="left", padx=10, pady=5)



# ---------------- DESCRIPTION ---------------- #
desc_frame = tk.Frame(root, bg="white")
desc_frame.pack(fill="x", pady=15)

tk.Label(
    desc_frame,
    text="Food page",
    font=("Arial", 16, "bold"),
    bg="white"
).pack()

tk.Label(
    desc_frame,
    text="This table ranks London boroughs based on food options. "
         "Rank 1 represents the borough with the most restaurants and cafes.",
    font=("Arial", 11),
    bg="white"
).pack(pady=5)


# ---------------- TABLE FRAME ---------------- #
table_frame = tk.Frame(root)
table_frame.pack(fill="both", expand=True, padx=20, pady=10)


# ---------------- COLUMNS ---------------- #
columns = (
    "Borough",
    "No. of Restaurants",
    "No. of Cafes",
    "No. of Bars",
    "No. of Fast Food Chains",
    "No. of Bakeries",
    "Average Ranking"
)

tree = ttk.Treeview(table_frame, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=150, anchor="center")

# ---------------- DATA ---------------- #
food_data = [
    ("Barking and Dagenham", 60, 30, 15, 10, 5),
    ("Barnet", 180, 90, 60, 40, 20),
    ("Bexley", 120, 60, 30, 20, 10),
    ("Brent", 250, 120, 90, 60, 25),
    ("Bromley", 160, 80, 50, 30, 15),
    ("Camden", 220, 120, 80, 50, 30),
    ("Croydon", 230, 110, 75, 50, 20),
    ("Ealing", 200, 95, 70, 45, 20),
    ("Enfield", 150, 70, 50, 30, 15),
    ("Greenwich", 260, 130, 90, 60, 30),
    ("Hackney", 240, 120, 80, 50, 25),
    ("Hammersmith and Fulham", 220, 110, 75, 50, 25),
    ("Haringey", 140, 70, 40, 25, 10),
    ("Harrow", 150, 70, 45, 30, 15),
    ("Havering", 130, 60, 40, 25, 10),
    ("Hillingdon", 170, 80, 60, 40, 20),
    ("Hounslow", 190, 90, 65, 40, 20),
    ("Islington", 260, 140, 100, 70, 35),
    ("Kensington and Chelsea", 280, 150, 110, 70, 35),
    ("Kingston upon Thames", 170, 85, 60, 35, 15),
    ("Lambeth", 240, 120, 85, 60, 30),
    ("Lewisham", 180, 85, 60, 40, 20),
    ("Merton", 160, 80, 55, 35, 15),
    ("Newham", 220, 110, 75, 50, 25),
    ("Redbridge", 170, 80, 55, 35, 15),
    ("Richmond upon Thames", 180, 90, 65, 40, 20),
    ("Southwark", 250, 130, 90, 60, 30),
    ("Sutton", 140, 70, 40, 25, 10),
    ("Tower Hamlets", 260, 130, 95, 60, 30),
    ("Waltham Forest", 180, 85, 60, 40, 20),
    ("Wandsworth", 200, 100, 70, 45, 20),
    ("Westminster", 350, 200, 150, 100, 50),
    ("City of London", 200, 100, 80, 60, 30)
]
# ---------------- PROCESS ---------------- #
processed = []

for b, r, c, bars, fast, bake in food_data:
    processed.append({
        "borough": b,
        "restaurants": r,
        "cafes": c,
        "bars": bars,
        "fast": fast,
        "bakeries": bake
    })

# ---------------- RANK FUNCTION ---------------- #
def assign_rank(data, key, reverse=True):
    sorted_list = sorted(data, key=lambda x: x[key], reverse=reverse)
    rank = 1
    prev = None

    for i, item in enumerate(sorted_list):
        if prev != item[key]:
            rank = i + 1
        item[f"rank_{key}"] = rank
        prev = item[key]

# Apply ranking (higher = better)
assign_rank(processed, "restaurants")
assign_rank(processed, "cafes")
assign_rank(processed, "bars")
assign_rank(processed, "fast")
assign_rank(processed, "bakeries")

# ---------------- AVERAGE RANK ---------------- #
for item in processed:
    item["avg_rank"] = (
        item["rank_restaurants"] +
        item["rank_cafes"] +
        item["rank_bars"] +
        item["rank_fast"] +
        item["rank_bakeries"]
    ) / 5

# ---------------- SORT ---------------- #
processed.sort(key=lambda x: x["avg_rank"])

# ---------------- INSERT ---------------- #
for item in processed:
    tree.insert("", tk.END, values=(
        item["borough"],
        item["restaurants"],
        item["cafes"],
        item["bars"],
        item["fast"],
        item["bakeries"],
        f"{item['avg_rank']:.2f}"   # ✅ 2 decimal places
    ))

tree.pack(fill="both", expand=True)

# ---------------- SCROLLBAR ---------------- #
scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y")

# ---------------- FOOTER ---------------- #
tk.Label(root, text="London Borough Finder © 2026").pack()

root.mainloop()