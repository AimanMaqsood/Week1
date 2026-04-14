"""
Mock decision algorithm for Student 1's navigation testing
Provides waypoints with spray decision flags
"""

import json
import csv
import random

class MockSprayDecision:
    """Simulates weed detection and spray decision logic"""
    
    def __init__(self, field_size_m=50, num_weeds=10):
        """
        Args:
            field_size_m: size of square field in meters
            num_weeds: number of simulated weed clusters
        """
        self.field_size = field_size_m
        self.num_weeds = num_weeds
        self.weed_zones = self._generate_weed_zones()
    
    def _generate_weed_zones(self):
        """Generate random weed zones for testing"""
        weeds = []
        for i in range(self.num_weeds):
            weed = {
                'id': i,
                'x': random.uniform(-self.field_size/2, self.field_size/2),
                'y': random.uniform(-self.field_size/2, self.field_size/2),
                'z': -5.0,  # 5m altitude
                'density': random.choice(['low', 'medium', 'high']),
                'area_m2': random.uniform(0.5, 5.0)
            }
            weeds.append(weed)
        return weeds
    
    def get_waypoints_with_decision(self, grid_spacing=5.0):
        """
        Generate grid waypoints with spray decisions
        
        Args:
            grid_spacing: spacing between waypoints in meters
        
        Returns:
            List of waypoint dicts with spray_type field
        """
        waypoints = []
        waypoint_id = 0
        
        # Create a grid pattern
        num_points = int(self.field_size / grid_spacing)
        start = -self.field_size / 2
        
        for i in range(num_points):
            for j in range(num_points):
                x = start + i * grid_spacing
                y = start + j * grid_spacing
                z = -5.0  # 5m altitude (negative because down is positive in NED)
                
                # Check if this waypoint is near any weed zone
                spray_type = self._decide_spray(x, y)
                
                waypoint = {
                    'waypoint_id': waypoint_id,
                    'x_north': x,
                    'y_east': y,
                    'z_down': z,
                    'spray_type': spray_type,  # 'spot' or 'blanket'
                    'description': f"Spray {spray_type} at ({x:.1f}, {y:.1f})"
                }
                waypoints.append(waypoint)
                waypoint_id += 1
        
        return waypoints
    
    def _decide_spray(self, x, y):
        """Simple decision logic for testing"""
        # Check distance to any weed zone
        for weed in self.weed_zones:
            distance = math.sqrt((x - weed['x'])**2 + (y - weed['y'])**2)
            if distance < 2.0:  # Within 2m of weed
                if weed['density'] == 'high':
                    return 'blanket'
                else:
                    return 'spot'
        return 'none'  # No spray needed
    
    def save_waypoints(self, waypoints, format='csv'):
        """Save waypoints to file for Student 1 to use"""
        
        if format == 'csv':
            filename = 'test_waypoints_with_decision.csv'
            with open(filename, 'w', newline='') as f:
                fieldnames = ['waypoint_id', 'x_north', 'y_east', 'z_down', 'spray_type', 'description']
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(waypoints)
            print(f"Saved {len(waypoints)} waypoints to {filename}")
            
        elif format == 'json':
            filename = 'test_waypoints_with_decision.json'
            with open(filename, 'w') as f:
                json.dump(waypoints, f, indent=2)
            print(f"Saved {len(waypoints)} waypoints to {filename}")
        
        return filename

# Simple grid waypoints without complex decision
def get_simple_grid_waypoints():
    """Simple grid pattern for basic navigation testing"""
    waypoints = []
    waypoint_id = 0
    
    # Simple square pattern
    square_points = [
        (0, 0, -5),      # Start
        (10, 0, -5),
        (10, 10, -5),
        (0, 10, -5),
        (0, 0, -5)       # Return
    ]
    
    for x, y, z in square_points:
        waypoint = {
            'waypoint_id': waypoint_id,
            'x_north': x,
            'y_east': y,
            'z_down': z,
            'spray_type': 'test',
            'description': f"Test waypoint {waypoint_id}"
        }
        waypoints.append(waypoint)
        waypoint_id += 1
    
    return waypoints

if __name__ == "__main__":
    import math  # for distance calculation
    
    # Generate test waypoints
    print("Generating mock decision waypoints...")
    decision_maker = MockSprayDecision(field_size_m=30, num_weeds=8)
    waypoints = decision_maker.get_waypoints_with_decision(grid_spacing=5.0)
    
    # Save for Student 1
    decision_maker.save_waypoints(waypoints, 'csv')
    
    # Also create simple test pattern
    simple_waypoints = get_simple_grid_waypoints()
    with open('simple_test_waypoints.csv', 'w', newline='') as f:
        fieldnames = ['waypoint_id', 'x_north', 'y_east', 'z_down', 'spray_type', 'description']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(simple_waypoints)
    print("Created simple_test_waypoints.csv for basic testing")
    
    # Print summary
    print("\nWaypoint Summary:")
    print(f"Total waypoints: {len(waypoints)}")
    spray_types = {}
    for wp in waypoints:
        spray_types[wp['spray_type']] = spray_types.get(wp['spray_type'], 0) + 1
    print(f"Spray decisions: {spray_types}")