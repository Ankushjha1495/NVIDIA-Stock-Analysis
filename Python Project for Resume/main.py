import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns 

df = pd.read_csv('NVIDIA_STOCK.csv', skiprows=[1,2])

df.rename(columns = {'Price' : 'Date'}, inplace=True)

df['Date']= pd.to_datetime(df['Date'], dayfirst = True)

print(df.info())

#Creating initial price for close
Initial_price = df['Close'].iloc[0]

#Creating last price for close
Final_price= df['Close'].iloc[-1]

print(Initial_price,Final_price)

Total_Growth_Percentage = ((Final_price-Initial_price)/Initial_price) *100

print(f"The total Growth Percentage of the Stock is {Total_Growth_Percentage:.2f}%")

# 'rolling' function pichle 50 rows ko pakadta hai aur 'mean' uska average nikaalta hai
df['MA50'] = df['Close'].rolling(window=50).mean()

# Check karne ke liye (shuruat mein NaN dikhega kyunki 50 din pure nahi hue)
print(df[['Date', 'Close', 'MA50']].tail())

avg_volume = df['Volume'].mean()

high_volume = df[df['Volume']> (avg_volume*2)]
print(f"Total Trading days:{len(df)}")
print(f"Double Volume: {len(high_volume)}")
print(high_volume.tail())

sns.set_theme(style='darkgrid')
plt.figure(figsize=(14,7))

sns.lineplot(data=df, x='Date', y='Close')
sns.lineplot(data= df, x='Date', y='MA50')
plt.show()

sns.scatterplot(data=high_volume, x='Date', y='Close')
plt.show()