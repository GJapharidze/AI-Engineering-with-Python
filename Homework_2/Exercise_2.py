totalSeconds = int(input("Enter number of seconds: "))
hours = totalSeconds // 3600
minutes = (totalSeconds - hours*3600) // 60
seconds = totalSeconds - hours * 3600 - minutes*60
print(totalSeconds, "seconds is", hours, "hours,", minutes, "minutes,", seconds, "seconds")