import csv
import random
from datetime import datetime, timedelta

OUTPUT = "data/simulated_maintenance.csv"

weapon_types = ["Rifle", "Pistol", "MachineGun", "Launcher"]
maintenance_types = ["Inspection", "Repair", "ReplacePart", "Cleaning", "Calibration"]
fault_codes = ["F101","F102","F103","F104","F105","F106","F110","F111","F120","F130"]
technicians = ["T01","T02","T03","T04","T05"]

def random_date(start, end):
    delta = end - start
    return start + timedelta(days=random.randint(0, delta.days))

def generate_rows(num_weapons=200, records_per_weapon_range=(1,8)):
    rows = []
    base_date = datetime(2023,1,1)
    end_date = datetime(2025,9,30)
    for w in range(1, num_weapons+1):
        weapon_id = f"W{w:04d}"
        nrec = random.randint(*records_per_weapon_range)
        for _ in range(nrec):
            date = random_date(base_date, end_date).strftime("%Y-%m-%d")
            mtype = random.choice(maintenance_types)
            # faults: for inspection sometimes none; for repair/replace 1-3 faults
            if mtype == "Inspection" and random.random() < 0.4:
                faults = ""
            else:
                faults_count = random.choices([1,2,3], weights=[0.6,0.3,0.1])[0]
                faults = ";".join(random.sample(fault_codes, faults_count))
            tech = random.choice(technicians)
            status = random.choice(["Completed","Pending"])
            rows.append([weapon_id, random.choice(weapon_types), date, mtype, faults, tech, status])
    return rows

def write_csv(rows):
    with open(OUTPUT, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Weapon_ID","Weapon_Type","Date","Maintenance_Type","Fault_Codes","Technician","Status"])
        w.writerows(rows)
    print("Wrote:", OUTPUT)

if __name__ == "__main__":
    rows = generate_rows(num_weapons=300, records_per_weapon_range=(1,8))
    write_csv(rows)
