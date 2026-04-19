# AI Spam Message Detector 🚨

## Overview
This project is part of my **SoftGrowTech AI Internship (Task 1)**. It is a simple yet effective tool designed to classify messages as **Spam** or **Ham** (Safe) using keyword-based filtering logic.

## How it Works
The detector scans the input string for specific "high-risk" keywords (like *Free, Win, Cash, Lottery*). If a match is found, the system alerts the user with a Spam warning.

## Key Features
- **Real-time Scanning:** Instantly classifies user input.
- **Case Sensitivity:** Handles both uppercase and lowercase inputs.
- **Interactive Terminal:** Allows users to test multiple messages in one session.

## Sample Conversation
- **Input:** "You won a free gift!" -> **Result:** 🚨 SPAM DETECTED
- **Input:** "Meeting at 10 AM" -> **Result:** ✅ HAM (Safe)
