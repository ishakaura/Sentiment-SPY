from textblob import TextBlob
from colorama import init, Fore

init(autoreset=True)

print(Fore.CYAN + "=== Sentiment Spy ===")

while True:
    text = input("\nEnter a sentence (or 'exit' to quit): ")

    if text.lower() == "exit":
        print(Fore.YELLOW + "Goodbye!")
        break

    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity

    if polarity > 0:
        sentiment = "😊 Positive"
        color = Fore.GREEN
    elif polarity < 0:
        sentiment = "😔 Negative"
        color = Fore.RED
    else:
        sentiment = "😐 Neutral"
        color = Fore.YELLOW

    print(color + f"Sentiment: {sentiment}")
    print(color + f"Polarity Score: {polarity:.2f}")