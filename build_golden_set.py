import csv
from pathlib import Path

DOCUMENTS = [
    {"id": "DOC-01", "source": "icu_sop_manual.pdf", "page": 12, "text": "Philips IntelliVue MX450 patient monitor SpO2 alarm threshold must be set to 92 percent for adult ICU patients."},
    {"id": "DOC-02", "source": "icu_sop_manual.pdf", "page": 15, "text": "Philips IntelliVue MX450 invasive arterial blood pressure transducer must be leveled at the phlebostatic axis every 8 hours."},
    {"id": "DOC-03", "source": "radiology_troubleshooting.pdf", "page": 4, "text": "Siemens SOMATOM go.Now CT scanner error code E-714 indicates gantry cooling fluid pressure drop. Pause scans immediately and flush the coolant loop."},
    {"id": "DOC-04", "source": "radiology_troubleshooting.pdf", "page": 9, "text": "Siemens SOMATOM go.Now daily air calibration takes 6 minutes and must run with an empty gantry bore."},
    {"id": "DOC-05", "source": "emergency_protocols.pdf", "page": 19, "text": "Adult anaphylaxis emergency dosing: administer Epinephrine 0.3 mg intramuscular into the mid-outer thigh and repeat every 5 to 15 minutes if symptoms persist."},
    {"id": "DOC-06", "source": "emergency_protocols.pdf", "page": 22, "text": "Acute ischemic stroke triage protocol: complete non-contrast head CT within 20 minutes of arrival to evaluate tPA eligibility."},
    {"id": "DOC-07", "source": "pharmacy_cold_chain.pdf", "page": 7, "text": "Insulin glargine storage policy: keep unopened vials refrigerated at 2 to 8 degrees Celsius. Never freeze insulin."},
    {"id": "DOC-08", "source": "pharmacy_cold_chain.pdf", "page": 11, "text": "Amoxicillin-clavulanate pediatric suspension reconstitution: add purified water up to mark, shake well, and discard unused suspension after 7 days."},
    {"id": "DOC-09", "source": "biomed_maintenance.pdf", "page": 23, "text": "Nihon Kohden ECG-2350 thermal paper jam clearance: open the recorder cover, remove torn paper, clean the thermal head with alcohol swab, and reload Z-fold paper."},
    {"id": "DOC-10", "source": "biomed_maintenance.pdf", "page": 31, "text": "Mindray BeneHeart D3 defibrillator paddle gel check and 200J biphasic shock calibration protocol before every shift."},
    {"id": "DOC-11", "source": "nicu_guidelines.pdf", "page": 5, "text": "Drager Babylog VN500 neonatal ventilator humidification chamber temperature must stay between 36.5 and 37.0 degrees Celsius."},
    {"id": "DOC-12", "source": "nicu_guidelines.pdf", "page": 8, "text": "Neonatal phototherapy unit irradiance check must be measured using a radiometer at 45 cm distance from the infant mattress."},
    {"id": "DOC-13", "source": "lab_safety_sop.pdf", "page": 3, "text": "Centrifuge rotor imbalance error ERR-22: power off unit, verify tube weight symmetry across opposite buckets, and inspect rubber cushions."},
    {"id": "DOC-14", "source": "lab_safety_sop.pdf", "page": 14, "text": "Sysmex XN-550 hematology analyzer reagent lyse replacement requires priming the fluidic line twice before running daily QC blood samples."},
    {"id": "DOC-15", "source": "ward_nursing_sop.pdf", "page": 6, "text": "Oxygen cylinder manifold pressure check: switch to the reserve bank immediately when the primary header gauge drops below 500 PSI."},
]

