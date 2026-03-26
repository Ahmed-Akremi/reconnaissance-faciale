# 🐀 Leo the Rat - Snack Detection Chatbot

An interactive AI chatbot that detects and counts snack movements by Leo the Rat based on pantry sensor readings.

## 📖 Story

Leo the Rat, the prison cafeteria's clever rodent, is trying to sneak snacks from the kitchen. The sensors in the pantry record small movements. Your job is to count how many snacks Leo has moved without being caught!

## 🎯 Objective

Estimate the number of snack movements based on sensor readings.

## 📊 Input Format

The chatbot accepts sensor data in the following format:

```
[amplitude, frequency, duration]
```

Where:
- **amplitude** → size of movement (0-10)
- **frequency** → number of movement spikes (0-10)  
- **duration** → how long each movement lasted (in seconds)

## 💻 Usage

### Run the Interactive Chatbot

```powershell
python leo_chatbot.py
```

The chatbot provides an interactive menu with options to:
1. 📊 Enter sensor data
2. 📈 View session statistics
3. 🔍 Analyze movement patterns
4. ❓ Get help and examples
5. 🚪 Exit

### Run Automated Tests

```powershell
python test_leo.py
```

Choose from:
- Automated tests with predefined scenarios
- Interactive demo mode
- Both

## 📝 Example Inputs

### Single Event (JSON format)
```
[[2.5, 3.0, 1.5]]
```
→ One snack movement detected

### Multiple Events (JSON format)
```
[[2.5, 3.0, 1.5], [1.8, 2.5, 2.0], [3.0, 4.0, 1.0]]
```
→ Leo is on a stealing spree!

### Simple Format (space-separated)
```
2.5,3.0,1.5 1.8,2.5,2.0
```
→ Two snack movements detected

## 🧮 How It Works

The chatbot uses a sophisticated algorithm to estimate snacks:

1. **Movement Intensity** = amplitude × frequency × duration
2. **Snack Threshold** = 10 units (calibrated for realistic detection)
3. **Snacks Detected** = Movement Intensity / Threshold (rounded)

The system also analyzes:
- Average amplitude, frequency, and duration
- Suspicion levels (Low, Medium, High)
- Movement patterns across multiple events

## 🎮 Quick Start Example

```python
# Start the chatbot
python leo_chatbot.py

# Example session:
# 1. Choose option 1 (Enter sensor data)
# 2. Input: [[3.0, 4.0, 2.0], [2.5, 3.5, 1.5]]
# 3. Output: Leo moved 5 snacks
```

## 🔍 Features

- ✅ Interactive chat interface
- ✅ Real-time snack counting
- ✅ Movement pattern analysis
- ✅ Session statistics tracking
- ✅ Suspicion level assessment
- ✅ Multiple input format support
- ✅ Detailed event breakdown
- ✅ Automated testing suite

## 💡 Tips

- Higher values indicate more suspicious activity
- Multiple events suggest Leo is working hard!
- Check suspicion levels to assess Leo's boldness
- Use the statistics feature to track Leo over time

## 🧪 Test Scenarios

The `test_leo.py` script includes various scenarios:
- Light single movements
- Multiple quick movements  
- Heavy single movements
- Stealth mode (low readings)
- Mixed activity patterns

## 📦 Requirements

- Python 3.6+
- No external dependencies required!

## 🚀 Output

The chatbot returns:
- **Single integer**: number of snacks moved
- **Analysis**: movement patterns and suspicion levels
- **Statistics**: cumulative tracking across session

---

**Have fun catching Leo! 🐀🧀**
