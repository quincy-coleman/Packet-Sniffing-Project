#Allows for the creation of a interactive web app
import dash
from dash import dcc, html, dash_table

#Pandas allows for the processing of data
import pandas as pd

#Allows for interaction to the packets.db file
import sqlite3

# Initialize Dash
app = dash.Dash(__name__)

# Fetch latest packet data from packets.db
def fetch_data():
    conn = sqlite3.connect('packets.db')
    df = pd.read_sql_query("SELECT * FROM packets ORDER BY timestamp DESC LIMIT 30", conn)
    conn.close()
    return df

# Fetches the top 5 IP talkers
def fetch_top_talkers():
    conn = sqlite3.connect('packets.db')
    df = pd.read_sql_query("SELECT src_ip, COUNT(*) as count FROM packets GROUP BY src_ip ORDER BY count DESC LIMIT 5", conn)
    conn.close()
    return df

# Define app layout and setup for the user interface
app.layout = html.Div([
    html.H1("LiveDash's Traffic Dashcam", style={'color': 'lightgreen', 'text-align': 'center'}),

    # This graph shows the protocol distribution
    dcc.Graph(id='protocol_chart'),

    # Top 5 IP Talkers Table (Above metadata table)
    html.H3("Top 5 IP Talkers", style={'color': 'lightgreen', 'text-align': 'center'}),
    dash_table.DataTable(
        id='big5',
        columns=[
            {"name": "Source IP", "id": "src_ip"},
            {"name": "Packet Count", "id": "count"}
        ],
        style_table={'overflowX': 'auto'},
        style_cell={'backgroundColor': 'black', 'color': 'lightgreen', 'padding': '5px'},
    ),

    # Live Packet Metadata Table
    html.H3("Live Packet Metadata", style={'color': 'lightgreen', 'text-align': 'center'}),
    dash_table.DataTable(
        id='packet_table',
        columns=[
            {"name": "Timestamp", "id": "timestamp"},
            {"name": "Source IP", "id": "src_ip"},
            {"name": "Destination IP", "id": "dst_ip"},
            {"name": "Protocol", "id": "protocol"},
            {"name": "Port", "id": "port"}
        ],
        style_table={'overflowX': 'auto'},
        style_cell={'backgroundColor': 'black', 'color': 'lightgreen', 'padding': '5px'},
    ),

    # Auto-refresh interval

#Updates the webpage every 20 seconds
    dcc.Interval(id='interval', interval=20000, n_intervals=0)
], style={'backgroundColor': 'black', 'padding': '20px', 'position': 'relative'})

@app.callback(
    [dash.Output('protocol_chart', 'figure'),
     dash.Output('big5', 'data'),
     dash.Output('packet_table', 'data')],
    dash.Input('interval', 'n_intervals')
)

#This updates the dashboard with latest data from the database
def update_dashboard(n):
    df_protocols = fetch_data()
    df_talkers = fetch_top_talkers()

    # Protocol Chart with Axis Labels
    protocol_fig = {
        'data': [{'x': df_protocols['protocol'], 'y': df_protocols['protocol'].value_counts(), 'type': 'bar', 'marker': {'color': 'lightgreen'}}],
        'layout': {'title': 'Packet Protocol Distribution', 'paper_bgcolor': 'black', 'font': {'color': 'lightgreen'},
                   'xaxis': {'title': 'Protocol Type', 'titlefont': {'color': 'lightgreen'}},
                   'yaxis': {'title': 'Packet Count', 'titlefont': {'color': 'lightgreen'}}}
    }

    # Update Top 5 Talkers Table
    talkers_data = df_talkers.to_dict('records')

    # Update Packet Metadata Table
    table_data = df_protocols.to_dict('records')

    return protocol_fig, talkers_data, table_data

if __name__ == "__main__":
    app.run(debug=True, port=8055)