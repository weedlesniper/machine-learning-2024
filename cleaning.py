import pandas as pd
import numpy as np
#Purpose: print unique count for a specific column 
def print_unique_count(data, column_name):
    unique_values_count = data[column_name].nunique()
    print("Number of unique values in '{}' column: {}".format(column_name, unique_values_count))

#Purpose: print unique value count for every attribute 
def print_unique_count_dataframe(data):
    for column_name in data.columns:
        print_unique_count(data, column_name)

#purpose: return list of rows that have NaN values greater than threshold
def find_rows_with_nulls(data, threshold):
    # count null values in each row
    null_counts = data.isnull().sum(axis=1)
    # rilter rows with at least `threshole null values
    filtered_rows = data[null_counts >= threshold]
    return filtered_rows, len(filtered_rows)

#purpose: remove rows with null values given a threshold to check against
def remove_rows_with_nulls(inputData, threshold):
    cleaned_data = inputData.copy()
    null_counts = cleaned_data.isnull().sum(axis=1)
    filtered_rows = cleaned_data[null_counts < threshold]
    return filtered_rows       

#purpose: print status keyword when spelled wrong
def print_status_without_keywords(data):
    for index, row in data.iterrows():
        status = row['Status']
        if isinstance(status, str) and 'Subcooled' not in status and 'Superheated' not in status:
            print(status)

#purpose: fix data inaccuracies in the form of types in Status. 
def correct_status_typos(data):
    # Define valid status strings
    valid_status = ['Subcooled', 'Superheated']

    # Create a new DataFrame to store corrected values
    corrected_data = data.copy()

    # Iterate through each value in the 'Status' column
    for index, value in data['Status'].items():
        # Check if the value is a string
        if isinstance(value, str):
            # Check if the value contains 'sub' or 'heat'
            if 'sub' in value.lower():
                corrected_data.at[index, 'Status'] = 'Subcooled'
            elif 'heat' in value.lower():
                corrected_data.at[index, 'Status'] = 'Superheated'
            # Check if the value is a typo and not already corrected
            elif value.lower() not in valid_status:
                # Replace the typo with the correct spelling
                if 'subcooled' in value.lower():
                    corrected_data.at[index, 'Status'] = 'Subcooled'
                elif 'superheated' in value.lower():
                    corrected_data.at[index, 'Status'] = 'Superheated'
    return corrected_data


def count_rows_with_null_values(data, column):
    # Filter rows where the specified column has NaN values
    null_rows = data[data[column].isnull()]
    # Count the number of rows with NaN values for the specified column
    null_count = len(null_rows)
    print(f"Number of rows with NaN values for '{column}': {null_count}")

def count_unique_sums(data2, input_feature_indices):
    # Initialize a set to store the unique sums
    unique_sums = set()
    # Iterate over each row in the data
    for index, row in data2.iterrows():
        # Retrieve the values of the input features using the pre-defined indicies (LBT, LCP and LCT)
        input_features = row[input_feature_indices]
        
        # check if any are null (if they are it will produce unexpected output)
        if not input_features.isnull().any():
            # sum LBT, LCP and LCT
            total_sum = input_features.sum()
            # use set to ensure uniqueness 
            unique_sums.add(total_sum)

    print(unique_sums)
    return len(unique_sums)

##Method: impute_LiquidBoilingTemp
##Input: Takes dataframe, 
##Ouput: fixed dataframe with updated training examples where Liquid Boiling Tempurature was null
##Purpose: To remove null values from training examples, method assigns new value to null attribute based on sum of row index 16 and 18
def impute_LiquidBoilingTemp(data):
    # Iterate through each row in the data
    for index, row in data.iterrows():
        # Check if the 'Liquid Boiling Temperature (K)' column is null
        if pd.isnull(row['Liquid Boiling Temperature (K)']):
            # Calculate the sum of values at indices 16 and 18
            otherSum = row.iloc[16] + row.iloc[18]
            # Update 'Liquid Boiling Temperature (K)' based on the sum
            if otherSum == 189.9:
                # Set 'Liquid Boiling Temperature (K)' to -1 if the sum is 189.9
                data.at[index, 'Liquid Boiling Temperature (K)'] = -1
            else:
                # Set 'Liquid Boiling Temperature (K)' to -40 otherwise
                data.at[index, 'Liquid Boiling Temperature (K)'] = -42
    
    # Return the updated data frame
    return data

##Method: impute_LiquidCriticalPressure
##Input: Takes dataframe, 
##Ouput: fixed dataframe with updated training examples where  LiquidCriticalPressure was null
##Purpose: To remove null values from training examples, method assigns new value to null attribute based on sum of row index 17 and 18
def impute_LiquidCriticalPressure(data):
    # Iterate through each row in the data
    for index, row in data.iterrows():
        # Check if the 'Liquid Boiling Temperature (K)' column is null
        if pd.isnull(row['Liquid Critical Pressure (bar)']):
            # Calculate the sum of values at indices 16 and 18
            otherSum = row.iloc[17] + row.iloc[18]
            
            # Update 'Liquid Boiling Temperature (K)' based on the sum
            if otherSum == 151.0:
                # Set 'Liquid Boiling Temperature (K)' to -1 if the sum is 189.9
                data.at[index, 'Liquid Critical Pressure (bar)'] = 37.9
            else:
                # Set 'Liquid Boiling Temperature (K)' to -40 otherwise
                data.at[index, 'Liquid Critical Pressure (bar)'] = 42.5
    
    # Return the updated data frame
    return data
def impute_LiquidCriticalTemperature(data):
    # Iterate through each row in the data
    for index, row in data.iterrows():
        # Check if the 'Liquid Critical Temperature (K)' column is null
        if pd.isnull(row['Liquid Critical Temperature (K)']):
            # Calculate the sum of values at indices 16 and 18
            otherSum = row.iloc[16] + row.iloc[17]

            
            if otherSum == 36.9:
                data.at[index, 'Liquid Critical Temperature (K)'] = 152.0
            else:
                data.at[index, 'Liquid Critical Temperature (K)'] = 96.7
    
    # Return the updated data frame
    return data

def print_rowsVapourLiquidTemp(data, column):
    # Filter rows where column is null
    null_critical_pressure_rows = data[data[column].isnull()]

    # Information about rows that probably pertains to Liquid and vapour temp
    predefined_row_indices = [2, 8, 9,15,16,17,18]

    for index, row in null_critical_pressure_rows.iterrows():
        selected_features = row[predefined_row_indices]
        print(selected_features)
        print()


def convert_to_tank_volume(data):
    data['Tank Volume (m^3)'] = data['Tank Width (m)'] * data['Tank Length (m)'] * data['Tank Height (m)']
    return data

def print_attribute_range(data, attribute):
    min_val = data[attribute].min()
    max_val = data[attribute].max()
    print(f"Range of '{attribute}': [{min_val}, {max_val}]")

def calculate_mape(y_true, y_pred):
    return np.mean(np.abs((y_true - y_pred) / y_true)) * 100