# AIML Mini Project 2: Spam Email Classifier using Naive Bayes
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split

emails = [
    "Win a free lottery now",
    "Limited offer claim your prize",
    "Meeting scheduled for tomorrow morning",
    "Please review the attached project report",
    "You have won cash reward click here",
    "Let us catch up for lunch today",
    "Free gift card waiting for you",
    "Team meeting notes attached for review"
]
labels = [1, 1, 0, 0, 1, 0, 1, 0]  # 1 = spam, 0 = not spam

vectorizer = CountVectorizer()
x = vectorizer.fit_transform(emails)

x_train, x_test, y_train, y_test = train_test_split(x, labels, test_size=0.25, random_state=42)

model = MultinomialNB()
model.fit(x_train, y_train)

print("Model accuracy:", round(model.score(x_test, y_test) * 100, 2), "%")

test_email = ["Claim your free prize now"]
test_vector = vectorizer.transform(test_email)
prediction = model.predict(test_vector)

print("Prediction for test email:", "Spam" if prediction[0] == 1 else "Not Spam")
