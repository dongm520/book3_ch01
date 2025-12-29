import numpy as np
import matplotlib.pyplot as plt

scores = [70, 75, 80, 85, 90, 95]

print("데이터 개수:", len(scores))
print("평균:", np.mean(scores))
print("최댓값:", np.max(scores))
print("최솟값:", np.min(scores))


plt.plot(scores)
plt.title("Score Trend")
plt.xlabel("Index")
plt.ylabel("Score")
plt.show()
