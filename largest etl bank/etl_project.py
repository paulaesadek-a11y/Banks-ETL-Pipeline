import sqlite3
import pandas as pd 
import numpy as np 
import requests 
from bs4 import BeautifulSoup 
from datetime import datetime
url = 'https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks'
table_attribs_ex = ['Name', 'MC_USD_Billion']
table_attribs_fin = ['Name', 'MC_USD_Billion', 'MC_GBP_Billion', 'MC_EUR_Billion', 'MC_INR_Billion']
csv_path = './Largest_banks_data.csv'
database_name = 'Banks.db'
table_name = 'Largest_banks'
log_file = 'code_log.txt'

def log_progress(message):
    ''' This function logs the mentioned message of a given stage of the
    code execution to a log file. Function returns nothing'''
    timestamp_format = '%Y-%b-%d %H:%M%S'
    now = datetime.now() 
    timestamp = now.strftime(timestamp_format)
    with open (log_file,'a') as f1:
        f1.write(timestamp + ':' + message + '\n')

def extract_from_url (url,table_attributes):
    ''' This function aims to extract the required
    information from the website and save it to a data frame. The
    function returns the data frame for further processing. '''
    dataframe = pd.DataFrame(columns= table_attributes)
    webpage = requests.get(url).text 
    data = BeautifulSoup(webpage,'html.parser')
    tables = data.find_all('tbody')
    rows = tables[0].find_all('tr')
    data_list = []
    for row in rows:
        col = row.find_all('td')
        if len(col) != 0:
            data_dict = {
                'Name': col[1].find_all('a')[1]['title'],
                'MC_USD_Billion': float(col[2].contents[0][:-1])
                        }
            data_list.append(data_dict)

    df = pd.DataFrame(data_list)
    return df

def transformation(df):
    ''' This function accesses the CSV file for exchange rate
	information, and adds three columns to the data frame, each
	containing the transformed version of Market Cap column to
	respective currencies'''
    rate_file = pd.read_csv('exchange_rate.csv')
    rate_dict = rate_file.set_index('Currency').to_dict()['Rate']
    # Exchange usd to gbp
    df['MC_GBP_Billion'] = [np.round(x * rate_dict['GBP'],2) for x in df['MC_USD_Billion']]
    # Exchange usd to eur
    df['MC_EUR_Billion'] = [np.round(x * rate_dict['EUR'],2) for x in df['MC_USD_Billion']]
    # Exchange usd to inr
    df['MC_INR_Billion'] = [np.round(x * rate_dict['INR'],2) for x in df['MC_USD_Billion']]
    return df 

def load_to_csv(df, output_path):
    ''' This function saves the final data frame as a CSV file in
	the provided path. Function returns nothing.'''
    output_df = df.to_csv(output_path,index=False)

def load_to_db(df, sql_connection, table_name):
    ''' This function saves the final data frame to a database
	table with the provided name. Function returns nothing.'''
    df.to_sql(table_name,sql_connection,if_exists='replace',index=False)


def run_query(query_statement, sql_connection):
    ''' This function runs the query on the database table and
    prints the output on the terminal. Function returns nothing. '''
    output_data = pd.read_sql(query_statement,sql_connection)
    print(query_statement) # Good practice to see which query is running
    print(output_data)     # This fulfills the 'prints on terminal' requirement
    return output_data


log_progress('Preliminaries complete. Initiating ETL process')

df = extract_from_url(url, table_attribs_ex)
log_progress('Data extraction complete. Initiating Transformation process')

df = transformation(df, csv_path)
log_progress('Data transformation complete. Initiating loading process')

load_to_csv(df, csv_path)
log_progress('Data saved to CSV file')

sql_connection = sqlite3.connect(database_name)
log_progress('SQL Connection initiated.')

load_to_db(df, sql_connection, table_name)
log_progress('Data loaded to Database as table. Running queries')

# Example Queries
run_query("SELECT * FROM Largest_banks", sql_connection)
run_query("SELECT AVG(MC_GBP_Billion) FROM Largest_banks", sql_connection)
run_query("SELECT Name FROM Largest_banks LIMIT 5", sql_connection)

log_progress('Process Complete.')
sql_connection.close()