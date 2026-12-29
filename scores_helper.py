scores=[]
for i in range(3):
    score=int(input(f"Enter score{i+1}:"))
    scores.append(score)
print(scores)
print(f"Average:{sum(scores)/len(scores):.2f}")