GOLDEN_QA = [
    ("What SpO2 alarm threshold should be set on the Philips IntelliVue MX450 for adult ICU patients?", "The SpO2 alarm threshold on the Philips IntelliVue MX450 must be set to 92 percent for adult ICU patients.", "icu_sop_manual.pdf", 12),
    ("Which monitor requires a 92 percent low oxygen saturation alarm in adult ICU?", "The Philips IntelliVue MX450 patient monitor requires a 92 percent SpO2 alarm threshold in the adult ICU.", "icu_sop_manual.pdf", 12),
    ("Where and how often should the MX450 arterial blood pressure transducer be leveled?", "It must be leveled at the phlebostatic axis every 8 hours.", "icu_sop_manual.pdf", 15),
    ("How frequently do nurses level the Philips MX450 invasive blood pressure transducer?", "Every 8 hours at the phlebostatic axis.", "icu_sop_manual.pdf", 15),
    ("What does error code E-714 mean on the Siemens SOMATOM go.Now CT scanner?", "Error code E-714 indicates a gantry cooling fluid pressure drop; scans must be paused immediately and the coolant loop flushed.", "radiology_troubleshooting.pdf", 4),
    ("What action is required when Siemens CT scanner displays E-714?", "Pause scans immediately and flush the gantry coolant loop.", "radiology_troubleshooting.pdf", 4),
    ("How long does daily air calibration take on the Siemens SOMATOM go.Now?", "Daily air calibration takes 6 minutes and must be run with an empty gantry bore.", "radiology_troubleshooting.pdf", 9),
    ("Must a phantom be placed inside the gantry during Siemens SOMATOM go.Now daily air calibration?", "No, daily air calibration must run with an empty gantry bore for 6 minutes.", "radiology_troubleshooting.pdf", 9),
    ("What is the emergency adult Epinephrine dose and route for anaphylaxis?", "Administer Epinephrine 0.3 mg intramuscularly into the mid-outer thigh, repeating every 5 to 15 minutes if symptoms persist.", "emergency_protocols.pdf", 19),
    ("How often can intramuscular Epinephrine 0.3 mg be repeated during adult anaphylaxis?", "It can be repeated every 5 to 15 minutes if symptoms persist.", "emergency_protocols.pdf", 19),
    ("Within how many minutes of arrival must a non-contrast head CT be completed for suspected acute ischemic stroke?", "Within 20 minutes of arrival to evaluate tPA eligibility.", "emergency_protocols.pdf", 22),
    ("Why must a head CT be done within 20 minutes for stroke triage?", "To evaluate the patient's eligibility for tPA therapy.", "emergency_protocols.pdf", 22),
    ("At what temperature must unopened Insulin glargine vials be stored?", "Unopened Insulin glargine vials must be refrigerated at 2 to 8 degrees Celsius and never frozen.", "pharmacy_cold_chain.pdf", 7),
    ("Can unopened Insulin glargine vials be stored in a freezer?", "No, Insulin glargine must never be frozen and should stay between 2 and 8 degrees Celsius.", "pharmacy_cold_chain.pdf", 7),
    ("How many days after reconstitution must Amoxicillin-clavulanate pediatric suspension be discarded?", "Unused reconstituted Amoxicillin-clavulanate pediatric suspension must be discarded after 7 days.", "pharmacy_cold_chain.pdf", 11),
    ("What liquid is used to reconstitute Amoxicillin-clavulanate pediatric suspension?", "Purified water is added up to the mark and shaken well.", "pharmacy_cold_chain.pdf", 11),
    ("How do you clear a thermal paper jam on the Nihon Kohden ECG-2350?", "Open the recorder cover, remove torn paper, clean the thermal head with an alcohol swab, and reload Z-fold paper.", "biomed_maintenance.pdf", 23),
    ("What should be used to clean the Nihon Kohden ECG-2350 thermal head during a paper jam?", "Clean the thermal head with an alcohol swab before reloading Z-fold paper.", "biomed_maintenance.pdf", 23),
    ("What energy setting is used for the pre-shift shock calibration on the Mindray BeneHeart D3?", "A 200J biphasic shock calibration protocol along with a paddle gel check before every shift.", "biomed_maintenance.pdf", 31),
    ("When should the Mindray BeneHeart D3 paddle gel and 200J calibration check be performed?", "Before every shift.", "biomed_maintenance.pdf", 31),
    ("What is the required humidification chamber temperature range for the Drager Babylog VN500?", "Between 36.5 and 37.0 degrees Celsius.", "nicu_guidelines.pdf", 5),
    ("Which neonatal ventilator requires humidification temperatures between 36.5 and 37.0 degrees Celsius?", "The Drager Babylog VN500 neonatal ventilator.", "nicu_guidelines.pdf", 5),
    ("At what distance from the infant mattress should neonatal phototherapy irradiance be measured?", "At 45 cm distance from the infant mattress using a radiometer.", "nicu_guidelines.pdf", 8),
    ("What instrument measures neonatal phototherapy irradiance at 45 cm?", "A radiometer.", "nicu_guidelines.pdf", 8),
    ("What causes centrifuge error ERR-22 and how is it fixed?", "ERR-22 is caused by rotor imbalance; power off the unit, verify tube weight symmetry across opposite buckets, and inspect rubber cushions.", "lab_safety_sop.pdf", 3),
    ("What is the first step when a lab centrifuge displays ERR-22?", "Power off the unit before checking tube weight symmetry and rubber cushions.", "lab_safety_sop.pdf", 3),
    ("How many times must the Sysmex XN-550 fluidic line be primed after replacing reagent lyse?", "Prime the fluidic line twice before running daily QC blood samples.", "lab_safety_sop.pdf", 14),
    ("What must be run after priming the Sysmex XN-550 fluidic line twice?", "Daily QC blood samples.", "lab_safety_sop.pdf", 14),
    ("At what PSI reading on the primary oxygen manifold gauge must staff switch to the reserve bank?", "When the primary header gauge drops below 500 PSI.", "ward_nursing_sop.pdf", 6),
    ("What action is taken when the primary oxygen cylinder header gauge falls below 500 PSI?", "Switch to the reserve oxygen bank immediately.", "ward_nursing_sop.pdf", 6),
]


def main() -> None:
    out_path = Path("golden_set.csv")
    with out_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "question", "ground_truth", "source", "page"])
        for idx, (q, gt, src, page) in enumerate(GOLDEN_QA, start=1):
            writer.writerow([f"GS-{idx:02d}", q, gt, src, page])
    print(f"Wrote {len(GOLDEN_QA)} rows to {out_path}")


if __name__ == "__main__":
    main()