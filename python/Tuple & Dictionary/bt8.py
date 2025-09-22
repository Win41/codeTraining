#Sắp xếp dictionary theo điểm giảm dần.
d ={
    "A": 1,
    "B": 2,
    "C": 3
}

sorted_d = sorted(d.items(), key=lambda x: x[1], reverse=True)
print(sorted_d)