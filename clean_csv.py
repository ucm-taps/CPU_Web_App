import csv
import json
from datetime import datetime

INPUT_FILE = "data/cpu_agenda.csv"
OUTPUT_FILE = "index.html"



def normalize_time(value):
    if not value:
        return ""
    try:
        return datetime.strptime(value.strip(), "%I:%M %p").strftime("%H:%M")
    except ValueError:
        return value.strip()

rows = []
current_day = None

with open(INPUT_FILE, newline="", encoding="utf-8") as f:
    reader = csv.reader(f)

    for row in reader:
        row = [cell.strip() for cell in row]

        if not any(row):
            continue

        if "Status" in row and "Participant" in row:
            for cell in row:
                if cell and cell not in (
                    "Status", "Participant", "TAPS Ambassador",
                    "Pickup", "Dropoff", "Comments"
                ):
                    current_day = cell
                    break
            continue

        data = row[0:9]
        #if len(data) < 7 or 
        if not current_day:
            continue

        rows.append({
            "day": current_day,
            "status": data[0],
            "participant": data[2],
            "time": normalize_time(data[3]),
            "ambassador": data[4],
            "pickup": data[5],
            "dropoff": data[6],
            "comments": data[7]
        })

json_string = json.dumps(rows, indent=2)
base_html = """

<style type="text/css">/* Reset */
  * {
      box-sizing: border-box;
      font-family: "Segoe UI", sans-serif;
  }

  @keyframes gradientShift {
      0% { background-position: 0% 50%; }
      50% { background-position: 100% 50%; }
      100% { background-position: 0% 50%; }
  }

  .card {
      background: rgba(0, 40, 86, 1);
      backdrop-filter: blur(12px);
      padding: 40px;
      border-radius: 20px;
      width: 350px;
      box-shadow: 0 20px 40px rgba(0,0,0,0.2);
      animation: floatIn 1s ease forwards;
  }

  @keyframes floatIn {
      from {
          opacity: 0;
          transform: translateY(40px) scale(0.95);
      }
      to {
          opacity: 1;
          transform: translateY(0) scale(1);
      }
  }

  h1 {
      color: #fff;
      text-align: center;
      margin-bottom: 30px;
      letter-spacing: 1px;
  }

  .field {
      display: flex;
      justify-content: center;
      position: relative;
      margin-bottom: 30px;
      width: 100%;
  }

  input {
      width: 100%;
      padding: 14px 12px;
      border-radius: 10px;
      border: none;
      outline: none;
      font-size: 16px;
      background: rgba(255,255,255,0.85);
  }

  label {
      position: absolute;
      left: 12px;
      top: 50%;
      transform: translateY(-50%);
      color: #666;
      pointer-events: none;
      transition: 0.3s ease;
      background: transparent;
  }

  input:focus + label,
  input:not(:placeholder-shown) + label {
      top: -8px;
      font-size: 12px;
      color: #fff;
  }

  .special-button {
      width: 100%;
      padding: 14px;
      border-radius: 30px;
      border: none;
      font-size: 16px;
      font-weight: bold;
      cursor: pointer;
      color: #000000;
      background: linear-gradient(135deg, #ffbf3c, #be882c);
      box-shadow: 0 10px 25px rgba(0,0,0,0.3);
      transition: transform 0.2s ease, box-shadow 0.2s ease;
      position: relative;
      overflow: hidden;
  }

  .special-button:hover {
      transform: translateY(-2px);
      box-shadow: 0 15px 35px rgba(0,0,0,0.4);
  }

  .special-button:active {
      transform: scale(0.98);
  }

  /* Ripple effect */
  .special-button::after {
      content: "";
      position: absolute;
      inset: 0;
      background: rgba(255,255,255,0.3);
      opacity: 0;
      transition: opacity 0.4s;
  }

  .special-button:active::after {
      opacity: 1;
      transition: 0s;
  }

  .hint {
      margin-top: 15px;
      text-align: center;
      font-size: 13px;
      color: rgba(255,255,255,0.8);
      animation: fadePulse 3s infinite;
  }

  @keyframes fadePulse {
      0%, 100% { opacity: 0.6; }
      50% { opacity: 1; }
  }
  select {
      margin: 10px auto;
      width: 40%;
      padding: 7px 6px;
      border-radius: 5px;
      border: none;
      outline: none;
      font-size: 16px;
      background: rgba(255,255,255,0.85);
      appearance: none;
      cursor: pointer;
  }

  /* Floating label effect */
  select:focus + label,
  select:not([value=""]) + label {
      top: -8px;
      font-size: 12px;
      color: #fff;
  }

  /* Custom arrow */
  .custom-arrow {
    position: absolute;
    right: 80px;
    top: 50%;
    transform: translateY(-50%);
    pointer-events: none; /* important */
    font-size: 16px;
    color: #666;
}

  /* Hover + focus glow */
  select:hover {
      box-shadow: 0 0 0 3px rgba(255,255,255,0.25);
  }

  select:focus {
      box-shadow: 0 0 0 3px rgba(255,255,255,0.4);
  }

  /* Results CSS */

  #results {
    margin: 20px;
    opacity: 1;
    transform: translateY(30px);
    transition: opacity 0.5s ease, transform 0.5s ease;
  }



  .entry {
      background: rgba(0, 40, 86, 1);
      backdrop-filter: blur(10px);
      border-radius: 16px;
      padding: 20px 24px;
      margin-bottom: 20px;
      box-shadow: 0 15px 35px rgba(0,0,0,0.3);
      animation: slideUp 0.6s ease forwards;
  }

  @keyframes slideUp {
      from {
          opacity: 0;
          transform: translateY(30px);
      }
      to {
          opacity: 1;
          transform: translateY(0);
      }
  }

  .meta {
      font-size: 1.1rem;
      font-weight: 600;
      color: #ffffff;
      margin-bottom: 6px;
  }

  .time {
    font-weight: 400;
    opacity: 0.85;
  }

  .route {
    font-size: 1rem;
    font-weight: 500;
    margin: 4px 0;
  }

  .arrow {
    color: #DAA900;
    margin: 0 6px;
    font-weight: 700;
  }

  .status {
    margin-top: 6px;
    font-size: 0.85rem;
    font-weight: 700;
    color: #DAA900;
    letter-spacing: 0.5px;
  }

  .comments {
    margin-top: 4px;
    font-size: 0.9rem;
    font-style: italic;
    opacity: 0.8;
  }

  .arrow {
      display: inline-block;
      animation: pulseArrow 1.5s infinite;
  }

  @keyframes pulseArrow {
      0%,100% { transform: translateX(-2px); opacity: 0.6; }
      50% { transform: translateX(4px); opacity: 1; }
  }

  .back-btn {
      margin-top: 500px;
      position: fixed;
      bottom: 20px;
      left: 20px;
      width: 12.5%;
      padding: 12px;
      border-radius: 30px;
      border: none;
      font-size: 15px;
      cursor: pointer;
      color: #fff;
      background: linear-gradient(135deg, #36d1dc, #5b86e5);
      box-shadow: 0 8px 20px rgba(0,0,0,0.25);
      transition: transform 0.2s ease, box-shadow 0.2s ease;
  }

  .back-btn:hover {
      transform: translateY(-2px);
      box-shadow: 0 12px 30px rgba(0,0,0,0.35);
  }

  .back-btn:active {
      transform: scale(0.97);
  }

  .day-nav {
      position: fixed;
      top: 20px;
      left: 50%;
      transform: translateX(-50%);
      display: flex;
      align-items: center;
      gap: 20px;
      padding: 12px 24px;
      border-radius: 40px;
      background: rgba(255,255,255,0.15);
      backdrop-filter: blur(10px);
      box-shadow: 0 10px 30px rgba(0,0,0,0.3);
      z-index: 1000;
  }

  .day-nav span {
      font-size: 1.3rem;
      font-weight: 600;
      letter-spacing: 1px;
  }

  .day-nav button {
      background: none;
      border: none;
      color: white;
      font-size: 1.6rem;
      cursor: pointer;
      transition: transform 0.2s ease, opacity 0.2s ease;
  }

  .day-nav button:hover {
      transform: scale(1.2);
      opacity: 0.9;
  }
</style>
<div style="display: flex; justify-content: center;">
	<div class="card" id="card">
		<h1>CPU Scheduler</h1>

		<form id="schedulerForm">
			<div class="field"><input id="name" name="name" placeholder=" " required="" autocomplete="off" style="min-height: 40px" type="text" /> <label for="name">Your Name</label></div>

			<div class="field"><select id="day" name="day" required="" style="min-height: 50px"><option value="">Select a day</option><option value="Monday">Monday</option><option value="Tuesday">Tuesday</option><option value="Wednesday">Wednesday</option><option value="Thursday">Thursday</option><option value="Friday">Friday</option> </select><span class="custom-arrow">▾</span></div>
			<button class="special-button" type="submit">Send</button></form>
		<!--<div class="hint">Go ahead &mdash; it&rsquo;s fun</div>--></div>
</div>

<div class="results" id="results"><!--<button type="button" class="back-btn" onclick="history.back()">⬅ Back</button>--></div>
<script>
    const schedule_json = """ + json_string + """;

    document.addEventListener("DOMContentLoaded", () => {
      const form = document.getElementById("schedulerForm");
      const results = document.getElementById("results");

      form.addEventListener("submit", handleSubmit);

      function handleSubmit(e) {
          e.preventDefault();

          const name = document.getElementById("name").value.trim();
          const day = document.getElementById("day").value;

          const card = document.getElementById("card")
          //card.classList.add("hide");

          setTimeout(() => {
              //results.classList.add("show");
          }, 300); // slight delay for smoother transition

          processSchedule(name, day);
      }
    });

      function processSchedule(name, day) {
        let old_time = "";
//        results.innerHTML = '<button type="button" class="back-btn" onclick="history.back()">⬅ Back</button>';
          results.innerHTML = '';
          schedule_json.forEach(element => {
//            if(element.day.toLowerCase().strip() === day.toLowerCase().strip() && element.name.toLowerCase().strip() === name.toLowerCase().strip()){
//console.log(element)
            //console.log(`${element.name} is the same as ${name}`);
            if(element.day === day && element.ambassador === name){
            time = element.time.replace(":", "");

            // Extract hours and minutes
            let hours = parseInt(time.substring(0, 2), 10);
            let minutes = time.substring(2, 4);

            let period = hours >= 12 ? "PM" : "AM";

            // Convert hour from 24-hour to 12-hour format
            hours = hours % 12;
            hours = hours === 0 ? 12 : hours; // Handle midnight and noon

            new_time = `${hours}:${minutes} ${period}`;
              results.innerHTML +=
                `<div style="color: #ffffff; text-align: center;" class="entry">
                      <div class="meta">
                        ${element.participant}, <span class="time">${new_time}</span>
                      </div>
                      <div class="route">
                          ${element.pickup}
                          &#10230;
                          ${element.dropoff}
                        </div>
                        <div style="margin-top: 6px; font-size: 0.85rem; font-style: normal; font-weight: 700; color: #DAA900; letter-spacing: 0.5px; opacity: 1">
                            ${element.status}
                        </div>
                          <div style="margin-top: 4px; font-size: 0.9rem; font-style: italic; color: #ffffff; opacity: 0.8;">
                            ${element.comments}
                          </div>
                </div>`
                }
          });
      }
const input = document.getElementById("name");
      window.onload = () => {
          input.addEventListener("focus", function () {
		    this.select();
          });
      };

</script>
"""

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    #f.write("const SCHEDULE_DATA = `\n")
    #f.write(json_string)
    #f.write("\n`;\n")
    f.write(base_html)

print(f"Embedded JS data written to {OUTPUT_FILE}")
