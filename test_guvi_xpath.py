import pytest 
from selenium import webdriver 

@pytest.fixture 
def setup():
    driver = webdriver.Chrome()   #
    driver.get("https://www.guvi.in/")
    driver.maximize_window()
    yield driver                 #
    driver.quit()                #

def test_open_guvi(setup):
    driver = setup 
    print("Website opened successfully") 

# parent to first child  
from selenium.webdriver.common.by import By 
import time 

def test_parent_child(setup): 
    driver  = setup 
    time.sleep(3) 

    #Locate courses 
    courses = driver.find_element(By.XPATH, "//a[text()='Courses']") 

    # parent to first child 
    first_child = driver.find_element(By.XPATH, "//a[text()='Courses']/parent::*/*[1]") 
    print("First Child:",first_child.text) 

    assert first_child is not None 

# Second sibling 
def test_second_sibling(setup): 
    driver  = setup 
    time.sleep(3) 

    #Locate courses 
    courses = driver.find_element(By.XPATH, "//a[text()='Courses']") 

    # second sibling 
    second_sibling = driver.find_element(By.XPATH, "//a[text()='Courses']/following-sibling::*[2]") 
    print("Second Sibling:",second_sibling.text)

    assert second_sibling is not None 

# parent of element with href   
def test_parent_of_element_with_href(setup): 
    driver  = setup 
    time.sleep(3) 

    # parent of element with href 
    parent = driver.find_element(By.XPATH, "//*[@href]/parent::*") 
    print("Parent tag:", parent.tag_name) 

#Ancestors 
def test_ancestors(setup): 
    driver = setup 
    time.sleep(3) 

    ancestors = driver.find_elements(By.XPATH, "//a[text()='Courses']/ancestor::*")
    print("Ancestors of 'Courses':",len(ancestors))

    assert len(ancestors) > 0

#following siblings 
def test_following_siblings(setup):
    driver = setup 
    time.sleep(3) 

    siblings  = driver.find_elements(By.XPATH, "//a[text()='Courses']/parent::li/following-sibling::li") 
    print("following siblings:", len(siblings)) 

#preceding elements 
def test_preceding(setup):
    driver = setup 
    time.sleep(3) 

    preceding = driver.find_elements(By.XPATH, "//a[text()='Login']/preceding::*")
    print("Preceding elements:", len(preceding)) 