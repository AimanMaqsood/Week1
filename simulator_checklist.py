"""
Checklist verification script for Student 1
Tests basic AirSim functionality
"""

import airsim
import time
import sys

class SimulatorChecker:
    """Verify AirSim setup and basic operations"""
    
    def __init__(self):
        self.client = None
        self.passed_tests = []
        self.failed_tests = []
    
    def check_connection(self):
        """Test 1: Verify connection to AirSim"""
        print("\n[TEST 1] Checking AirSim connection...")
        try:
            self.client = airsim.MultirotorClient()
            self.client.confirmConnection()
            print("✓ Connection successful")
            self.passed_tests.append("Connection")
            return True
        except Exception as e:
            print(f"✗ Connection failed: {e}")
            self.failed_tests.append("Connection")
            return False
    
    def check_arm_and_takeoff(self):
        """Test 2: Arm and takeoff"""
        print("\n[TEST 2] Testing arm and takeoff...")
        try:
            self.client.enableApiControl(True)
            self.client.armDisarm(True)
            print("✓ Drone armed")
            
            # Takeoff to 5m
            self.client.takeoffAsync(5).join()
            print("✓ Drone took off to 5m")
            self.passed_tests.append("Arm and Takeoff")
            return True
        except Exception as e:
            print(f"✗ Arm/takeoff failed: {e}")
            self.failed_tests.append("Arm and Takeoff")
            return False
    
    def check_waypoint_navigation(self, waypoints_csv):
        """Test 3: Navigate to waypoints"""
        print("\n[TEST 3] Testing waypoint navigation...")
        try:
            import csv
            
            with open(waypoints_csv, 'r') as f:
                reader = csv.DictReader(f)
                waypoints = [(float(row['x_north']), float(row['y_east']), float(row['z_down'])) 
                            for row in reader]
            
            print(f"Testing {len(waypoints)} waypoints...")
            for i, (x, y, z) in enumerate(waypoints):
                print(f"  Flying to waypoint {i}: ({x}, {y}, {z})")
                self.client.moveToPositionAsync(x, y, z, 5).join()
                time.sleep(1)
            
            print("✓ Waypoint navigation successful")
            self.passed_tests.append("Waypoint Navigation")
            return True
        except Exception as e:
            print(f"✗ Waypoint navigation failed: {e}")
            self.failed_tests.append("Waypoint Navigation")
            return False
    
    def check_land(self):
        """Test 4: Land and disarm"""
        print("\n[TEST 4] Testing landing...")
        try:
            self.client.landAsync().join()
            print("✓ Drone landed")
            
            self.client.armDisarm(False)
            self.client.enableApiControl(False)
            print("✓ Drone disarmed")
            self.passed_tests.append("Landing")
            return True
        except Exception as e:
            print(f"✗ Landing failed: {e}")
            self.failed_tests.append("Landing")
            return False
    
    def run_all_tests(self, waypoints_file='simple_test_waypoints.csv'):
        """Run all verification tests"""
        print("="*60)
        print("AIRSIM SIMULATOR VERIFICATION CHECKLIST")
        print("="*60)
        
        # Run tests in sequence
        if not self.check_connection():
            print("\n✗ CRITICAL: Cannot connect to AirSim. Make sure AirSim is running.")
            return False
        
        if not self.check_arm_and_takeoff():
            print("\n✗ CRITICAL: Cannot arm or takeoff. Check AirSim settings.")
            return False
        
        self.check_waypoint_navigation(waypoints_file)
        self.check_land()
        
        # Print summary
        print("\n" + "="*60)
        print("TEST SUMMARY")
        print("="*60)
        print(f"Passed: {len(self.passed_tests)}/{len(self.passed_tests) + len(self.failed_tests)}")
        for test in self.passed_tests:
            print(f"  ✓ {test}")
        for test in self.failed_tests:
            print(f"  ✗ {test}")
        
        return len(self.failed_tests) == 0

if __name__ == "__main__":
    # Usage
    checker = SimulatorChecker()
    
    # Check if waypoints file exists
    waypoints_file = 'simple_test_waypoints.csv'
    import os
    if not os.path.exists(waypoints_file):
        print(f"Warning: {waypoints_file} not found. Creating simple waypoints...")
        from mock_decision import get_simple_grid_waypoints
        import csv
        waypoints = get_simple_grid_waypoints()
        with open(waypoints_file, 'w', newline='') as f:
            fieldnames = ['waypoint_id', 'x_north', 'y_east', 'z_down', 'spray_type', 'description']
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(waypoints)
        print(f"Created {waypoints_file}")
    
    # Run verification
    success = checker.run_all_tests(waypoints_file)
    
    if success:
        print("\n✓ All tests passed! Simulator is ready for integration.")
    else:
        print("\n✗ Some tests failed. Check the errors above.")
        sys.exit(1)