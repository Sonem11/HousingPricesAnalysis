# Housing Prices Analysis

## Project Overview
This project demonstrates data analysis and visualization using Python.  
We analyze a dataset of housing prices across multiple Serbian cities, calculate average values, and visualize the distribution of prices and square footage.  
Additionally, we include trend charts to show how housing prices and sizes vary across cities.

## Technologies Used
- Python 3.14
- Pandas (data analysis)
- Matplotlib (visualization)

## Dataset
File: `housing.csv`

City,Price,SquareMeters
Belgrade,120000,60
Novi Sad,95000,55
Niš,70000,50
Kragujevac,85000,52
Subotica,65000,48
Čačak,80000,54
Zrenjanin,72000,49
Pančevo,78000,53


## Scripts
- `analysis.py` → Loads the dataset and calculates average price and average square meters.  
- `chart.py` → Creates bar charts showing housing prices and square footage per city.  
- `trend.py` → Creates line charts showing price trends and size trends across cities.  

## How to Run
1. Install dependencies:
pip install pandas matplotlib
2. Run analysis:
python analysis.py
3. Run charts:
python chart.py
python trend.py


## Results
- Average housing price and square meters are calculated and displayed in the console.  
- Bar charts show housing prices and square footage per city.  
- Line charts show price trends and size trends across cities.  

![Housing Prices](chart.png)  
![Price Trend](price_trend.png)  
![Size Trend](size_trend.png)

