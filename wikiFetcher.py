import urllib.parse
import pandas as pd

def fetch_wiki_stars():
    query = """
    SELECT TOP 50 hostname, pl_name, pl_orbper, pl_trandur, pl_rade, st_teff, sy_tmag, disc_facility
    FROM pscomppars
    WHERE discoverymethod = 'Transit'
      AND sy_tmag < 11
      AND pl_orbper IS NOT NULL
    ORDER BY sy_tmag ASC
    """

    url = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=" + urllib.parse.quote(query) + "&format=csv"
    print(pd.read_csv(url))