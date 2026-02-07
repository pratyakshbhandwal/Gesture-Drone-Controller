import numpy as np
import os
from sklearn.model_selection import train_test_split
from tensorflow.keras.utils import to_categorical
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense


GESTURES = ["up", "down", "left", "right", "circle"]

X = []
y = []

for idx, gesture in enumerate(GESTURES):
    folder = os.path.join("dataset", gesture)

    if not os.path.exists(folder):
        raise FileNotFoundError(f"Missing folder: {folder}")

    for file in os.listdir(folder):
        if file.endswith(".npy"):
            data = np.load(os.path.join(folder, file))
            X.append(data.reshape(21, 3, 1))
            y.append(idx)

X = np.array(X)
y = to_categorical(y, num_classes=len(GESTURES))


X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=69, shuffle=True
)

model = Sequential([
    Conv2D(32, (3, 3), activation='relu', input_shape=(21, 3, 1)),
    MaxPooling2D((2, 1)),
    Conv2D(64, (3, 1), activation='relu'),
    Flatten(),
    Dense(128, activation='relu'),
    Dense(len(GESTURES), activation='softmax')
])

model.compile(
    optimizer='adam',
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

model.summary()

model.fit(
    X_train,
    y_train,
    epochs=25,
    validation_data=(X_test, y_test)
)

os.makedirs("model", exist_ok=True)
model.save("model/gesture_model.h5")

print("Model trained and saved successfully")
