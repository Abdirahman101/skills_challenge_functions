# Tasks Function Design Recipe

## 1. Describe the Problem

> As a user.
> So that I can find my tasks among all my notes
> I want to check if a line from my notes includes the string `#TODO`.

## 2. Design the Function Signature

_Include the name of the function, its parameters, return value, and side effects._

```python
def to_do_checker(text):
    # Paramaters: 
    # - One string: a line of notes to check for the "#TODO" flag, indicating a task
    # Return:
    # - True: if "#TODO" is at the start or end of the string and when it is upper case only
    pass
```

## 3. Create Examples as Tests

_Make a list of examples of what the function will take and return._

```python
"""
Given #TODO is at the start if the string
return true 
"""
to_do_checker("#TODO complete homework") => True 

"""
Given #TODO is at the end if the string
return true 
"""
to_do_checker("complete project work #TODO") => True 

"""
Given #todo is lowercase in the string 
return false 
"""
to_do_checker("complete task one #todo") => False 

"""
Given #TODO is not in the string
return false 
"""
to_do_checker("complete task two") => False

"""
Given #TODO has a whitespace at the start
return True 
"""
to_do_checker(" #TODO complete task four") => True

"""
Given #TODO has a whitespace at the end
return True 
"""
to_do_checker("complete task four #TODO ") => True

"""
Given the string is empty
return an error message: ""There aren't any notes in here!""
"""
to_do_checker("") => error

"""
Given the #TODO is in the text but does not have anything before or after
return False
"""
to_do_checker("#TODO") => False

"""
Given the #TODO is in the middle of the text
return False
"""
to_do_checker("#TODO") => False

"""
Given the #TODO appears in the line more than once
return False
"""
to_do_checker("#TODO") => False


```

_Encode each example as a test. You can add to the above list as you go._

## 4. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._

Here's an example for you to start with:

```python
# EXAMPLE

from lib.extract_uppercase import *

"""
Given a lower and an uppercase word
It returns a list with the uppercase word
"""
def test_extract_uppercase_with_upper_then_lower():
    result = extract_uppercase("hello WORLD")
    assert result == ["WORLD"]
```

Ensure all test function names are unique, otherwise pytest will ignore them!
