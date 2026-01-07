import tkinter as tk
from tkinter import messagebox
from tkinter import ttk  
def check_health():
    try:
        age_input = age_entry.get()
        weight_input = weight_entry.get()
        if not age_input or not weight_input:
            messagebox.showerror("Input Error", "Please enter Age and Weight.")
            return
        age = float(age_input)
        weight = float(weight_input)
        temp = float(temp_entry.get())
        if age > 12:
            messagebox.showwarning("Age Limit", "⚠️ This system is strictly for babies under 12 months (1 Year).")
            return
        breathing = breathing_var.get()
        feeding = feeding_var.get()
        poop_status = poop_var.get()  
        has_cough = cough_var.get()
        has_runny_nose = runny_nose_var.get()
        has_ear_pulling = ear_var.get()
        has_vomit = vomit_var.get()
        has_gas = gas_var.get()
        has_rash = rash_var.get()
        severity = "🟢 Normal Health"
        doctor = "No Doctor Required"
        condition = "Healthy Baby"
        action = "- Maintain hygiene.\n- Ensure proper sleep and feeding."
        if breathing == "Fast / Grunting":
            severity = "🔴 CRITICAL RESPIRATORY ISSUE"
            doctor = "PULMONOLOGIST / ER IMMEDIATE"
            condition = "Respiratory Distress / Pneumonia"
            action = "- GO TO HOSPITAL NOW.\n- Keep baby upright.\n- Do not feed solids."
        elif temp > 39.0:
            severity = "🔴 HIGH FEVER EMERGENCY"
            doctor = "ER / PEDIATRICIAN"
            condition = "Hyperpyrexia (Severe Infection)"
            action = "- Sponge bath with lukewarm water immediately.\n- Administer fever medication if prescribed."
        elif (has_vomit == 1 and "Watery" in poop_status) or feeding == "Refusing Feed":
            severity = "🟠 DEHYDRATION RISK"
            doctor = "PEDIATRIC GASTROENTEROLOGIST"
            condition = "Acute Gastroenteritis (Stomach Flu)"
            action = "- Major risk is dehydration.\n- Give ORS (Oral Rehydration Solution) in small sips.\n- Check for wet diapers."
        elif "Hard" in poop_status and has_gas == 1:
            severity = "🟡 DIGESTIVE DISCOMFORT"
            doctor = "GENERAL PEDIATRICIAN"
            condition = "Constipation / Colic"
            action = "- Gentle tummy massage (clockwise).\n- Cycle baby's legs.\n- Warm bath."
        elif has_ear_pulling == 1 and (temp > 37.5 or feeding == "Less than normal"):
            severity = "🟠 INFECTION SUSPECTED"
            doctor = "ENT SPECIALIST / PEDIATRICIAN"
            condition = "Otitis Media (Ear Infection)"
            action = "- Do not insert anything into the ear.\n- Use warm compress behind the ear.\n- Doctor consultation required."
        elif (has_cough == 1 or has_runny_nose == 1) and temp > 37.5:
            severity = "🟡 VIRAL INFECTION"
            doctor = "GENERAL PEDIATRICIAN"
            condition = "Flu / Viral Fever"
            action = "- Keep baby hydrated.\n- Use saline drops for blocked nose."
        elif (has_cough == 1 or has_runny_nose == 1) and temp <= 37.5:
            severity = "🟢 MILD COLD"
            doctor = "Home Care / Monitor"
            condition = "Common Cold"
            action = "- Use humidifier.\n- Saline nasal drops.\n- Keep head elevated."
        elif has_rash == 1:
            severity = "🟡 SKIN ISSUE"
            doctor = "DERMATOLOGIST"
            condition = "Eczema / Heat Rash / Allergy"
            action = "- Keep area dry and clean.\n- Avoid new lotions/soaps."
        elif temp > 37.5:
            severity = "🟡 MILD FEVER"
            doctor = "GENERAL PEDIATRICIAN"
            condition = "Low-grade Pyrexia"
            action = "- Monitor temp every 4 hours.\n- Light clothing."
        result_text = (
            f"👶 Profile: {age} Months | {weight} Kg\n"
            f"----------------------------------------\n"
            f"Status: {severity}\n"
            f"🔍 PREDICTED ISSUE: {condition}\n"
            f"👨‍⚕️ CONSULT: {doctor}\n\n"
            f"📝 Action Plan:\n{action}"
        )
        if "🔴" in severity:
            messagebox.showwarning("URGENT", result_text)
        elif "🟠" in severity:
            messagebox.showinfo("Attention Needed", result_text)
        else:
            messagebox.showinfo("Result", result_text)
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers for Age, Weight, and Temperature.")
root = tk.Tk()
root.title("Advanced Baby Health Diagnostics")
root.geometry("500x750")
root.configure(bg="#f0f3f5")
label_font = ("Arial", 10, "bold")
bg_color = "#f0f3f5"
tk.Label(root, text="🏥 AI Baby Symptom Checker", font=("Arial", 16, "bold"), bg=bg_color, fg="#2c3e50").pack(pady=15)
main_frame = tk.Frame(root, bg=bg_color)
main_frame.pack(pady=5)
tk.Label(main_frame, text="--- Baby Profile ---", bg=bg_color, fg="gray").grid(row=0, column=0, columnspan=2, pady=5)
tk.Label(main_frame, text="Age (Months):", font=label_font, bg=bg_color).grid(row=1, column=0, sticky="e", padx=5)
age_entry = tk.Entry(main_frame, width=10)
age_entry.grid(row=1, column=1, sticky="w", padx=5)
tk.Label(main_frame, text="Weight (Kg):", font=label_font, bg=bg_color).grid(row=2, column=0, sticky="e", padx=5)
weight_entry = tk.Entry(main_frame, width=10)
weight_entry.grid(row=2, column=1, sticky="w", padx=5)
tk.Label(main_frame, text="--- Vitals ---", bg=bg_color, fg="gray").grid(row=3, column=0, columnspan=2, pady=5)
tk.Label(main_frame, text="Temperature (°C):", font=label_font, bg=bg_color).grid(row=4, column=0, sticky="e", padx=5)
temp_entry = tk.Entry(main_frame, width=10)
temp_entry.grid(row=4, column=1, sticky="w", padx=5)
tk.Label(main_frame, text="--- Observations ---", bg=bg_color, fg="gray").grid(row=5, column=0, columnspan=2, pady=5)
tk.Label(main_frame, text="Breathing Pattern:", font=label_font, bg=bg_color).grid(row=6, column=0, sticky="e", padx=5)
breathing_var = tk.StringVar(value="Normal")
breathing_menu = ttk.Combobox(main_frame, textvariable=breathing_var, values=["Normal", "Fast / Grunting"], state="readonly", width=17)
breathing_menu.grid(row=6, column=1, sticky="w", padx=5, pady=2)
tk.Label(main_frame, text="Appetite / Feeding:", font=label_font, bg=bg_color).grid(row=7, column=0, sticky="e", padx=5)
feeding_var = tk.StringVar(value="Normal")
feeding_menu = ttk.Combobox(main_frame, textvariable=feeding_var, values=["Normal", "Less than normal", "Refusing Feed"], state="readonly", width=17)
feeding_menu.grid(row=7, column=1, sticky="w", padx=5, pady=2)
tk.Label(main_frame, text="Poop / Stool:", font=label_font, bg=bg_color).grid(row=8, column=0, sticky="e", padx=5)
poop_var = tk.StringVar(value="Normal")
poop_menu = ttk.Combobox(main_frame, textvariable=poop_var, values=["Normal", "Watery (Diarrhea)", "Hard (Constipation)"], state="readonly", width=17)
poop_menu.grid(row=8, column=1, sticky="w", padx=5, pady=2)
tk.Label(main_frame, text="--- Symptoms (Check all that apply) ---", bg=bg_color, fg="gray").grid(row=9, column=0, columnspan=2, pady=10)
check_frame = tk.Frame(root, bg=bg_color)
check_frame.pack()
cough_var = tk.IntVar()
tk.Checkbutton(check_frame, text="Coughing", variable=cough_var, bg=bg_color, font=("Arial", 9)).grid(row=0, column=0, sticky="w", padx=10)
runny_nose_var = tk.IntVar()
tk.Checkbutton(check_frame, text="Runny Nose", variable=runny_nose_var, bg=bg_color, font=("Arial", 9)).grid(row=0, column=1, sticky="w", padx=10)
vomit_var = tk.IntVar()
tk.Checkbutton(check_frame, text="Vomiting", variable=vomit_var, bg=bg_color, font=("Arial", 9)).grid(row=1, column=0, sticky="w", padx=10)
gas_var = tk.IntVar()
tk.Checkbutton(check_frame, text="Gas / Bloating", variable=gas_var, bg=bg_color, font=("Arial", 9)).grid(row=1, column=1, sticky="w", padx=10)
ear_var = tk.IntVar()
tk.Checkbutton(check_frame, text="Pulling Ears", variable=ear_var, bg=bg_color, font=("Arial", 9)).grid(row=2, column=0, sticky="w", padx=10)
rash_var = tk.IntVar()
tk.Checkbutton(check_frame, text="Skin Rash", variable=rash_var, bg=bg_color, font=("Arial", 9)).grid(row=2, column=1, sticky="w", padx=10)
tk.Button(root, text="Diagnose Condition", command=check_health, bg="#27ae60", fg="white", font=("Arial", 11, "bold"), height=2, width=30).pack(pady=20)
tk.Label(root, text="⚠️ DISCLAIMER: This is an algorithmic prediction, NOT a medical diagnosis.\nAlways consult a certified pediatrician.", 
         font=("Arial", 8), fg="red", bg=bg_color, justify="center").pack(side="bottom", pady=10)
root.mainloop()