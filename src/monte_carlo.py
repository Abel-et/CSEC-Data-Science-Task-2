import random 

def simulate_crashes(days):
    crashes = 0
    theoretical_prob = 0.045
    
    for _ in range(days):
        
        # random returns a float between 0.0 and 1.0
        if random.random() < theoretical_prob:
            crashes +=1
            
    return crashes / days

# Running the simulation for requested time frame
days_to_test = [10,100,1000]
results = {days: simulate_crashes(days) for days in days_to_test}

for days, prob in results.items():
    print(f'Days: {days:<8} | Simulated Probability: {prob:3f}')