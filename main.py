import pandas

data=pandas.read_csv("sales sushi.csv")

#  popular_method=data["payment method"].mode()


# payment_counts=data["payment method"].value_counts()
# print(payment_counts)

# payment_counts.to_csv("reports/payment_counts.csv")

Giza_data=data[data.location =="Giza"]
print(Giza_data)

Giza_sales=Giza_data["sales"].sum()
print(Giza_sales)