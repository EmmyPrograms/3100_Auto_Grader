import csv
from github_clone import clone_repo
#connects everything in the "run" folder together

#intake which IA tests to run 
github_csv = input("Please enter either a github link or the " \
"name of a .csv file in the inputs folder: ")
test = input("Please enter what assigment tests to run: ")
#for each student in a .csv

#get the github url from the .csv



github_csv = '../inputs/{github_csv}'

#clone the github
def github_links(link):
    url = link[0]
    temp_dir, repo_path = clone_repo(url)


with open(github_csv, mode='r', newline='', encoding='utf-8') as file:
    reader = csv.reader(file)
    
    for row in reader:
        github_links(row)


#run the tests on the cloned repo

#return the log/results of the test

