import json 
import pandas as pd
import yfinance as yf 

portfolio = {}
try:
    with open("portfolio.json", "r") as f:
        portfolio = json.load(f)

except: 
    pass
def main(): 
    print("Welcome to FinTrack:")

    
    while True:


        opn = input("What action do u want to perform ? " \
            "\n1. Add a stock." \
            "\n2. View Portfolio" \
            "\n3. Remove a stock." \
            "\n4. Exit.\n")
        if opn == "1":
            ticker = input("Enter the ticker value: ")
            quantity = int(input("Enter the quantity of shares: "))
            sdata = yf.Ticker(ticker)
            bprice = float(sdata.info["regularMarketPrice"])
            print("Stock Name:", ticker,"|", "Quantity:", quantity, "|"," Last price: ",bprice)
            print("Portfolio Updated : Stock Added")
            stockdata = { "name": ticker, "Quantity Owned": quantity, "TotalVal" : bprice*quantity, "Last Price" : bprice  }
            portfolio[ticker] = stockdata
            with open("portfolio.json", "w") as f:
                json.dump(portfolio, f)
            input("Press Enter to continue....")

          

        elif opn == "2":
            if not portfolio:
                print("Portfolio is empty. Add A stock first.")
            
            
            else        :
                for ticker,data in portfolio.items():
                    print("Stock Name: ", data["name"])
                    print("Quantity Owned: ", data["Quantity Owned"])
                    print("Last Price: ", data["Last Price"] )
                    print("Total Value: ", data["TotalVal"])
                    print("--------")
            input("Press Enter to continue....")

        elif opn == "3":
            print("Which stock do you want to remove: ")
            t = input("Enter the Ticker of the stock you want to remove: ")
            rem= int(input("Enter the quantity you want to remove: "))
            lastprice = portfolio[t]["Last Price"]
            qowned = portfolio[t]["Quantity Owned"]
            newquantity = 0
            if rem >= qowned:
                del portfolio[t]
            elif rem < qowned:
                newquantity = qowned - rem
                portfolio[t]["Quantity Owned"] = newquantity
                portfolio[t]["TotalVal"] = lastprice*newquantity
                print("Portfolio Updated. Quantity", rem,"of", t,  "has been removed")
            
            with open("portfolio.json", "w") as f:
                json.dump(portfolio,f)
                
           
            input("Press Enter to continue....")

    
                        
        
        elif opn =="4":
            print("Thank you for using the program.")
            break
main()
