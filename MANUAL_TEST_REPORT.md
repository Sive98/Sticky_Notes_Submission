# Manual Testing Report – Django Sticky Notes Application

## 1. Testing Environment

- Operating System: Windows
- Framework: Django 6.1.4
- Testing environment: Local development server
- Application URL: http://127.0.0.1:8000/
- Database: SQLite

## 2. Manual Test Results

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| MT01 | Open homepage with no notes | Empty-state message is displayed | "You have no sticky notes yet." was displayed. | PASS |
| MT02 | Create a sticky note | Note is saved and displayed on homepage | Note was successfully saved and displayed. | PASS |
| MT03 | View note details | Title, content and timestamps are displayed | All details were displayed correctly. | PASS |
| MT04 | Edit an existing note | Updated title and content are saved | Changes were saved and the updated timestamp changed. | PASS |
| MT05 | Delete a note | Note is removed after confirmation | Not manually tested. | NOT TESTED |
| MT06 | Submit invalid form data | Validation errors prevent invalid submissions | Not manually tested. | NOT TESTED |

## 3. Automated Testing

The automated Django test suite was executed successfully.

Command:
python .\sticky_notes\manage.py test notes

Result:
- 26 tests discovered.
- 26 tests passed.
- No system-check issues reported.
- Test execution completed successfully.

## 4. Conclusion

The four manually performed scenarios passed successfully.
The automated test suite also completed successfully with all 26 tests passing.

Deletion and invalid-form behaviour were not included in the manual testing session.
These scenarios are covered separately by the automated test suite.
