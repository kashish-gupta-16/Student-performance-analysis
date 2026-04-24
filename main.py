from src.preprocess import load_data, clean_data, feature_engineering
from src.analysis import *

def main():
    print("--- Student Performance Analysis System ---")
    
    
    df = load_data('data/student_dataset_v2.csv')
    df = clean_data(df)
    df = feature_engineering(df)
  
    print("\nTop 5 Students:")
    print(get_top_students(df))
    
    print("\nBasic Statistics:")
    print(get_basic_stats(df))
    
    print("\nAnalysis Complete.")

if __name__ == "__main__":
    main()