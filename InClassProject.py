'''
Ryan Farragher
In-Class Project
Sources: Regex101
'''
import re
pattern = r"(.+) - - \[.+\] \"\w+ (.+ )H.+"

resource_counts = {}

requester_counts = {}

requester_resources = {}

  
#Reads the file, pulls matches, and updates dictionaries accordingly

def readfile(regex):

    log = open("accesslog.txt",'r')

    for line in log:

        #Make sure there's no blank line
        if len(line) > 1:

            #Prep line for regex and extract needed info
            line.rstrip()
            matches = re.findall(regex,line)

            #Make sure theres a match
            if len(matches) > 0:

                #For each requester and resource, updating dictionaries accordingly
                for (req, resource) in matches:

                    if req in requester_counts:

                        requester_counts[req] += 1
                    else:
                        requester_counts[req] = 1

                    if req in requester_resources and resource in requester_resources[req]:

                        requester_resources[req][resource] += 1

                    elif req in requester_resources and resource not in requester_resources[req]:
                        requester_resources[req][resource] = 1

                    else:
                        requester_resources[req] = {resource:1}

                    if resource in resource_counts:

                        resource_counts[resource] += 1
                    else:
                        resource_counts[resource] = 1
    log.close()
    return

#Finds the most accessed resource
def most_accessed_resource():

    most = 0
    resource = ''
    for key in resource_counts:
        if resource_counts[key] > most:
            most = resource_counts[key]
            resource = key



    return resource

#Finds the requester with the most requests
def top_requester():

    most = 0
    top_req = ''

    for req in requester_counts:
        if requester_counts[req] > most:
            most = requester_counts[req]
            top_req = req

    return top_req

#Finds the most requested resource from the top requester
def most_requested_by_top():

    req = top_requester()
    most = 0
    top_resource = ''

    for resource in requester_resources[req]:

        if requester_resources[req][resource] > most:
            most = requester_resources[req][resource]
            top_resource = resource



    return top_resource


#Creates a summary report on the file
def summary_report():

    most_accessed = most_accessed_resource()
    top_req = top_requester()
    most_by_top_req = most_requested_by_top()

    print(f'The most accesed resource was {most_accessed} and it was accessed {resource_counts[most_accessed]} times!')
    print(f'The top requester was {top_req} and they made {requester_counts[top_req]} requests!')
    print(f'The top requester, {top_req}, accessed {most_by_top_req} the most a total of {requester_resources[top_req][most_by_top_req]} times!')

    return


#Main Flow
def main():
    readfile(pattern)
    summary_report()
    return

main()
