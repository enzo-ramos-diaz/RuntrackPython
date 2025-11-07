mins = int(input("minutes a convertir: "))

def time_to_text():
    heures = mins // 60
    minutes = mins - ( heures * 60)
    return (f'{heures} heures et {minutes} minutes')
total = time_to_text()
print(total)