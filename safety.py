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

# ---------------- FUNCTIONS ---------------- #
def go_home():
    root.destroy()
    subprocess.Popen([sys.executable, "home_page.py"])

def open_house_price():
    root.destroy()
    subprocess.Popen([sys.executable, "house_prices.py"])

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
    text="Safety page",
    font=("Arial", 16, "bold"),
    bg="white"
).pack()

tk.Label(
    desc_frame,
    text="This table ranks London boroughs based on safety metrics. "
         "Rank 1 represents the safest borough.",
    font=("Arial", 11),
    bg="white"
).pack(pady=5)

# ---------------- TABLE FRAME ---------------- #
table_frame = tk.Frame(root)
table_frame.pack(fill="both", expand=True, padx=20, pady=10)

# ---------------- COLUMNS ---------------- #
columns = (
    "Borough",
    "Crime Rate (per 1,000 residents)",
    "Common Crimes",
    "Trend",
    "Response",
    "*% of Residents Who Feel Safe",
    "policestations",
    "Average Ranking"
)

tree = ttk.Treeview(table_frame, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=130, anchor="center")

safety_data = [
    ("Barking and Dagenham", 82, "Violence, Theft","⬇ 2%","9 mins","68%",4),
    ("Barnet", 62, "Theft, Burglary","⬆ 1%","11 mins","78%",2),
    ("Bexley", 55, "Theft, Burglary","⬆ 1%","12 mins","81%",1),
    ("Brent", 88, "Violence, Theft","⬇ 3%","8 mins","67%",4),
    ("Bromley", 50, "Theft, Vandalism","⬆ 2%","12 mins","82%",1),
    ("Croydon", 95, "Violence, Theft","⬇ 2%","8 mins","65%",5),
    ("Ealing", 78, "Theft, Burglary","⬆ 1%","10 mins","72%",3),
    ("Enfield", 80, "Theft, Violence","⬇ 2%","9 mins","70%",3),
    ("Camden", 110, "Theft, Robbery","⬇ 4%","7 mins","69%",4),
    ("Greenwich", 85, "Theft, Burglary","⬆ 2%","10 mins","71%",3),
    ("Hackney", 120, "Violence, Theft","⬇ 3%","7 mins","64%",5),
    ("Hammersmith and Fulham", 95, "Theft, Robbery","⬆ 1%","8 mins","70%",4),
    ("Haringey", 105, "Violence, Theft","⬆ 2%","7 mins","66%",5),
    ("Harrow", 48, "Theft, Burglary","⬇ 1%","12 mins","83%",1),
    ("Havering", 42, "Theft, Vandalism","⬆ 1%","13 mins","85%",1),
    ("Hillingdon", 70, "Violence, Theft","⬇ 2%","9 mins","73%",3),
    ("Hounslow", 82, "Theft, Burglary","⬆ 2%","10 mins","71%",3),
    ("Islington", 115, "Violence, Theft","⬇ 4%","6 mins","67%",5),
    ("Kensington and Chelsea", 98, "Theft, Robbery","⬆ 1%","9 mins","74%",3),
    ("Lambeth", 125, "Violence, Theft","⬇ 3%","7 mins","65%",5),
    ("Lewisham", 100, "Theft, Violence","⬆ 2%","8 mins","69%",4),
    ("Southwark", 108, "Violence, Theft","⬇ 2%","7 mins","68%",4),
    ("Sutton", 45, "Theft, Burglary","⬆ 1%","12 mins","84%",1),
    ("Tower Hamlets", 102, "Theft, Robbery","⬇ 3%","8 mins","69%",4),
    ("Kingston upon Thames", 52, "Theft, Burglary","⬆ 1%","11 mins","82%",1),
    ("Waltham Forest", 90, "Violence, Theft","⬇ 2%","9 mins","70%",3),
    ("Merton", 60, "Theft, Vandalism","⬆ 1%","10 mins","76%",2),
    ("Newham", 110, "Violence, Theft","⬇ 3%","8 mins","66%",5),
    ("Redbridge", 75, "Theft, Burglary","⬆ 1%","10 mins","73%",3),
    ("Richmond upon Thames", 40, "Theft, Vandalism","⬇ 1%","13 mins","86%",1),
    ("Wandsworth", 85, "Violence, Theft","⬆ 2%","9 mins","71%",3),
    ("Westminster", 140, "Theft, Robbery","⬇ 5%","6 mins","66%",5),
    ("City of London", 130, "Theft, Fraud","⬇ 4%","6 mins","68%",4)
]


# ---------------- PROCESS ---------------- #
processed = []

for b, crime, Commoncrimes, trend, response, safe, policestations in safety_data:
    processed.append({
        "borough": b,
        "crime": crime,
        "crimes": Commoncrimes,
        "trend": trend,
        "response": int(response.replace(" mins","")),
        "feelsafe": int(safe.replace("%","")),
        "policestations": policestations
    })

# ---------------- RANKING ---------------- #
for key in ["crime", "response"]:
    sorted_list = sorted(processed, key=lambda x: x[key])
    for i, item in enumerate(sorted_list):
        item[f"rank_{key}"] = i + 1

for key in ["feelsafe", "policestations"]:
    sorted_list = sorted(processed, key=lambda x: x[key], reverse=True)
    for i, item in enumerate(sorted_list):
        item[f"rank_{key}"] = i + 1

# ---------------- AVERAGE ---------------- #
for item in processed:
    item["avg_rank"] = (
        item["rank_crime"] +
        item["rank_response"] +
        item["rank_feelsafe"] +
        item["rank_policestations"]
    ) / 4

# ---------------- SORT ---------------- #
processed.sort(key=lambda x: x["avg_rank"])

# ---------------- INSERT ---------------- #
for item in processed:
    tree.insert("", tk.END, values=(
        item["borough"],
        item["crime"],
        item["crimes"],
        item["trend"],
        f"{item['response']} mins",
        f"{item['feelsafe']}%",
        item["policestations"],
        f"{item['avg_rank']:.2f}"
    ))

tree.pack(fill="both", expand=True)

# ---------------- SCROLLBAR ---------------- #
scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y")

# ---------------- FOOTER ---------------- #
tk.Label(root, text="London Borough Finder © 2026").pack()

root.mainloop()