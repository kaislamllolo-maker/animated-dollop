weather=(1,0,0,0,1,1,0)
sunny = 0
rainy = 0
for i in range(0,7):
    rainy+=1
if (sunny>rainy):
    print("NICE WEATHER. NOICE")
else:
    print("Bad WEATHER. No dolo dolo tip for you.")