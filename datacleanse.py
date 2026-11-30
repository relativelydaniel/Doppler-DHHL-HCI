import numpy as np 
import pandas as pd
import polars as pl

class AnnoCleaner: # pull from each data source in two classes
    def __init__(self):
        # initialise both sources
        anno_file = "General Lexicon DHH Annotations.tsv"
        df1 = pd.read_csv(anno_file)
        return df1
        
    
    def clean_data(self, df1):
      
      # display dimensions of dataframe 
      print("\n Dimensions of dataframe")
      print(df1.shape) 
      
      print("\nColumn names") 
      print(df1.columns.tolist())
      
      # display first 15 rows 
      print("\n")
      print(df1.head(15)) 
      
      print(df1.info()) 
      
      # display count of missing values#
      print("\n Missing values count: ")
      print(df1.isnull().sum().reset_index(name = 'Missing Values Counted')) # process and clean individually before syncing via merging / concatenating
      
# convert to polars for data processing; keep as TSVs (raw format), use pandas for data cleaning and merging, then convert to polars for processing and analysis.

class CharCleaner: # second source
    def __init__(self):
        chara_file = "General Lexicon DHH Characters.tsv"
        df2 = pd.read_csv(chara_file)
        return df2
    
    def clean_data(self, df2):
        # display dimensions of dataframe 
        print("\n Dimensions of dataframe")
        print(df2.shape) 
        
        print("\nColumn names") 
        print(df2.columns.tolist())
        
        # display first 15 rows 
        print("\n")
        print(df2.head(15)) 
        
        print(df2.info()) 
        
        # display count of missing values#
        print("\n Missing values count: ")
        print(df2.isnull().sum().reset_index(name = 'Missing Values Counted')) # process and clean individually before syncing via merging / concatenating
        