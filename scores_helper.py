scores=[]
for i in range(3):
    score=int(input(f"Enter score{i+1}:"))
    scores.append(score)
print(scores)
print(f"Average:{sum(scores)/len(scores):.2f}")
def is_pass(score):
    return score >=60


print(is_pass(80))
print(is_pass(50))
print(is_pass(60))
scores=[80,70,90]
for score in scores:
    print(score)
Total=sum(scores)    
Average=sum(scores)/len(scores)
print(f"Total:{Total:.2f}")
print(f"Average:{Average:.2f}")
