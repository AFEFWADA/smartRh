from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Training data
texts = [
    "Je veux organiser un dîner d'équipe",
    "Activité karting avec les employés",
    "Team building jeudi",
    "Je veux modifier mon contrat",
    "Demande de congé",
    "Changer mon salaire"
]

labels = [
    "TEAM_BUILDING",
    "TEAM_BUILDING",
    "TEAM_BUILDING",
    "OTHER",
    "OTHER",
    "OTHER"
]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)

model = MultinomialNB()
model.fit(X, labels)

def detect_intent_ai(message):
    X_test = vectorizer.transform([message])
    return model.predict(X_test)[0]
