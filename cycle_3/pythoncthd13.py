d={'apple':40, 'mango':20, 'orange':60, 'grapes':10}
a=dict(sorted(d.items(), key=lambda x:x[1]))
d=dict(sorted(d.items(), key=lambda x:x[1], reverse=True))
print("Ascending order: ",a)
print("Descending order: ",d)
