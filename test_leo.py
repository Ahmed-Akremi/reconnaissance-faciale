#!/usr/bin/env python3
"""
Test script for Leo the Rat Chatbot
Demonstrates automated snack detection
"""

from leo_chatbot import LeoSnackDetector

def run_automated_tests():
    """Run automated tests with sample data"""
    
    detector = LeoSnackDetector()
    
    print("\n" + "="*70)
    print("🧪 AUTOMATED TEST MODE - LEO SNACK DETECTOR")
    print("="*70)
    
    # Test cases
    test_cases = [
        {
            "name": "Single Light Movement",
            "data": [[2.0, 1.5, 1.0]],
            "expected_snacks": "≈1"
        },
        {
            "name": "Multiple Quick Movements",
            "data": [[3.0, 5.0, 1.5], [2.5, 4.0, 1.2], [1.8, 3.5, 1.0]],
            "expected_snacks": "≈5-8"
        },
        {
            "name": "Heavy Single Movement",
            "data": [[8.0, 7.0, 2.5]],
            "expected_snacks": "≈14"
        },
        {
            "name": "Stealth Mode (Low Readings)",
            "data": [[0.5, 0.8, 0.5], [0.3, 0.6, 0.4]],
            "expected_snacks": "0"
        },
        {
            "name": "Mixed Activity Pattern",
            "data": [[2.5, 3.0, 1.5], [4.0, 2.5, 2.0], [1.5, 1.8, 1.0], [3.5, 4.0, 1.8]],
            "expected_snacks": "≈8-12"
        }
    ]
    
    results = []
    
    for i, test in enumerate(test_cases, 1):
        print(f"\n{'='*70}")
        print(f"TEST {i}: {test['name']}")
        print("="*70)
        print(f"📊 Input: {test['data']}")
        print(f"📝 Expected: {test['expected_snacks']} snacks")
        
        # Calculate snacks
        snacks = detector.calculate_snacks(test['data'])
        analysis = detector.analyze_movement_pattern(test['data'])
        
        print(f"🎯 Result: {snacks} snacks detected")
        print(f"⚠️  Suspicion Level: {analysis['suspicion_level']}")
        print(f"📈 Avg Amplitude: {analysis['avg_amplitude']:.2f}")
        print(f"📈 Avg Frequency: {analysis['avg_frequency']:.2f}")
        print(f"📈 Avg Duration: {analysis['avg_duration']:.2f}")
        
        results.append({
            "test": test['name'],
            "snacks": snacks,
            "suspicion": analysis['suspicion_level']
        })
    
    # Summary
    print(f"\n{'='*70}")
    print("📊 TEST SUMMARY")
    print("="*70)
    
    total_snacks = sum(r['snacks'] for r in results)
    print(f"\n🐀 Total snacks detected across all tests: {total_snacks}")
    print(f"✅ Tests completed: {len(test_cases)}")
    
    print("\n🎯 Breakdown:")
    for r in results:
        print(f"   • {r['test']}: {r['snacks']} snacks ({r['suspicion']} suspicion)")
    
    print("\n" + "="*70)
    print("✅ All tests completed successfully!")
    print("="*70 + "\n")


def interactive_demo():
    """Quick interactive demo"""
    print("\n" + "="*70)
    print("🎮 QUICK DEMO MODE")
    print("="*70)
    print("\nThis demonstrates Leo stealing snacks in real-time!\n")
    
    detector = LeoSnackDetector()
    
    scenarios = [
        {
            "scenario": "Leo spots a cookie on the shelf",
            "data": [[2.5, 3.0, 1.5]]
        },
        {
            "scenario": "Leo drags a heavy cheese wheel",
            "data": [[7.0, 6.0, 3.0]]
        },
        {
            "scenario": "Leo makes multiple quick grabs",
            "data": [[2.0, 4.0, 1.0], [2.5, 5.0, 0.8], [1.8, 4.5, 0.9]]
        }
    ]
    
    for i, scene in enumerate(scenarios, 1):
        print(f"\n{'='*70}")
        print(f"SCENARIO {i}: {scene['scenario']}")
        print("="*70)
        
        snacks = detector.calculate_snacks(scene['data'])
        analysis = detector.analyze_movement_pattern(scene['data'])
        
        print(f"📊 Sensor readings: {scene['data']}")
        print(f"🐀 Snacks moved: {snacks}")
        print(f"⚠️  Suspicion: {analysis['suspicion_level']}")
        
        if snacks > 5:
            print("🚨 Alert! Leo is getting greedy!")
        elif snacks > 0:
            print("✓ Leo successfully grabbed some snacks!")
        else:
            print("😴 No significant activity detected.")
    
    print("\n" + "="*70 + "\n")


if __name__ == "__main__":
    print("\n🐀 Leo the Rat - Test Suite 🐀\n")
    print("Choose test mode:")
    print("1. Automated Tests")
    print("2. Interactive Demo")
    print("3. Both")
    
    choice = input("\nSelection (1-3): ").strip()
    
    if choice == "1":
        run_automated_tests()
    elif choice == "2":
        interactive_demo()
    elif choice == "3":
        run_automated_tests()
        interactive_demo()
    else:
        print("Invalid choice. Running both...")
        run_automated_tests()
        interactive_demo()
