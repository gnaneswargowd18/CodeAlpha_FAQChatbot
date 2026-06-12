faqs = {
    "what is ai": "AI stands for Artificial Intelligence.",
    "what is machine learning": "Machine Learning is a subset of AI.",
    "what is python": "Python is a programming language."
}

question = input("Ask a question: ").lower()

if question in faqs:
    print(faqs[question])
else:
    print("Sorry, I don't know the answer.")