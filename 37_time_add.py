# 37. Overload '+' operator to find sum of 2 time
class Time:
    def __init__(self, hours, minutes, seconds):
        self.hours = hours
        self.minutes = minutes
        self.seconds = seconds
    
    def __add__(self, other):
        total_seconds = self.seconds + other.seconds
        total_minutes = self.minutes + other.minutes + total_seconds // 60
        total_hours = self.hours + other.hours + total_minutes // 60
        
        return Time(total_hours % 24, total_minutes % 60, total_seconds % 60)
    
    def __str__(self):
        return f"{self.hours:02d}:{self.minutes:02d}:{self.seconds:02d}"

h1 = int(input("Enter hours for time 1: "))
m1 = int(input("Enter minutes for time 1: "))
s1 = int(input("Enter seconds for time 1: "))
time1 = Time(h1, m1, s1)

h2 = int(input("Enter hours for time 2: "))
m2 = int(input("Enter minutes for time 2: "))
s2 = int(input("Enter seconds for time 2: "))
time2 = Time(h2, m2, s2)

result = time1 + time2
print(f"Time 1: {time1}")
print(f"Time 2: {time2}")
print(f"Sum: {result}")
