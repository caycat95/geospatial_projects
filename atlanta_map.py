import geopandas
from geodatasets import get_path
import matplotlib.pyplot as plt
import webbrowser

"""
This script loads geospatial data for Atlanta neighborhoods, calculates the area of each region,
and creates an interactive choropleth map using GeoPandas' explore() method.

The result is saved as an HTML file and opened automatically in your browser.
"""

path_to_data = get_path("geoda.atlanta")

try:
    gdf = geopandas.read_file(path_to_data)
except Exception as e:
    print(f"Failed to load geospatial data: {e}")

gdf = gdf.set_index("NAME")
gdf["area"] = gdf.area
print(gdf["area"])

m = gdf.explore("area", legend=False)
m.save("interactive_map.html")
webbrowser.open("interactive_map.html")