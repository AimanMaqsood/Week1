"""
Coordinate conversion helper for AirSim
Converts lat/lon/alt to NED coordinates for drone navigation
"""

import math

class CoordinateConverter:
    """Convert between lat/lon and local NED coordinates"""
    
    def __init__(self, ref_lat, ref_lon, ref_alt=0):
        """
        Initialize with reference point (origin of NED frame)
        
        Args:
            ref_lat: reference latitude in degrees
            ref_lon: reference longitude in degrees
            ref_alt: reference altitude in meters
        """
        self.ref_lat = math.radians(ref_lat)
        self.ref_lon = math.radians(ref_lon)
        self.ref_alt = ref_alt
        
        # Earth radius in meters (approximate)
        self.earth_radius = 6371000
    
    def lat_lon_to_ned(self, lat, lon, alt):
        """
        Convert lat/lon/alt to NED coordinates
        
        Args:
            lat: latitude in degrees
            lon: longitude in degrees
            alt: altitude in meters (AMSL)
        
        Returns:
            (north, east, down) in meters
        """
        lat_rad = math.radians(lat)
        lon_rad = math.radians(lon)
        
        # Calculate differences
        delta_lat = lat_rad - self.ref_lat
        delta_lon = lon_rad - self.ref_lon
        
        # Convert to meters
        north = delta_lat * self.earth_radius
        east = delta_lon * self.earth_radius * math.cos(self.ref_lat)
        down = -(alt - self.ref_alt)  # NED: down is positive downward
        
        return (north, east, down)
    
    def ned_to_lat_lon(self, north, east, down):
        """
        Convert NED coordinates back to lat/lon/alt
        
        Args:
            north: north displacement in meters
            east: east displacement in meters
            down: down displacement in meters (positive down)
        
        Returns:
            (lat, lon, alt) in degrees and meters AMSL
        """
        # Convert to lat/lon
        delta_lat = north / self.earth_radius
        delta_lon = east / (self.earth_radius * math.cos(self.ref_lat))
        
        lat_rad = self.ref_lat + delta_lat
        lon_rad = self.ref_lon + delta_lon
        
        lat = math.degrees(lat_rad)
        lon = math.degrees(lon_rad)
        alt = self.ref_alt - down  # Convert down back to altitude
        
        return (lat, lon, alt)
    
    def waypoints_to_ned(self, waypoints_csv):
        """
        Convert CSV waypoints to NED coordinates
        
        Args:
            waypoints_csv: path to CSV file with lat/lon/alt
        
        Returns:
            List of NED waypoints [(north, east, down), ...]
        """
        import csv
        
        ned_waypoints = []
        
        with open(waypoints_csv, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                lat = float(row['latitude'])
                lon = float(row['longitude'])
                alt = float(row['altitude'])
                
                north, east, down = self.lat_lon_to_ned(lat, lon, alt)
                ned_waypoints.append((north, east, down))
        
        return ned_waypoints

# Example usage for Student 1
if __name__ == "__main__":
    # Create converter with reference point (first waypoint)
    ref_lat = 47.398
    ref_lon = -122.308
    ref_alt = 10.0
    
    converter = CoordinateConverter(ref_lat, ref_lon, ref_alt)
    
    # Test conversion
    test_points = [
        (47.398, -122.308, 10.0),  # Reference point (should be 0,0,-10? Wait, down is positive)
        (47.399, -122.307, 12.0),
        (47.400, -122.309, 15.0)
    ]
    
    print("Coordinate Conversion Test:")
    print("-" * 50)
    for lat, lon, alt in test_points:
        north, east, down = converter.lat_lon_to_ned(lat, lon, alt)
        print(f"({lat}, {lon}, {alt}) -> N: {north:.2f}m, E: {east:.2f}m, D: {down:.2f}m")