import glassdoor_scraper as gs

df = gs.get_jobs("Data Scientist", 10, True)

print(df.head())