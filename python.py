import random

# --- Datu daļa ---
vingrinajumi = {
"krūtis": ["Bench press", "Push-ups", "Dumbbell fly", "Incline bench"],
"mugura": ["Pull-ups", "Lat pulldown", "Barbell row", "Deadlift"],
"bicepss": ["Barbell curl", "Hammer curl", "Concentration curl"],
"tricepss": ["Triceps dips", "Cable pushdown", "Close-grip bench press"],
"pleci": ["Shoulder press", "Lateral raise", "Front raise"],
"kājas": ["Squats", "Lunges", "Leg press", "Calf raises"],
"abs": ["Plank", "Crunches", "Leg raises", "Bicycle crunch"]
}

# --- Ievade no lietotāja ---
print("Laiks izveidot tavu treniņu plānu!")
merkis = input("Kāds ir tavs mērķis? (muskuļu masa / notievēšana / izturība): ").lower()
dienas = int(input("Cik dienas nedēļā tu vēlies trenēties? (1-6): "))

# --- Parametri atkarībā no mērķa ---
parametri = {
"muskuļu masa": {"piegajieni": 4, "atk": "8–12", "atputa": "60–90s", "kardio": "10–15 min viegls kardio"},
"notievēšana": {"piegajieni": 3, "atk": "15–20", "atputa": "30–45s", "kardio": "25–40 min intensīvs kardio"},
"izturība": {"piegajieni": 5, "atk": "12–15", "atputa": "30–60s", "kardio": "20–30 min mēreni"},
}

# Ja ievadītais mērķis nav sarakstā — izmanto noklusējuma
if merkis not in parametri:
    merkis = "muskuļu masa"

p = parametri[merkis]

# --- Treniņu sadalījums ---
sadalijums = [
["krūtis", "tricepss"],
["mugura", "bicepss"],
["kājas", "pleci"],
["abs", "kardio"],
]

# --- Plāna ģenerēšana ---
print(f"\n Tavs {merkis.upper()} treniņu plāns ({dienas} dienas nedēļā):")
print("===========================================================")

for i in range(dienas):
     grupa = sadalijums[i % len(sadalijums)]
print(f"\n Diena {i+1}: {', '.join(grupa).capitalize()}")

for muskuļu_grupa in grupa:
    if muskuļu_grupa in vingrinajumi:
       izveleti = random.sample(vingrinajumi[muskuļu_grupa], 2)
for v in izveleti:
      print(f" - {v}: {p['piegajieni']}x{p['atk']} atk. (Atpūta {p['atputa']})")
else:
      print(f" - {p['kardio']}")

      print("\n Veiksmi treniņos! Atceries — disciplīna ir galvenais panākumu atslēgs!")