proteins = [(500, 400), (0, 0), (200, 250), (500, -20), (-100, 50), (500, 0), (500, 500)]

def calculate_percentage(total, observed):
    
    if total <= 0 or observed < 0 or observed > total:
        return "Invalid input"
        
    return (observed / total) * 100


assert calculate_percentage(500, 400)== 80.0
assert calculate_percentage(0, 0)== "Invalid input"
assert calculate_percentage(200, 250)== "Invalid input"
assert calculate_percentage(500, -20)== "Invalid input"
assert calculate_percentage(-100, 50)== "Invalid input"
assert calculate_percentage(500, 0)== 0.0
assert calculate_percentage(500, 500)== 100.0

print("All tests passed")
