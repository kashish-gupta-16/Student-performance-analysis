import pandas as pd

def load_data(path):
   
    df = pd.read_csv(path)
    print(f"Dataset Shape: {df.shape}")
    return df

def clean_data(df):
  
    df['Marks'] = df['Marks'].fillna(df['Marks'].mean())
    df['StudyHours'] = df['StudyHours'].fillna(df['StudyHours'].median())
    
    df = df[(df['StudyHours'] <= 15) & (df['Marks'] <= 100)]
    return df

def feature_engineering(df):
   
    def categorize(m):
        if m >= 80: return 'Excellent'
        if m >= 60: return 'Good'
        return 'Needs Improvement'
    
    df['Performance'] = df['Marks'].apply(categorize)
    
   
    df['EffortScore'] = df['StudyHours'] * df['Attendance']
    return df