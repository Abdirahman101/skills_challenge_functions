from lib.to_do_checker import to_do_checker
import pytest

"""
Given #TODO is at the start if the string
return true 
"""

def test_to_do_at_start_with_text_returns_true():
    result = to_do_checker("#TODO complete homework")
    assert result == True 

"""
Given #TODO is at the end if the string
return true 
"""

def test_to_do_at_the_end_of_text_returns_true():
    result = to_do_checker("complete project work #TODO")
    assert result == True 

"""
Given #todo is lowercase in the string 
return false 
"""

def test_to_do_in_lowercase_returns_false():
    result = to_do_checker("complete task one #todo")
    assert result == False 

"""
Given #TODO is not in the string
return false 
"""

def test_to_do_not_in_the_list():
    result = to_do_checker("complete task two")
    assert result == False 

"""
Given #TODO has a whitespace at the start
return True 
"""

def test_to_do_with_whitespace_at_the_start_returns_true():
    result = to_do_checker(" #TODO complete task four")
    assert result == True 

"""
Given #TODO has a whitespace at the end
return True 
"""

def test_to_do_with_whitespace_at_the_end_returns_true():
    result = to_do_checker("complete task four #TODO ")
    assert result == True

"""
Given the string is empty
return an error message: "There are no notes!"
"""

def test_when_the_string_is_empty_returns_error():
    with pytest.raises(Exception) as err:
        to_do_checker("")
    actual = str(err.value)
    expected = "There aren't any notes in here!"
    assert actual == expected

"""
Given the #TODO is in the text but does not have anything before or after
return False
"""

def test_to_do_with_no_other_text_before_or_after_returns_false():
    result = to_do_checker("#TODO")
    assert result == False

"""
Given the #TODO is in the middle of the text
return False
"""

def test_to_do_with_in_the_middle_of_text_returns_false():
    result = to_do_checker("complete this #TODO by end of day")
    assert result == False

"""
Given the #TODO appears in the line more than once
return False
""" 

def test_to_do_appears_more_than_once_return_false():
    result = to_do_checker("#TODO check the plants #TODO")
    assert result == False
