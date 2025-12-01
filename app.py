from flask import Flask
import random

app = Flask(__name__)

# ===============================
# D A T I  (vingrinājumi)
# ===============================

vingrinajumi = {
    "krūtis": [
        ("Bench press", "https://www.youtube.com/watch?v=gRVjAtPip0Y"),
        ("Push-ups", "https://www.youtube.com/watch?v=_l3ySVKYVJ8"),
        ("Dumbbell fly", "https://www.youtube.com/watch?v=eozdVDA78K0"),
        ("Incline bench", "https://www.youtube.com/watch?v=SrqOu55lrYU")
    ],
    "mugura": [
        ("Pull-ups", "https://www.youtube.com/watch?v=eGo4IYlbE5g"),
        ("Lat pulldown", "https://www.youtube.com/watch?v=CAwf7n6Luuc"),
        ("Barbell row", "https://www.youtube.com/watch?v=vT2GjY_Umpw"),
        ("Deadlift", "https://www.youtube.com/watch?v=1ZXobu7JvvE")
    ],
    "bicepss": [
        ("Barbell curl", "https://www.youtube.com/watch?v=kwG2ipFRgfo"),
        ("Hammer curl", "https://www.youtube.com/watch?v=zC3nLlEvin4"),
        ("Concentration curl", "https://www.youtube.com/watch?v=ulS9aGgmOx8")
    ],
    "tricepss": [
        ("Triceps dips", "https://www.youtube.com/watch?v=0326dy_-CzM"),
        ("Cable pushdown", "https://www.youtube.com/watch?v=2-LAMcpzODU"),
        ("Close-grip bench press", "https://www.youtube.com/watch?v=EOw_tRKS7r0")
    ],
    "pleci": [
        ("Shoulder press", "https://www.youtube.com/watch?v=qEwKCR5JCog"),
        ("Lateral raise", "https://www.youtube.com/watch?v=3VcKaXpzqRo"),
        ("Front raise", "https://www.youtube.com/watch?v=-t7fuZ0KhDA")
    ],
    "kājas": [
        ("Squats", "https://www.youtube.com/watch?v=aclHkVaku9U"),
        ("Lunges", "https://www.youtube.com/watch?v=QOVaaI30jYg"),
        ("Leg press", "https://www.youtube.com/watch?v=IZxyjW7MPJQ"),
        ("Calf raises", "https://www.youtube.com/watch?v=YMmgqO8Jo-k")
    ],
    "abs": [
        ("Plank", "https://www.youtube.com/watch?v=pSHjTRCQxIw"),
        ("Crunches", "https://www.youtube.com/watch?v=Xyd_fa5zoEU"),
        ("Leg raises", "https://www.youtube.com/watch?v=JB2oyawG9KI"),
        ("Bicycle crunch", "https://www.youtube.com/watch?v=9FGilxCbdz8")
    ]
}

# Treniņu dienu sadalījums
sadalijums = [
    ["krūtis", "tricepss"],
    ["mugura", "bicepss"],
    ["kājas", "pleci"]
]

# Atkārtojumi
atk = "10–12 atkārtojumi"

# ===============================
# GALVENĀ LAPA (HTML + Python)
# ===============================

@app.route("/")
def index():

    dienu_html = ""

    # 3 dienas
    for diena in range(3):
        grupas = sadalijums[diena]
        dienas_vingr = []
        dienas_atk = []
        dienas_video = []

        for grupa in grupas:
            nosaukums, video = random.choice(vingrinajumi[grupa])
            dienas_vingr.append(nosaukums)
            dienas_atk.append(atk)
            dienas_video.append(f"<a href='{video}' target='_blank' style='color:blue;'>Skatīt video</a>")

        dienu_html += f"""
            <div>{'<br>'.join(dienas_vingr)}</div>
            <div>{'<br>'.join(dienas_atk)}</div>
            <div>{'<br>'.join(dienas_video)}</div>
        """

    # Atgriež HTML (tavs dizains + dinamisks saturs)
    return f"""
<!DOCTYPE html>
<html lang="lv">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Treniņu plāns</title>

<style>
  body {{
    margin: 0;
    font-family: Arial, sans-serif;
    background: #000;
    color: #000;
  }}
  .header {{
    padding: 40px 50px;
    background: #000;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}
  .title-box {{
    display: flex;
    align-items: center;
    gap: 10px;
    font-size: 40px;
    font-weight: bold;
  }}
  .title-box span:first-child {{ color: #ff8c00; }}
  .title-highlight {{
    background: #fff;
    padding: 10px 20px;
    border-radius: 10px;
    color: #000;
  }}
  .container {{
    background: #fff;
    margin: 30px auto;
    border-radius: 10px;
    overflow: hidden;
    width: 90vw;
    max-width: 1400px;
  }}
  .days-header {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    background: #f58d00;
    padding: 20px 0;
    font-weight: bold;
    font-size: 28px;
    color: black;
    text-align: center;
  }}
  .grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    background: #f58d00;
    color: black;
    font-weight: bold;
    font-size: 24px;
    text-align: center;
  }}
  .grid div {{
    border: 1px solid #fff;
    padding: 40px 10px;
  }}
</style>

</head>

<body>

  <div class="header">
    <div class="title-box">
      <span>GYM</span>
      <span class="title-highlight">Planotājs</span>
    </div>
  </div>

  <div class="container">
    <div class="days-header">
      <div>1. Diena</div>
      <div>2. Diena</div>
      <div>3. Diena</div>
    </div>

    <div class="grid">
      {dienu_html}
    </div>
  </div>

  <img style="display:block;margin:40px auto;" 
       src="https://i.pinimg.com/originals/bb/e2/af/bbe2afb9f179c5884cf4df5337561a21.jpg" 
       height="400px" />

</body>
</html>
"""


# ===============================
# STARTĒ SERVERI
# ===============================
if __name__ == "__main__":
    app.run(debug=True)
