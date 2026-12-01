schedule = {
    "Monday": ["Algorithms", "Calculus"],
    "Tuesday": ["English"],
    "Wednesday": ["Algorithms", "Physics", "Discrete Math"],
    "Thursday": ["Physics", "Calculus"],
    "Friday": ["Discrete Math"],
}

# Soal 6a
hari_terbanyak = ""
jumlah_terbanyak = 0

for hari in schedule:
    jumlah = len(schedule[hari])
    if jumlah > jumlah_terbanyak:
        jumlah_terbanyak = jumlah
        hari_terbanyak = hari

print(f"Busiest day: {hari_terbanyak} ({jumlah_terbanyak} courses)")

# Soal 6b
matkul = input()
jumlah_hari = 0

for hari in schedule:
    if matkul in schedule[hari]:
        jumlah_hari += 1

print(f"{matkul}: {jumlah_hari} days")