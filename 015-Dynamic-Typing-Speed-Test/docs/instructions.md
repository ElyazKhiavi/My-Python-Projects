# Project 15 – Dynamic Typing Speed Test (🟢 Easy)

**Based on Day 28 concepts: Tkinter (`Text` widget, `Label`, `Button`), event binding, `time` module, `*args`/`**kwargs`.**

**Difficulty:** 🟢 Easy  
**Estimated Time:** 45m – 1h  
**Concepts:** Using the `time` module to calculate elapsed time, using a `Text` widget for multi-line input, binding events, and calculating Words Per Minute (WPM).

**Description:**  
A desktop app that displays a target sentence. The user clicks "Start", types the sentence into a text box, and clicks "Finish". The app calculates how many seconds it took and outputs the user's typing speed in WPM.

**UI Layout Mockup (Grid Layout):**
```text
Row 0: [ Label: "Type the text below:" ]
Row 1: [ Label: "The quick brown fox jumps over the lazy dog." ]
Row 2: [ Text Widget (Input area, height=3, width=40) ]
Row 3: [ Button: "Start Timer" ]  [ Button: "Finish & Calculate" ]
Row 4: [ Label: "Time: 0.00 seconds | WPM: 0" ]
```

**Step-by-Step Acceptance Criteria:**
1. **Window Setup:** Create a `400x300` window titled "Typing Speed Test". Use `padx` and `pady` on your widgets so the UI doesn't look cramped.
2. **Target Text:** Create a label displaying a hardcoded string, e.g., `"The quick brown fox jumps over the lazy dog."`
3. **Input Area:** Create a `tk.Text` widget (height=3, width=40) for the user to type in.
4. **Time Tracking:** 
   - Import the `time` module.
   - Create a global or instance variable (e.g., `start_time = 0`) to store the starting time.
   - **Start Button:** A button that, when clicked, clears the `Text` widget and sets `start_time = time.time()`.
5. **Finish Button:** A button that, when clicked:
   - Gets the current time: `end_time = time.time()`.
   - Retrieves the text the user typed using `text_widget.get("1.0", "end-1c")`.
   - Calculates elapsed time in seconds: `elapsed = end_time - start_time`.
   - Calculates WPM: 
     - Formula: `wpm = (len(typed_text.split()) / elapsed) * 60`
     - *(Note: `.split()` splits the string into a list of words. `len()` gets the word count. Divide by seconds, multiply by 60 to get words per minute).*
6. **Result Label:** Update the bottom label to display the time and WPM. Example: `"Time: 5.20 seconds | WPM: 115.38"`.

**Code Hint for `*args`/`**kwargs` requirement:**
If you want to easily satisfy the `*args`/`**kwargs` requirement for this day without overcomplicating things, write a helper function for your buttons:
```python
def create_button(parent, text, command, **kwargs):
    return tk.Button(parent, text=text, command=command, **kwargs)

# Usage:
# btn = create_button(root, "Start", start_timer, bg="green", fg="white")
# btn.grid(...)
```

**Example Output (Console/UI Text Updates):**
```text
(User clicks Start, types the sentence, clicks Finish)
Result Label updates to: "Time: 4.85 seconds | WPM: 123.71"
```