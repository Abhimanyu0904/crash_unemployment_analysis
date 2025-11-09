import pandas as pd
import os

ACCIDENT_USECOLS = [
    "STATE", "STATENAME", "ST_CASE", "MONTH", "MONTHNAME", "DAY_WEEKNAME", "HOURNAME",
    "WEATHERNAME", "LGT_CONDNAME", "MAN_COLLNAME", "HARM_EVNAME",
    "FUNC_SYSNAME", "REL_ROADNAME", "WRK_ZONENAME", "SCH_BUSNAME", "FATALS"
]

PERSON_USECOLS = [
    "STATE", "STATENAME", "ST_CASE", "VEH_NO", "PER_NO", "PER_TYPNAME", "AGE",
    "SEXNAME", "INJ_SEVNAME", "REST_USENAME", "HELM_USENAME",
    "DRINKINGNAME", "ALC_STATUSNAME", "DRUGSNAME", "DSTATUSNAME",
    "WORK_INJNAME", "HISPANICNAME"
]

RACE_USECOLS = [
    "STATE", "STATENAME", "ST_CASE", "VEH_NO", "PER_NO",
    "RACE", "RACENAME", "ORDER", "ORDERNAME", "MULTRACE", "MULTRACENAME"
]

def load_fars_data(data_dir, years):
    all_accidents, all_persons, all_race = [], [], []
    for year in years:
        year_folder = os.path.join(data_dir, f"FARS{year}NationalCSV")

        # Accident
        acc_path = os.path.join(year_folder, "ACCIDENT.csv")
        if os.path.exists(acc_path):
            df = pd.read_csv(acc_path, usecols=ACCIDENT_USECOLS, low_memory=False)
            df["YEAR"] = year
            df["CASE_ID"] = df["ST_CASE"].astype(str) + "_" + df["YEAR"].astype(str)
            all_accidents.append(df)

        # Person
        per_path = os.path.join(year_folder, "PERSON.csv")
        if os.path.exists(per_path):
            df = pd.read_csv(per_path, usecols=PERSON_USECOLS, low_memory=False)
            df["YEAR"] = year
            df["CASE_ID"] = df["ST_CASE"].astype(str) + "_" + df["YEAR"].astype(str)
            all_persons.append(df)

        # Race
        race_path = os.path.join(year_folder, "race.csv")
        if os.path.exists(race_path):
            df = pd.read_csv(race_path, usecols=RACE_USECOLS, low_memory=False)
            df["YEAR"] = year
            df["CASE_ID"] = df["ST_CASE"].astype(str) + "_" + df["YEAR"].astype(str)
            all_race.append(df)

    return (
        pd.concat(all_accidents, ignore_index=True),
        pd.concat(all_persons, ignore_index=True),
        pd.concat(all_race, ignore_index=True) if all_race else pd.DataFrame()
    )

data_dir = "data"
years_to_load = [2021, 2022, 2023]
accident_combined, person_combined, race_combined = load_fars_data(data_dir, years_to_load)

accident_combined.to_csv(os.path.join(data_dir, "accident_combined.csv"), index=False)
person_combined.to_csv(os.path.join(data_dir, "person_combined.csv"), index=False)
if not race_combined.empty:
    race_combined.to_csv(os.path.join(data_dir, "race_combined.csv"), index=False)