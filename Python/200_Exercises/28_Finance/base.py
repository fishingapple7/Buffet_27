#Run "pip install yfinance" in a terminal

import yfinance as yf

yo = ""
a = 0

while(a==0):
    if(a==1):
        break

    listofdoomanddespairandeverythingunfair = ["NVDA", "SPCX", "AAPL", "GOOGL", "MSFT", "AMZN", "TSM", "TSLA", "META", "AVGO"]

    print("Heres a list of our tickers in order numerically: 1. NVIDIA , 2. SpaceX , 3. Apple , 4. Google , 5. Microsoft , 6. Amazon , 7. TSMC , 8. Tesla , 9. META , 10. Broadcom ")

    woahanumber = int(input("Please enter a ticker symbol number. "))
    woahanumber = woahanumber-1

    stock = yf.Ticker(listofdoomanddespairandeverythingunfair[woahanumber])
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info

    print(info["longName"])
    print(info["website"])
    print(listofdoomanddespairandeverythingunfair[woahanumber] + " Current Price:", current_price)

    yo = input("Do you want to continue using this application? (N,n,no,No) (if yes say whatever) ")
    if(yo=="N" or yo =="n" or yo =="No" or yo =="no"):
        a = 1
print("Thank you for using your time to use this!")