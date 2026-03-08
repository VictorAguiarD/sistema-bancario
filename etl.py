import pandas as pd
import json
import os
import math

# Excel file path
excel_file = 'baseDio/805d54f9-6d53-4246-bed7-4aa2da615923.xlsx'

# Output JSON file
output_path = 'dashboard/dashboard_data.json'

def clean_value(val):
    if pd.isna(val):
        return None
    # For dates, convert to string
    if isinstance(val, pd.Timestamp):
        return val.strftime('%Y-%m-%d')
    # If float and it's nan, convert to None
    if isinstance(val, float) and math.isnan(val):
        return None
    return val

def run_etl():
    print(f"Reading data from {excel_file}...")
    
    # Read the 'B̳ases' sheet
    df = pd.read_excel(excel_file, sheet_name='B̳ases')
    
    # Strip whitespace from column names just in case
    df.columns = df.columns.str.strip().str.replace('\n', ' ')
    
    # Basic data info
    print(f"Loaded {len(df)} rows.")
    
    # Fill NaN values with meaningful defaults if needed
    # (Though we might process them as None in clean_value)
    
    # Metrics to calculate for the dashboard:
    # 1. Total Subscribers
    total_subscribers = len(df)
    
    # 2. Total Revenue (sum of Total Value)
    # Ensure 'Total Value' is numeric
    df['Total Value'] = pd.to_numeric(df['Total Value'], errors='coerce').fillna(0)
    total_revenue = float(df['Total Value'].sum())
    
    # 3. Plan Distribution
    plan_distribution = df['Plan'].value_counts().to_dict()
    
    # 4. Subscription Type (Monthly/Annual etc)
    sub_type_distribution = df['Subscription Type'].value_counts().to_dict()
    
    # 5. Auto Renewal Status
    auto_renewal_counts = df['Auto Renewal'].value_counts().to_dict()
    
    # 6. Revenue by Plan
    revenue_by_plan = df.groupby('Plan')['Total Value'].sum().to_dict()
    
    # 7. Add-ons (EA Play, Minecraft)
    ea_play_count = df['EA Play Season Pass'].apply(lambda x: str(x).strip().lower() == 'yes').sum()
    minecraft_count = df['Minecraft Season Pass'].apply(lambda x: str(x).strip().lower() == 'yes').sum()
    
    # 8. Monthly Growth (Subscribers by Start Date month)
    # Convert 'Start Date' to datetime, then format as YYYY-MM
    df['Start Date'] = pd.to_datetime(df['Start Date'], errors='coerce')
    df['Start Month'] = df['Start Date'].dt.strftime('%Y-%m')
    monthly_subs = df.groupby('Start Month').size().to_dict()
    # Remove NaT (which becomes NaN string usually) if present
    monthly_subs = {k: v for k, v in monthly_subs.items() if str(k) != 'nan'}
    
    # Compile the final dictionary
    dashboard_data = {
        'summary': {
            'totalSubscribers': total_subscribers,
            'totalRevenue': total_revenue,
            'eaPlaySubscribers': int(ea_play_count),
            'minecraftSubscribers': int(minecraft_count)
        },
        'charts': {
            'planDistribution': plan_distribution,
            'subscriptionTypeDistribution': sub_type_distribution,
            'autoRenewal': auto_renewal_counts,
            'revenueByPlan': revenue_by_plan,
            'monthlySignups': monthly_subs
        },
        'raw_data': df.head(10).fillna("").to_dict(orient='records') # Just a sample for debug
    }
    
    # Ensure the dashboard directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Write to JSON
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(dashboard_data, f, indent=4, default=clean_value)
    
    print(f"ETL completed successfully! Data saved to {output_path}")

if __name__ == '__main__':
    run_etl()
