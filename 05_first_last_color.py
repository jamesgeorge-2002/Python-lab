# 5. From List of colors from comma separated, display first and last color
colors_input = input("Enter colors separated by comma: ")
colors = [color.strip() for color in colors_input.split(',')]

if colors:
    print(f"First color: {colors[0]}")
    print(f"Last color: {colors[-1]}")
