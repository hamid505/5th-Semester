import pandas as pd
from sklearn.neighbors import KNeighborsClassifier

# Create dataset
df = pd.DataFrame({
    "speed": [2, 3, 4, 5, 6, 7, 8],
    "strength": [3, 4, 5, 6, 5, 5, 5],
    "level": [
        "Beginner", "Beginner", "Beginner", "Beginner",
        "Advanced", "Advanced", "Beginner"
    ]
})

# Select features and target
X = df[["speed", "strength"]]
y = df["level"]

# New player
new_player = pd.DataFrame({
    "speed": [9],
    "strength": [5]
})

# K = 1
model1 = KNeighborsClassifier(n_neighbors=1)
model1.fit(X, y)
prediction1 = model1.predict(new_player)

# K = 3
model3 = KNeighborsClassifier(n_neighbors=3)
model3.fit(X, y)
prediction3 = model3.predict(new_player)

# Display predictions
print("K = 1:", prediction1[0])
print("K = 3:", prediction3[0])

# Different K values use different numbers of
# nearest neighbors for voting.
