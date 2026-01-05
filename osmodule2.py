#using os module i can rename this all files at a time
import os
for i in range (0,100):
    os.rename(f"data/day{i+1}",f"data/tutorial{i+1}")