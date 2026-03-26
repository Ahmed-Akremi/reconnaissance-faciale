#!/usr/bin/env python3
"""
Leo the Rat - Snack Detection Chatbot
Prison Cafeteria Pantry Monitoring System
"""

import json
import sys
from datetime import datetime
from typing import List, Tuple

class LeoSnackDetector:
    """
    AI-powered chatbot to detect snack movements by Leo the Rat
    based on pantry sensor readings.
    """
    
    def __init__(self):
        self.session_history = []
        self.total_snacks_detected = 0
        
    def display_welcome(self):
        """Display welcome message and story"""
        print("\n" + "="*70)
        print("🐀 LEO THE RAT - SNACK DETECTION SYSTEM 🐀")
        print("="*70)
        print("\n📖 STORY:")
        print("-" * 70)
        print("Leo the Rat, the prison cafeteria's clever rodent, is trying to")
        print("sneak snacks from the kitchen. The sensors in the pantry record")
        print("small movements. Your job is to count how many snacks Leo has")
        print("moved without being caught!")
        print("-" * 70)
        print("\n🎯 OBJECTIVE:")
        print("Estimate the number of snack movements based on sensor readings.\n")
        print("="*70 + "\n")
    
    def calculate_snacks(self, sensor_data: List[List[float]]) -> int:
        """
        Calculate the number of snacks moved based on sensor readings.
        
        Algorithm:
        - Each sensor event represents a potential snack movement
        - Higher amplitude = larger movement (heavier snacks)
        - Higher frequency = multiple quick movements
        - Longer duration = sustained movement (dragging/carrying)
        
        Formula: snacks = ceil((amplitude * frequency * duration) / threshold)
        """
        if not sensor_data:
            return 0
        
        total_snacks = 0
        
        for event in sensor_data:
            amplitude, frequency, duration = event
            
            # Base calculation: movement intensity
            movement_intensity = amplitude * frequency * duration
            
            # Threshold calibration (tuned for realistic snack detection)
            # Average snack movement threshold: 10 units
            snack_threshold = 10.0
            
            # Calculate snacks for this event
            snacks_in_event = int((movement_intensity / snack_threshold) + 0.5)
            
            # Minimum 1 snack if there's any significant movement
            if movement_intensity > 5:
                snacks_in_event = max(1, snacks_in_event)
            
            total_snacks += snacks_in_event
        
        return total_snacks
    
    def analyze_movement_pattern(self, sensor_data: List[List[float]]) -> dict:
        """Provide detailed analysis of movement patterns"""
        if not sensor_data:
            return {"error": "No sensor data provided"}
        
        analysis = {
            "total_events": len(sensor_data),
            "avg_amplitude": sum(e[0] for e in sensor_data) / len(sensor_data),
            "avg_frequency": sum(e[1] for e in sensor_data) / len(sensor_data),
            "avg_duration": sum(e[2] for e in sensor_data) / len(sensor_data),
            "max_amplitude": max(e[0] for e in sensor_data),
            "suspicion_level": "Low"
        }
        
        # Determine suspicion level
        if analysis["avg_amplitude"] > 5 or analysis["avg_frequency"] > 5:
            analysis["suspicion_level"] = "High"
        elif analysis["avg_amplitude"] > 3 or analysis["avg_frequency"] > 3:
            analysis["suspicion_level"] = "Medium"
        
        return analysis
    
    def format_sensor_data(self, data_str: str) -> List[List[float]]:
        """Parse sensor data from user input"""
        try:
            # Remove whitespace and parse JSON-like format
            data_str = data_str.strip()
            
            # Try to parse as JSON
            if data_str.startswith('['):
                sensor_data = json.loads(data_str)
                return sensor_data
            else:
                # Try comma-separated format: a,f,d a,f,d
                events = []
                parts = data_str.split()
                for part in parts:
                    values = [float(x) for x in part.split(',')]
                    if len(values) == 3:
                        events.append(values)
                return events
        except:
            return None
    
    def chat_loop(self):
        """Main interactive chat loop"""
        self.display_welcome()
        
        while True:
            print("\n" + "-"*70)
            print("💬 CHAT OPTIONS:")
            print("-"*70)
            print("1. 📊 Enter sensor data (format: [[amplitude, frequency, duration], ...])")
            print("2. 📈 View session statistics")
            print("3. 🔍 Analyze movement pattern")
            print("4. ❓ Help / Examples")
            print("5. 🚪 Exit")
            print("-"*70)
            
            choice = input("\n👉 Enter your choice (1-5): ").strip()
            
            if choice == "1":
                self.process_sensor_input()
            elif choice == "2":
                self.show_statistics()
            elif choice == "3":
                self.analyze_pattern()
            elif choice == "4":
                self.show_help()
            elif choice == "5":
                print("\n🐀 Leo scurries away... Goodbye! 👋\n")
                break
            else:
                print("\n❌ Invalid choice. Please select 1-5.")
    
    def process_sensor_input(self):
        """Process and analyze sensor data input"""
        print("\n" + "="*70)
        print("📊 SENSOR DATA INPUT")
        print("="*70)
        print("\nEnter sensor readings in one of these formats:")
        print("  JSON: [[2.5, 3.0, 1.5], [1.8, 2.5, 2.0]]")
        print("  Simple: 2.5,3.0,1.5 1.8,2.5,2.0")
        print("\nType 'back' to return to main menu.")
        print("-"*70)
        
        data_input = input("\n👉 Sensor data: ").strip()
        
        if data_input.lower() == 'back':
            return
        
        sensor_data = self.format_sensor_data(data_input)
        
        if sensor_data is None:
            print("\n❌ Invalid format! Please check your input and try again.")
            return
        
        if not sensor_data:
            print("\n❌ No valid sensor events detected!")
            return
        
        # Calculate snacks
        snacks_moved = self.calculate_snacks(sensor_data)
        
        # Analyze pattern
        analysis = self.analyze_movement_pattern(sensor_data)
        
        # Store in history
        self.session_history.append({
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "sensor_data": sensor_data,
            "snacks_detected": snacks_moved,
            "analysis": analysis
        })
        
        self.total_snacks_detected += snacks_moved
        
        # Display results
        print("\n" + "="*70)
        print("🎯 DETECTION RESULTS")
        print("="*70)
        print(f"\n🐀 Leo moved: {snacks_moved} snack(s)")
        print(f"\n📈 Movement Analysis:")
        print(f"   • Total Events: {analysis['total_events']}")
        print(f"   • Avg Amplitude: {analysis['avg_amplitude']:.2f}")
        print(f"   • Avg Frequency: {analysis['avg_frequency']:.2f}")
        print(f"   • Avg Duration: {analysis['avg_duration']:.2f}")
        print(f"   • Suspicion Level: {analysis['suspicion_level']}")
        print("\n" + "="*70)
        
        # Leo's reaction based on suspicion
        if analysis['suspicion_level'] == "High":
            print("\n🚨 Warning! Leo is getting bold! High activity detected!")
        elif analysis['suspicion_level'] == "Medium":
            print("\n⚠️  Leo is being sneaky... Moderate activity detected.")
        else:
            print("\n✅ Activity seems normal. Keep monitoring...")
    
    def show_statistics(self):
        """Display session statistics"""
        print("\n" + "="*70)
        print("📈 SESSION STATISTICS")
        print("="*70)
        
        if not self.session_history:
            print("\n📭 No detections recorded yet.")
            return
        
        print(f"\n🎯 Total Detections: {len(self.session_history)}")
        print(f"🐀 Total Snacks Moved by Leo: {self.total_snacks_detected}")
        print(f"\n📊 Recent Activity:")
        print("-"*70)
        
        for i, record in enumerate(self.session_history[-5:], 1):
            print(f"\n{i}. {record['timestamp']}")
            print(f"   Snacks: {record['snacks_detected']}")
            print(f"   Events: {record['analysis']['total_events']}")
            print(f"   Suspicion: {record['analysis']['suspicion_level']}")
        
        print("\n" + "="*70)
    
    def analyze_pattern(self):
        """Analyze the last sensor input pattern"""
        if not self.session_history:
            print("\n❌ No sensor data to analyze yet. Please input data first.")
            return
        
        last_record = self.session_history[-1]
        
        print("\n" + "="*70)
        print("🔍 DETAILED MOVEMENT PATTERN ANALYSIS")
        print("="*70)
        print(f"\n⏰ Timestamp: {last_record['timestamp']}")
        print(f"🐀 Snacks Detected: {last_record['snacks_detected']}")
        print(f"\n📊 Sensor Event Breakdown:")
        print("-"*70)
        
        for i, event in enumerate(last_record['sensor_data'], 1):
            amp, freq, dur = event
            intensity = amp * freq * dur
            print(f"\nEvent {i}:")
            print(f"   Amplitude: {amp:.2f} | Frequency: {freq:.2f} | Duration: {dur:.2f}")
            print(f"   Movement Intensity: {intensity:.2f}")
            
            if intensity > 30:
                print(f"   ⚠️  Heavy movement detected!")
            elif intensity > 15:
                print(f"   📦 Moderate load")
            else:
                print(f"   ✓ Light movement")
        
        print("\n" + "="*70)
    
    def show_help(self):
        """Display help and examples"""
        print("\n" + "="*70)
        print("❓ HELP & EXAMPLES")
        print("="*70)
        print("\n📋 SENSOR DATA FORMAT:")
        print("-"*70)
        print("Each motion event has 3 values:")
        print("  [amplitude, frequency, duration]")
        print("\n  • amplitude  → size of movement (0-10)")
        print("  • frequency  → number of movement spikes (0-10)")
        print("  • duration   → how long movement lasted (seconds)")
        print("\n📝 EXAMPLE INPUTS:")
        print("-"*70)
        print("\n1. Single event (JSON format):")
        print("   [[2.5, 3.0, 1.5]]")
        print("   → One snack movement\n")
        print("\n2. Multiple events (JSON format):")
        print("   [[2.5, 3.0, 1.5], [1.8, 2.5, 2.0], [3.0, 4.0, 1.0]]")
        print("   → Leo is on a stealing spree!\n")
        print("\n3. Simple format (space-separated):")
        print("   2.5,3.0,1.5 1.8,2.5,2.0")
        print("   → Two snack movements\n")
        print("\n💡 TIPS:")
        print("-"*70)
        print("  • Higher values = more suspicious activity")
        print("  • Multiple events = Leo is working hard!")
        print("  • Check suspicion levels to assess Leo's boldness")
        print("\n" + "="*70)


def main():
    """Main entry point"""
    try:
        chatbot = LeoSnackDetector()
        chatbot.chat_loop()
    except KeyboardInterrupt:
        print("\n\n🐀 Leo heard you coming and ran away! Goodbye! 👋\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
