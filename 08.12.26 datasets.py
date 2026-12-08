import pandas as pd
import plotly.graph_objects as go
covid_19_dataframe = "data science folder\\WHO-COVID-19-global-data.csv"
time_series = pd.read_csv(covid_19_dataframe, encoding = 'ISO-8859-1' )
print(f'\nTime : \n {time_series.head()}\n')
time_series.columns = ('DateReported', 'Country_code', 'Country', 'WHO_region', 'New_cases','Cumulative_cases','New_deaths','Cumulative_deaths')
print(f'\ntime series columns: \n {time_series.columns}\n')

# dateReported column is a string, convert it into date/time format
time_series['DateReported'] = pd.to_datetime(time_series['DateReported'])
print(f'\n changing format of DateRepoted to date/time: \n {time_series['DateReported']}\n')

time_series_dates = time_series.groupby("DateReported").sum()
print(f'\n time series dates: \n {time_series_dates} \n')

print(f'\ntime series dates with cumulative cases:\n {time_series_dates["Cumulative_cases"]}\n')

#plotting graphs 

fig1 = go.Figure()
fig1.add_trace(go.scatter(x=time_series_dates.index,
                 y =time_series_dates["Cumulative_cases"],
                line_color ="brown", fill = 'tonexty' ))
fig1.Update_layout(title = "cumulatiev case wolrdwide")
fig1.write_html("Fig1.html",auto_open = True)
#fill = none, 'tozerox', 'tonexty' - optional