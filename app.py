import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html  

ratings = pd.read_csv("outcomes_large.csv")

summary_df = ratings.groupby(['Outcome','RAG']).agg( RAG_count = ('RAG','count') ).reset_index()

summary_df ['Total_Interventions']= summary_df.groupby('Outcome')['RAG_count'].transform('sum')

summary_df['Percentage'] = (summary_df['RAG_count']/summary_df['Total_Interventions'])*100

summary_df['Percentage_Rounded'] = round((summary_df['RAG_count']/summary_df['Total_Interventions'])*100)

total = summary_df['RAG_count'].sum()

fig = px.bar(data_frame=summary_df,y='Outcome',x='Percentage', title = "Summary by RAG and Outcome", color_discrete_map={"Red":"#bd0a1b","Amber":"#ffcc00", "Green":"#00610E"}, color= "RAG", category_orders={"RAG": ["Red", "Amber", "Green"]}, text='Percentage_Rounded', orientation='h')

app = Dash()
app.layout = html.Div([
            #Header
            html.Div(
                     [
                              html.Img(src="https://images.seeklogo.com/logo-png/43/2/uk-coat-of-arms-minimal-logo-png_seeklogo-431122.png", style={"width": "50px","margin-left":"10px"}),
                              html.H6("Defra", style={"fontFamily":"Arial", "color":"#E6E6E6", "margin-left":"20px"}),
                              html.H3("ExCo Dashboard", style={"fontFamily":"Arial", "color":"white","margin-left":"20px"}),
                              html.H4("OFFICIAL", style={"fontFamily":"Arial", "color":"white", "position":"absolute","left":"45%"})
                     ],
                     style={'display':'flex','align-items': 'center','background-color': '#3D3D3D'}
                    ),
            #Green line        
            html.Div(style={"height":"4px","background-color":"#00A33B"}),   
            #Plot     
            dcc.Graph(figure=fig)
        ]
    )
 

if __name__ == '__main__':
    app.run(debug=True)