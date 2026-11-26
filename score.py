import matplotlib.pyplot as plt

days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
score = [70, 85, 60, 90, 75, 67, 74]

plt.plot(days,score)
plt.title('My Quiz Score Tracker')
plt.xlabel('Days of the Week')
plt.ylabel('Score')
plt.grid(True)
plt.ylim(0, 100)
plt.show()

plt.plot(days, score, marker='o', linestyle='dashed', color='blue', linewidth=2)
plt.title('My Quiz Score Tracker')
plt.xlabel('Days of the Week')
plt.ylabel('Score')
plt.grid(True)
plt.ylim(0, 100)
plt.show()

plt.bar(days, score, color='orange')
plt.title('My Quiz Score Bar Chart')
plt.xlabel('Days of the Week')
plt.ylabel('Score')
plt.ylim(0, 100)
plt.show()