# 15. Read two list, print out all colors from colorlist1 not contained in colorlist2
colors1_input = input("Enter colors for list 1 (comma separated): ")
colors2_input = input("Enter colors for list 2 (comma separated): ")

colors1 = [color.strip() for color in colors1_input.split(',')]
colors2 = [color.strip() for color in colors2_input.split(',')]

unique_colors = [color for color in colors1 if color not in colors2]
print(f"Colors in list 1 not in list 2: {unique_colors}")
