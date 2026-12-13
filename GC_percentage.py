samples = [(1000, 450), (800, 320), (1500, 900)]

def GC_percentage(total_nucleotides, GC):
    amount = (GC / total_nucleotides)*100
    return amount

number =1

for sample in samples:
    total_nucleotides = sample[0]
    GC = sample[1]

    results = GC_percentage(total_nucleotides, GC)
    print(f"Sample {number} GC content: {results}%")

    number = number +1
    

        
