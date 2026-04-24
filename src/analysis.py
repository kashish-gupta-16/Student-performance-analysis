import pandas as pd

def get_basic_stats(df):
    """Returns basic statistics of the dataset[cite: 9, 17]."""
    return df.describe()

def get_top_students(df, n=5):
    """Finds top 5 students based on Marks[cite: 12, 30]."""
    return df.nlargest(n, 'Marks')

def get_low_performers(df):
    """Finds students with Marks < 50[cite: 31]."""
    return df[df['Marks'] < 50]

def group_analysis(df):
    """
    Computes average marks grouped by attendance levels and study categories[cite: 35, 36].
    """
   
    attendance_grp = df.groupby(pd.cut(df['Attendance'], [0, 75, 100]))['Marks'].mean()
    
   
    study_grp = df.groupby(pd.cut(df['StudyHours'], [0, 5, 10, 15]))['Marks'].mean()
    
    return attendance_grp, study_grp

def extract_insights(df):
    """
    Extracts patterns to support the mandatory 5 insights[cite: 1, 38, 39].
    """
   
    correlation = df[['StudyHours', 'Attendance', 'Marks']].corr()
    
    
    perf_stats = df.groupby('Performance')['Marks'].mean()
    
   
    effort_impact = df[['EffortScore', 'Marks']].corr().iloc[0, 1]
    
    return correlation, perf_stats, effort_impact