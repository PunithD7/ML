import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import re

data = {
  'message': [
       'Hey, how are you doing today?',
       'Ok lar... Joking wif u oni...',
       "U dun say so early hor... U c already then say...",
       'Free entry in 2 wkly comp to win FA Cup final tkts 21st May 2005',
       'WINNER!! As a valued network customer you have been selected to receivea £900 prize reward!',
       "Congrats! 1 year special cinema pass for 2 is yours. call 09061209465 now!",
       "Claim your £5000 prize! Call now to claim your reward!",
       "I'm in town now. Can we meet?",
       "Double mins and 1000 txts on all networks! Unlimited calls. Call free now!",
       "Urgent! We are trying to contact you. Today is your last chance to win!"
  ],
    'label': [0, 0, 0, 1, 1, 1, 1, 0, 1, 1]
}

df = pd.DataFrame(data)

def preprocess_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    return text

df['clean_message'] = df['message'].apply(preprocess_text)

X = df['clean_message']
y = df['label']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

model = LogisticRegression()
model.fit(X_train_tfidf, y_train)

y_pred = model.predict(X_test_tfidf)

accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy:.2f}")
print("\nTest Results:")
for i, (actual, pred) in enumerate(zip(y_test, y_pred)):
    status = "SPAM" if pred == 1 else "HAM"
    print(f"Message: {X_test.iloc[i]} -> Predicted: {status}")

new_messages = [
    "Hey buddy, want to grab lunch today?",
    "FREE iPhone 15! Click here to claim NOW!!!",
    "Your account needs urgent verification!"
]
print("\nNew Messages Test:")
new_messages_clean = [preprocess_text(msg) for msg in new_messages]
new_tfidf = vectorizer.transform(new_messages_clean)
new_predictions = model.predict(new_tfidf)
for msg, pred in zip(new_messages, new_predictions):

    status = "SPAM 🚨" if pred == 1 else "HAM ✅"

    print(f"'{msg}' -> {status}")