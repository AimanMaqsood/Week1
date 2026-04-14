"""
Simple KML parser for Student 1's simulator setup
Extracts coordinates from KML and converts to CSV format
"""

import xml.etree.ElementTree as ET
import csv
import json

def parse_kml_to_waypoints(kml_file_path, output_format='csv'):
    """
    Extract coordinates from KML file
    
    Args:
        kml_file_path: path to KML file
        output_format: 'csv' or 'json'
    
    Returns:
        List of waypoint dictionaries
    """
    # Parse KML
    tree = ET.parse(kml_file_path)
    root = tree.getroot()
    
    # KML namespace
    ns = {'kml': 'http://www.opengis.net/kml/2.2'}
    
    waypoints = []
    waypoint_id = 0
    
    # Find all Placemark elements
    for placemark in root.findall('.//kml:Placemark', ns):
        name_elem = placemark.find('kml:name', ns)
        point_elem = placemark.find('.//kml:Point', ns)
        coordinates_elem = placemark.find('.//kml:coordinates', ns)
        
        if coordinates_elem is not None:
            # Coordinates format: "lon,lat,alt" or "lon,lat"
            coord_text = coordinates_elem.text.strip()
            parts = coord_text.split(',')
            
            lon = float(parts[0])
            lat = float(parts[1])
            alt = float(parts[2]) if len(parts) > 2 else 10.0  # default altitude
            
            waypoint = {
                'id': waypoint_id,
                'latitude': lat,
                'longitude': lon,
                'altitude': alt,
                'name': name_elem.text if name_elem is not None else f'WP{waypoint_id}'
            }
            waypoints.append(waypoint)
            waypoint_id += 1
    
    # Output based on format
    if output_format == 'csv':
        output_file = kml_file_path.replace('.kml', '_waypoints.csv')
        with open(output_file, 'w', newline='') as csvfile:
            fieldnames = ['id', 'latitude', 'longitude', 'altitude', 'name']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(waypoints)
        print(f"Saved CSV to: {output_file}")
        
    elif output_format == 'json':
        output_file = kml_file_path.replace('.kml', '_waypoints.json')
        with open(output_file, 'w') as jsonfile:
            json.dump(waypoints, jsonfile, indent=2)
        print(f"Saved JSON to: {output_file}")
    
    return waypoints

def create_test_waypoints():
    """Create a simple test KML file for Student 1"""
    test_kml_content = '''<?xml version="1.0" encoding="UTF-8"?>
<kml xmlns="http://www.opengis.net/kml/2.2">
  <Document>
    <name>Test Waypoints for Drone Navigation</name>
    <Placemark>
      <name>Takeoff Point</name>
      <Point>
        <coordinates>-122.308,47.398,10</coordinates>
      </Point>
    </Placemark>
    <Placemark>
      <name>Weed Zone 1</name>
      <Point>
        <coordinates>-122.307,47.399,10</coordinates>
      </Point>
    </Placemark>
    <Placemark>
      <name>Weed Zone 2</name>
      <Point>
        <coordinates>-122.309,47.400,10</coordinates>
      </Point>
    </Placemark>
    <Placemark>
      <name>Return Point</name>
      <Point>
        <coordinates>-122.308,47.398,10</coordinates>
      </Point>
    </Placemark>
  </Document>
</kml>'''
    
    with open('test_waypoints.kml', 'w') as f:
        f.write(test_kml_content)
    print("Created test_waypoints.kml")
    return 'test_waypoints.kml'

if __name__ == "__main__":
    # Create test file and parse it
    test_file = create_test_waypoints()
    waypoints = parse_kml_to_waypoints(test_file, 'csv')
    
    print("\nExtracted Waypoints:")
    for wp in waypoints:
        print(f"WP{wp['id']}: ({wp['latitude']}, {wp['longitude']}, {wp['altitude']}) - {wp['name']}")