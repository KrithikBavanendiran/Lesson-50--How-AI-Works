import colorama
from colorama import Fore, Style
from textblob import TextBlob

colorama.init()

print(f"{Fore.CYAN}👋🎉 Welcome to Sentiment Spy! 🕵️{Style.RESET_ALL}")

user_name=input(f"{Fore.MAGENTA}Please enter your name: {Style.RESET_ALL} ").strip()
if not user_name:
    user_name="Mystery Agent"

conversation_history=[]
positive=0
negative=0
neutral=0

print(f"\n{Fore.CYAN}Hello, Agent {user_name}")
print(f"Type a Sentence and I will analyze your sentences with TextBlob and show you the sentiment. ")
print(f"Type {Fore.YELLOW}'reset'{Fore.CYAN} to quit.{Style.RESET_ALL}")


while True:
    user_input=input(f"{Fore.GREEN}>> {Style.RESET_ALL}")

    if not user_input:
        print(f"{Fore.RED}Please enter some valid text or command.{Style.RESET_ALL}")
        continue

    if user_input.lower()=="exit":
        print(Fore.CYAN+"Here is the summary of the statements")
        print(Fore.GREEN+"Positive Statements: ",positive)
        print(Fore.YELLOW+"Neutral Statements: ",neutral)
        print(Fore.RED+"Negative Statements: ",negative)
        print(f"\n{Fore.BLUE} Exiting Sentiment Spy. Farewell, Agent {user_name}! {Style.RESET_ALL}")
        break
    elif user_input.lower()=="reset":
        conversation_history.clear()
        print(f"{Fore.CYAN}🎉 All conversation history cleared!{Style.RESET_ALL}")
        continue
    elif user_input.lower()=="history":
        if not conversation_history:
            print(f"{Fore.YELLOW}No conversation history yet.{Style.RESET_ALL}")
        else:
            print(f"{Fore.CYAN} Conversation History:{Style.RESET_ALL}")
            for idx, (text, polarity, sentiment_type) in enumerate(conversation_history, start=1):
                if sentiment_type=="Positive":
                    color= Fore.GREEN
                    emoji="😊"
                elif sentiment_type=="Negative":
                    color= Fore.RED
                    emoji="😢"
                else:
                    color=Fore.YELLOW
                    emoji="😐"

                print(f"{idx}. {color}{emoji} {text} "
                      f"(Polarity: {polarity:.2f}, {sentiment_type}){Style.RESET_ALL}")
        continue

    polarity= TextBlob(user_input).sentiment.polarity
    if polarity>0.25:
        sentiment_type="Positive"
        color= Fore.GREEN
        emoji="😊"
        positive+=1
    elif polarity<-0.25:
        sentiment_type="Negative"
        color= Fore.RED
        emoji="😢"
        negative+=1
    else:
        sentiment_type="Neutral"
        color=Fore.YELLOW
        emoji="😐"
        neutral+=1

    conversation_history.append((user_input, polarity, sentiment_type))

    print(f"{color}{emoji} {sentiment_type} sentiment detected! "
          f"(Polarity: {polarity:.2f}, {sentiment_type}){Style.RESET_ALL}")
