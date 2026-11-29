'''
The setup.py file is an essential part of a packaging and distributing Python project.
It is used by setuptools (or distributing in older python versions) to define the configuration of your project such as its matadata, dependencies, and entry points. 
This file allows you to specify how your project should be built, installed, and distributed.
'''
from setuptools import setup, find_packages
from typing import List

def get_requirements() -> List[str]:
    """
    This function reads the requirements.txt file and returns a list of dependencies.
    """
    
    requirement_lst:List[str] = []
    
    try:
        with open('requirements.txt', 'r') as file:
            #Read the lines from the requirements.txt file
            lines = file.readlines()
            ## Process each line 
            for line in lines:
                requirement = line.strip()  # Remove any leading/trailing whitespace.
                ## ignore empty lines and -e .
                if requirement and requirement != '-e .':
                    requirement_lst.append(requirement)
    except FileNotFoundError:
        print("requirements.txt file not found. Please ensure it exists in the project root directory.")  
        
    return requirement_lst  

setup(
    name="NetworkSecurity",
    version="0.0.1",
    author="Apurva Vhatkar",
    author_email="apurvavhatkar92@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements(),
)
                
                
    