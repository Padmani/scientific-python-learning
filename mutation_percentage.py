proteins = [(300, 45), (250, 25), (400, 80)]

def mutation_percentage(total_aa, mutated):
    percentage = (mutated / total_aa)*100
    return percentage

number =1

for protein in proteins:
    total_aa = protein[0]
    mutated = protein[1]

    
    results = mutation_percentage(total_aa, mutated)
    print(f"Protein {number} mutation percentage: {results}")

    number = number+1








