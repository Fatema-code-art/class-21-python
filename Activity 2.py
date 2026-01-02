text_dict={'codingal':2, 'is': 2, 'best' :2, 'for': 2, 'coding': 1}
print("the original dictionary:"+ str(text_dict))

K=2
res=0

for key in text_dict:
    if text_dict[key]==K:
        res= res+1

print("frequencyof of K is:"+ str(res))