import classes
import constants
import entur_api
import entur_query
import json
import requests

from entur_query import departure_line_query_data



test1 = departure_line_query_data("NSR:StopPlace:6521","RUT:Line:3", 4)
test2 = departure_line_query_data("NSR:StopPlace:6484","RUT:Line:13",4)
test3 = departure_line_query_data("NSR:StopPlace:6523","RUT:Line:42",4)
test4 = departure_line_query_data("NSR:StopPlace:6481","RUT:Line:23",4)


bjornsletta_tbane = [[test1['data']['stopPlace']['name'],
                    test1["data"]["stopPlace"]["estimatedCalls"][0]["expectedArrivalTime"][11:16],
                    test1["data"]["stopPlace"]["estimatedCalls"][0]["destinationDisplay"]["frontText"],
                    test1['data']['stopPlace']['estimatedCalls'][0]['serviceJourney']['line']['publicCode'],
                    "T-bane"],
                     
                    [test1['data']['stopPlace']['name'],
                    test1["data"]["stopPlace"]["estimatedCalls"][1]["expectedArrivalTime"][11:16],
                    test1["data"]["stopPlace"]["estimatedCalls"][1]["destinationDisplay"]["frontText"],
                    test1['data']['stopPlace']['estimatedCalls'][1]['serviceJourney']['line']['publicCode'],
                    "T-bane"],
                     
                    [test1['data']['stopPlace']['name'],
                    test1["data"]["stopPlace"]["estimatedCalls"][2]["expectedArrivalTime"][11:16],
                    test1["data"]["stopPlace"]["estimatedCalls"][2]["destinationDisplay"]["frontText"],
                    test1['data']['stopPlace']['estimatedCalls'][2]['serviceJourney']['line']['publicCode'],
                    "T-bane"],
                     
                    [test1['data']['stopPlace']['name'],
                    test1["data"]["stopPlace"]["estimatedCalls"][3]["expectedArrivalTime"][11:16],
                    test1["data"]["stopPlace"]["estimatedCalls"][3]["destinationDisplay"]["frontText"],
                    test1['data']['stopPlace']['estimatedCalls'][3]['serviceJourney']['line']['publicCode'],
                    "T-bane"]]
                     

for i, sublist in enumerate(bjornsletta_tbane):
    if "Kolsås" in sublist[2]:
        del bjornsletta_tbane[i]




trikk_lilleaker = [[test2['data']['stopPlace']['name'],
                    test2["data"]["stopPlace"]["estimatedCalls"][0]["expectedArrivalTime"][11:16],
                    test2["data"]["stopPlace"]["estimatedCalls"][0]["destinationDisplay"]["frontText"],
                    test2['data']['stopPlace']['estimatedCalls'][0]['serviceJourney']['line']['publicCode'], "Trikk"],
                     
                    [test2['data']['stopPlace']['name'],
                    test2["data"]["stopPlace"]["estimatedCalls"][1]["expectedArrivalTime"][11:16],
                    test2["data"]["stopPlace"]["estimatedCalls"][1]["destinationDisplay"]["frontText"],
                    test2['data']['stopPlace']['estimatedCalls'][1]['serviceJourney']['line']['publicCode'], "Trikk"]]




bjornsletta_buss = [[test3['data']['stopPlace']['name'],
                    test3["data"]["stopPlace"]["estimatedCalls"][0]["expectedArrivalTime"][11:16],
                    test3["data"]["stopPlace"]["estimatedCalls"][0]["destinationDisplay"]["frontText"],
                    test3['data']['stopPlace']['estimatedCalls'][0]['serviceJourney']['line']['publicCode'],
                     "Buss"],
                     
                    [test3['data']['stopPlace']['name'],
                    test3["data"]["stopPlace"]["estimatedCalls"][1]["expectedArrivalTime"][11:16],
                    test3["data"]["stopPlace"]["estimatedCalls"][1]["destinationDisplay"]["frontText"],
                    test3['data']['stopPlace']['estimatedCalls'][1]['serviceJourney']['line']['publicCode'],
                     "Buss"],
                    
                    [test3['data']['stopPlace']['name'],
                    test3["data"]["stopPlace"]["estimatedCalls"][2]["expectedArrivalTime"][11:16],
                    test3["data"]["stopPlace"]["estimatedCalls"][2]["destinationDisplay"]["frontText"],
                    test3['data']['stopPlace']['estimatedCalls'][2]['serviceJourney']['line']['publicCode'],
                     "Buss"],
                    
                    [test3['data']['stopPlace']['name'],
                    test3["data"]["stopPlace"]["estimatedCalls"][3]["expectedArrivalTime"][11:16],
                    test3["data"]["stopPlace"]["estimatedCalls"][3]["destinationDisplay"]["frontText"],
                    test3['data']['stopPlace']['estimatedCalls'][3]['serviceJourney']['line']['publicCode'],
                     "Buss"]]



for i, sublist in enumerate(bjornsletta_buss):
    if "Voksen skog" in sublist[2]:
        del bjornsletta_buss[i]



vekerø_buss = [[test4['data']['stopPlace']['name'],
                    test4["data"]["stopPlace"]["estimatedCalls"][0]["expectedArrivalTime"][11:16],
                    test4["data"]["stopPlace"]["estimatedCalls"][0]["destinationDisplay"]["frontText"],
                    test4['data']['stopPlace']['estimatedCalls'][0]['serviceJourney']['line']['publicCode'],
                    "Buss"],
                     
                    [test4['data']['stopPlace']['name'],
                    test4["data"]["stopPlace"]["estimatedCalls"][1]["expectedArrivalTime"][11:16],
                    test4["data"]["stopPlace"]["estimatedCalls"][1]["destinationDisplay"]["frontText"],
                    test4['data']['stopPlace']['estimatedCalls'][1]['serviceJourney']['line']['publicCode'],
                     "Buss"],
                    
                    [test4['data']['stopPlace']['name'],
                    test4["data"]["stopPlace"]["estimatedCalls"][2]["expectedArrivalTime"][11:16],
                    test4["data"]["stopPlace"]["estimatedCalls"][2]["destinationDisplay"]["frontText"],
                    test4['data']['stopPlace']['estimatedCalls'][2]['serviceJourney']['line']['publicCode'],
                     "Buss"],
                    
                    [test4['data']['stopPlace']['name'],
                    test4["data"]["stopPlace"]["estimatedCalls"][3]["expectedArrivalTime"][11:16],
                    test4["data"]["stopPlace"]["estimatedCalls"][3]["destinationDisplay"]["frontText"],
                    test4['data']['stopPlace']['estimatedCalls'][3]['serviceJourney']['line']['publicCode'],
                     "Buss"]]




for i, sublist in enumerate(vekerø_buss):
    if "Lysaker" in sublist[2]:
        del vekerø_buss[i]



arrays = [bjornsletta_tbane, bjornsletta_buss, vekerø_buss, trikk_lilleaker]

all_rows = []

for arr in arrays:
    for sub in arr:
        all_rows.append(sub)
        


sorted_rows = sorted(all_rows, key=lambda r: r[1])

"""
for row in sorted_rows:
    print(row)
"""


r = requests.get("https://wttr.in/Oslo?format=j1")
data = r.json()

"print(data)"


print(data["current_condition"][0]["temp_C"])
print(data["current_condition"][0]["cloudcover"])
print(data["current_condition"][0]["weatherCode"])

print(data["weather"][0]["hourly"][0]["chanceofrain"])
print(data["weather"][0]["hourly"][1]["chanceofrain"])



