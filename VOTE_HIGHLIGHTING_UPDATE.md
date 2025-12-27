# Vote Highlighting Feature - Update Summary

## Changes Made

### 1. Database Enhancement
**File**: `database.py`

Added new method `get_user_vote()` to retrieve which option a user voted for:
```python
def get_user_vote(self, user_id: int, poll_id: int) -> Optional[int]:
    """Get the option_id that the user voted for on a specific poll."""
    self.cursor.execute(
        "SELECT option_id FROM votes WHERE user_id = ? AND poll_id = ?",
        (user_id, poll_id)
    )
    result = self.cursor.fetchone()
    return result[0] if result else None
```

### 2. Voting Frame Update
**File**: `voting_frame.py`

Updated `show_poll_results()` method to highlight the user's voted option with:

#### Visual Indicators:
- ✓ **Checkmark prefix**: "✓ Your vote:" appears before the option text
- 🟡 **Yellow background**: Highlighted option has a warm yellow background (#fff3cd)
- **Bold text**: User's choice is displayed in bold font
- **Border**: Solid border around the highlighted option
- 🟢 **Green progress bar**: User's choice has a green bar (#27ae60) instead of blue (#3498db)
- **Different text color**: Brown/gold color (#856404) for better contrast

#### How It Works:
1. Retrieves the user's voted option ID using `db.get_user_vote()`
2. Compares each result option with the user's choice
3. Applies special styling to the matching option
4. All other options display with standard styling

## User Experience

**Before**: Users could see results but couldn't easily identify which option they voted for.

**After**: Users can immediately see their vote highlighted with multiple visual cues, making it clear which option they selected.

## Testing

Run the application and:
1. Login as a regular user
2. Vote on a poll
3. View the results - your voted option will be clearly highlighted

The feature is now live and ready to use!
